# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : test_state_transition_usecases.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Unit tests for the state-transition use cases (FN040/SU013, TSK56):
RG073 (directed, unique ordered pair) and RG074 (no cycle in a journey's
state sequence), plus the CRUD happy paths."""

import pytest

from core.services.project_service import ProjectService
from usecases.project_management import CreateProjectUseCase
from usecases.view_management import CreateBlockUseCase
from usecases.relationship_management import (
    CreateRelationshipStateUseCase, CreateStateTransitionUseCase,
    UpdateStateTransitionUseCase, DeleteStateTransitionUseCase,
)


def make_service():
    service = ProjectService()
    CreateProjectUseCase(service).execute()
    return service


def make_states(service):
    """Two states on two blocks of the default journey: initial on Start, final on an End block."""
    from core.models.data_model import Block
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]
    end = Block(id=nm.get_next_id('block'), lb="E1", typ="End")
    nm.block.append(end)
    from core.services.journey_service import JourneyService
    JourneyService.attach_block(nm, end.id, nm.journey[0].id)
    st_a = CreateRelationshipStateUseCase(service).execute("begin", "initial", start.id, [])
    st_b = CreateRelationshipStateUseCase(service).execute("end", "final", end.id, [])
    return nm, st_a, st_b


def test_fn040_create_state_transition():
    service = make_service()
    nm, st_a, st_b = make_states(service)
    tr = CreateStateTransitionUseCase(service).execute(st_a.id, st_b.id, note="n")
    assert tr is not None
    assert tr.from_state_id == st_a.id and tr.to_state_id == st_b.id and tr.note == "n"
    assert tr in nm.state_transition
    assert service.is_modified is True


def test_rg073_duplicate_ordered_pair_refused():
    service = make_service()
    nm, st_a, st_b = make_states(service)
    uc = CreateStateTransitionUseCase(service)
    assert uc.execute(st_a.id, st_b.id) is not None
    assert uc.execute(st_a.id, st_b.id) is None  # duplicate ordered pair refused (RG073)
    assert len(nm.state_transition) == 1
    # the reverse pair is a different transition, but here it would close a
    # cycle (A->B exists), so RG074 refuses it as well
    assert uc.execute(st_b.id, st_a.id) is None
    # a third state C: C -> A is allowed (ordered pairs are distinct and A
    # cannot reach C yet) ...
    st_c = CreateRelationshipStateUseCase(service).execute(
        "mid", "evolution", nm.block[0].id, [])
    assert uc.execute(st_c.id, st_a.id) is not None
    # ... but A -> C is then refused: C reaches A, so A -> C closes a cycle
    assert uc.execute(st_a.id, st_c.id) is None
    assert len(nm.state_transition) == 2


def test_rg073_self_transition_refused():
    service = make_service()
    nm, st_a, _ = make_states(service)
    with pytest.raises(ValueError):
        CreateStateTransitionUseCase(service).execute(st_a.id, st_a.id)
    with pytest.raises(ValueError):  # unknown state
        CreateStateTransitionUseCase(service).execute(st_a.id, 999)


def test_rg074_cycle_refused():
    service = make_service()
    nm, st_a, st_b = make_states(service)
    uc = CreateStateTransitionUseCase(service)
    assert uc.execute(st_a.id, st_b.id) is not None
    # B -> A would close a cycle in the journey's state sequence
    assert uc.execute(st_b.id, st_a.id) is None
    assert len(nm.state_transition) == 1


def test_fn040_update_note_and_delete():
    service = make_service()
    nm, st_a, st_b = make_states(service)
    tr = CreateStateTransitionUseCase(service).execute(st_a.id, st_b.id)
    result = UpdateStateTransitionUseCase(service).execute(tr, note="updated")
    assert result is tr and tr.note == "updated" and tr.modification_date_time is not None
    UpdateStateTransitionUseCase(service).execute(tr, note="")
    assert tr.note is None  # "" clears the note
    assert DeleteStateTransitionUseCase(service).execute(tr.id) is True
    assert nm.state_transition == []
    assert DeleteStateTransitionUseCase(service).execute(tr.id) is False  # already gone


def test_create_without_project_returns_none():
    service = ProjectService()
    assert CreateStateTransitionUseCase(service).execute(1, 2) is None
