# Application  : Hyperscript
# Script       : test_tsk53_relationship_states.py
# Version      : 1
# Date         : 2026-12-04
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Qt-free tests for TSK53 (session 14): relationship states (kind
initial/evolution/final), per-journey derivation of the current state
(pair_state_at_block with reference journey), empty cell beyond a "final"
anchor, per-journey kind unicity validation, non-persistence of
active_journey_id, and the "typ (kind)" label in the preview/export."""

import pytest

from core.models.data_model import NarrativeMap, Relationship
from core.services.project_service import ProjectService
from core.services.journey_service import JourneyService
from core.services.journey_sequence_service import JourneySequenceService
from core.services.relationship_service import RelationshipService
from core.services.preview_service import PreviewService
from usecases.project_management import CreateProjectUseCase
from usecases.agent_management import CreateAgentUseCase
from usecases.view_management import CreateBlockUseCase, CreateTransitionUseCase
from usecases.journey_management import CreateJourneyUseCase, ActivateJourneyUseCase
from usecases.relationship_management import CreateRelationshipUseCase, UpdateRelationshipUseCase


def make_graph():
    """j1: start(0) -> s1(1) -> s3(2); j2: start(0) -> s2(1) -> s3(2).
    s1 belongs to j1 only, s2 to j2 only, s3 is shared - the multi-journey
    ambiguity example of the TSK53 fiche (same pair, different state order
    depending on the reference journey)."""
    service = ProjectService()
    CreateProjectUseCase(service).execute()
    nm = service.current_project.narrative_maps[0]
    j1 = nm.journey[0]
    start = nm.block[0]
    s1 = CreateBlockUseCase(service).execute("Scene", lb="S1")  # j1 (default)
    s2 = CreateBlockUseCase(service).execute("Scene", lb="S2")
    s3 = CreateBlockUseCase(service).execute("Scene", lb="S3")
    CreateTransitionUseCase(service).execute(start.id, s1.id)
    CreateTransitionUseCase(service).execute(s1.id, s3.id)
    j2 = CreateJourneyUseCase(service).execute(lb="J2")  # RG068: Start auto-attached
    JourneyService.set_block_attachments(nm, s2.id, [j2.id])       # s2: j2 only
    JourneyService.set_block_attachments(nm, s3.id, [j1.id, j2.id])  # s3: shared
    CreateTransitionUseCase(service).execute(start.id, s2.id)
    CreateTransitionUseCase(service).execute(s2.id, s3.id)
    JourneySequenceService.recompute_all(nm)  # RG044
    return service, nm, start, s1, s2, s3, j1, j2


def make_pair(service):
    a = CreateAgentUseCase(service).execute(lb="A")
    b = CreateAgentUseCase(service).execute(lb="B")
    return a, b


# ---------------------------------------------------------------------
# Modèle : kind
# ---------------------------------------------------------------------
def test_relationship_kind_default_and_validation():
    r = Relationship(id=1, block_id=1, agent_1_id=1, agent_2_id=2, typ="friend")
    assert r.kind == "evolution"  # default
    r2 = Relationship(id=2, block_id=1, agent_1_id=1, agent_2_id=2, typ="friend", kind="final")
    assert r2.kind == "final"
    with pytest.raises(ValueError):
        Relationship(id=3, block_id=1, agent_1_id=1, agent_2_id=2, typ="friend", kind="bogus")


def test_active_journey_id_never_persisted_and_migration_kind():
    service, nm, start, s1, s2, s3, j1, j2 = make_graph()
    a, b = make_pair(service)
    CreateRelationshipUseCase(service).execute(a.id, b.id, "friend", s1.id)
    CreateRelationshipUseCase(service).execute(a.id, b.id, "enemy", s2.id)
    nm.active_journey_id = j2.id
    data = nm.to_dict()
    assert data["active_journey_id"] is None  # TSK53: session state, not persisted
    assert data["relationship"][0]["kind"] == "evolution"  # default written
    # legacy file: no "kind", active_journey_id present -> ignored, kind migrated
    for r in data["relationship"]:
        del r["kind"]
    data["active_journey_id"] = j2.id
    nm2 = NarrativeMap.from_dict(data)
    assert nm2.active_journey_id is None  # TSK53: never read from the file
    kinds = sorted((r.block_id, r.kind) for r in nm2.relationship)
    # first of the pair by min rank (s1 rank 1 < s2 min rank 1... tie -> by id): s1 first
    assert kinds[0][1] == "initial" and kinds[1][1] == "evolution"


# ---------------------------------------------------------------------
# Dérivation : parcours de référence + final
# ---------------------------------------------------------------------
def test_pair_state_reference_journey_vs_min_rank():
    service, nm, start, s1, s2, s3, j1, j2 = make_graph()
    a, b = make_pair(service)
    # initial anchored to s2 (j2 only), evolution anchored to s1 (j1 only)
    r_init = CreateRelationshipUseCase(service).execute(a.id, b.id, "friend", s2.id, kind="initial")
    r_evo = CreateRelationshipUseCase(service).execute(a.id, b.id, "enemy", s1.id, kind="evolution")
    # reference j1: at s3 (rank 2), only s1 (rank 1) is in j1 -> evolution
    assert RelationshipService.pair_state_at_block(nm, a.id, b.id, s3.id, j1.id) is r_evo
    # reference j2: at s3 (rank 2), only s2 (rank 1) is in j2 -> initial
    assert RelationshipService.pair_state_at_block(nm, a.id, b.id, s3.id, j2.id) is r_init
    # no reference (min-rank fallback): at s3, min rank of s1 = min rank of s2 = 1
    # -> tie broken by id -> r_init, although j1 says evolution: this is the
    # multi-journey ambiguity that the reference journey resolves
    assert RelationshipService.pair_state_at_block(nm, a.id, b.id, s3.id) is r_init


def test_pair_state_empty_beyond_final_anchor():
    service, nm, start, s1, s2, s3, j1, j2 = make_graph()
    a, b = make_pair(service)
    CreateRelationshipUseCase(service).execute(a.id, b.id, "friend", s1.id, kind="initial")
    r_final = CreateRelationshipUseCase(service).execute(a.id, b.id, "enemy", s3.id, kind="final")
    # at the final anchor itself (j1: s3 rank 2): the final state is shown
    assert RelationshipService.pair_state_at_block(nm, a.id, b.id, s3.id, j1.id) is r_final
    # strictly after the final anchor (s4 in j1, rank 3): empty cell
    s4 = CreateBlockUseCase(service).execute("Scene", lb="S4")
    CreateTransitionUseCase(service).execute(s3.id, s4.id)
    JourneySequenceService.recompute_all(nm)
    assert RelationshipService.pair_state_at_block(nm, a.id, b.id, s4.id, j1.id) is None


# ---------------------------------------------------------------------
# Validation par parcours (check_kind_unicity + use cases)
# ---------------------------------------------------------------------
def test_check_kind_unicity_per_journey():
    service, nm, start, s1, s2, s3, j1, j2 = make_graph()
    a, b = make_pair(service)
    CreateRelationshipUseCase(service).execute(a.id, b.id, "friend", s1.id, kind="initial")  # j1
    # second "initial" on a block sharing j1 (s3) -> refused
    with pytest.raises(ValueError):
        CreateRelationshipUseCase(service).execute(a.id, b.id, "ally", s3.id, kind="initial")
    # "initial" on a j2-only block (s2) -> ok (no shared journey with s1)
    r = CreateRelationshipUseCase(service).execute(a.id, b.id, "ally", s2.id, kind="initial")
    assert r is not None and r.kind == "initial"
    # evolutions are unlimited
    r2 = CreateRelationshipUseCase(service).execute(a.id, b.id, "enemy", s3.id, kind="evolution")
    assert r2 is not None
    # first "final" ok (anchored at Start, in j1 and j2); second "final" sharing
    # a journey with it (r at s2 shares j2 with the Start anchor) -> refused
    r3 = CreateRelationshipUseCase(service).execute(a.id, b.id, "rival", start.id, kind="final")
    assert r3 is not None
    with pytest.raises(ValueError):
        UpdateRelationshipUseCase(service).execute(r, kind="final")


def test_update_relationship_kind():
    service, nm, start, s1, s2, s3, j1, j2 = make_graph()
    a, b = make_pair(service)
    r = CreateRelationshipUseCase(service).execute(a.id, b.id, "friend", s1.id, kind="initial")
    out = UpdateRelationshipUseCase(service).execute(r, kind="evolution")
    assert out.kind == "evolution"


# ---------------------------------------------------------------------
# Actif : rebasculement sans set_modified
# ---------------------------------------------------------------------
def test_activate_journey_without_mark_modified():
    service, nm, start, s1, s2, s3, j1, j2 = make_graph()
    service.set_modified(False)
    out = ActivateJourneyUseCase(service).execute(j2, mark_modified=False)
    assert out is j2 and nm.active_journey_id == j2.id
    assert service.is_modified is False  # TSK53: session reset does not modify
    ActivateJourneyUseCase(service).execute(j1)  # default path still marks modified
    assert service.is_modified is True


# ---------------------------------------------------------------------
# Preview / export : libellé typ (kind)
# ---------------------------------------------------------------------
def test_preview_and_export_show_typ_kind():
    service, nm, start, s1, s2, s3, j1, j2 = make_graph()
    a, b = make_pair(service)
    CreateRelationshipUseCase(service).execute(a.id, b.id, "friend", s1.id, kind="initial")
    project = service.current_project
    html = PreviewService.build_export_journey_html(project, nm, j1)
    assert "friend (initial)" in html  # TSK53: state in parentheses after the type
