# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : test_relationship_service.py
# Version      : 2
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Unit tests for RelationshipService (TSK54 rework): FN037 state types from
the configuration list, RG071 state anchored to a block, StateAgent links
(unique (state, agent)), state transitions (RG073) and the RG076 cascades."""

import pytest

from core.models.data_model import (NarrativeMap, Relationship_state, State_transition,
                                    StateAgent)
from core.services.project_service import ProjectService
from core.services.relationship_service import RelationshipService
from usecases.project_management import CreateProjectUseCase
from usecases.view_management import CreateBlockUseCase


def make_service():
    service = ProjectService()
    CreateProjectUseCase(service).execute()
    return service


def make_state(narrative_map, anchor_block_id, typ="evolution", lb="S"):
    state = Relationship_state(id=narrative_map.get_next_id('relationship_state'), lb=lb,
                               typ=typ, anchor_block_id=anchor_block_id)
    narrative_map.relationship_state.append(state)
    return state


def test_fn037_state_types_read_from_config():
    types = RelationshipService.state_types()
    assert types == ["initial", "evolution", "pivot", "condition", "final"]  # config.json
    assert RelationshipService.validate_state_type("initial") is True
    assert RelationshipService.validate_state_type("final") is True
    assert RelationshipService.validate_state_type("friend") is False  # old relationship types are gone
    assert RelationshipService.validate_state_type("unknown") is False


def test_model_state_type_validated():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    with pytest.raises(ValueError):  # typ must be one of STATE_TYPES (RG071/FN037)
        Relationship_state(id=1, lb="x", typ="friend", anchor_block_id=nm.block[0].id)


def test_block_states_and_transitions():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]
    s1 = CreateBlockUseCase(service).execute("Scene", lb="S1")
    st1 = make_state(nm, start.id, "initial", "begin")
    st2 = make_state(nm, s1.id, "final", "end")
    st3 = make_state(nm, s1.id, "evolution", "mid")
    tr = State_transition(id=nm.get_next_id('state_transition'),
                          from_state_id=st1.id, to_state_id=st2.id)
    nm.state_transition.append(tr)
    assert RelationshipService.get_state(nm, st1.id) is st1
    assert RelationshipService.get_state(nm, 999) is None
    assert RelationshipService.get_block_states(nm, start.id) == [st1]
    assert {s.id for s in RelationshipService.get_block_states(nm, s1.id)} == {st2.id, st3.id}
    assert RelationshipService.state_transitions_from(nm, st1.id) == [tr]
    assert RelationshipService.state_transitions_to(nm, st2.id) == [tr]


def test_state_agent_links_and_cascades():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]
    st1 = make_state(nm, start.id, "initial")
    st2 = make_state(nm, start.id, "final")
    nm.state_agent.append(StateAgent(id=nm.get_next_id('state_agent'), state_id=st1.id, agent_id=1))
    nm.state_agent.append(StateAgent(id=nm.get_next_id('state_agent'), state_id=st1.id, agent_id=2))
    nm.state_agent.append(StateAgent(id=nm.get_next_id('state_agent'), state_id=st2.id, agent_id=1))
    nm.state_transition.append(State_transition(id=nm.get_next_id('state_transition'),
                                                from_state_id=st1.id, to_state_id=st2.id))
    assert RelationshipService.get_state_agent_ids(nm, st1.id) == [1, 2]
    assert {s.id for s in RelationshipService.get_agent_states(nm, 1)} == {st1.id, st2.id}
    assert [s.id for s in RelationshipService.get_agent_states(nm, 2)] == [st1.id]
    # RG076: deleting st1 cascades to its transition and its StateAgent links only
    removed = RelationshipService.remove_state_cascade(nm, st1.id)
    assert [s.id for s in removed['relationship_state']] == [st1.id]
    assert len(removed['state_transition']) == 1
    assert len(removed['state_agent']) == 2
    assert nm.relationship_state == [st2]
    assert nm.state_transition == []
    assert [(sa.state_id, sa.agent_id) for sa in nm.state_agent] == [(st2.id, 1)]
    # RG076/RG033: removing agent 1 removes its remaining link
    removed_links = RelationshipService.remove_agent_state_links(nm, 1)
    assert len(removed_links) == 1
    assert nm.state_agent == []
    # RG076: deleting the anchor block cascades to all its states (st2 and st3)
    st3 = make_state(nm, start.id)
    removed = RelationshipService.remove_block_states_cascade(nm, start.id)
    assert {s.id for s in removed['relationship_state']} == {st2.id, st3.id}
    assert nm.relationship_state == []


def test_serialization_round_trip_and_legacy_key_ignored():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]
    st = make_state(nm, start.id, "pivot", "P")
    nm.state_agent.append(StateAgent(id=1, state_id=st.id, agent_id=3))
    nm.state_transition.append(State_transition(id=1, from_state_id=st.id, to_state_id=st.id + 1))
    data = nm.to_dict()
    assert 'relationship' not in data  # the legacy key is gone
    assert len(data['relationship_state']) == 1 and len(data['state_agent']) == 1
    nm2 = NarrativeMap.from_dict(data)
    assert nm2.relationship_state[0].typ == "pivot" and nm2.relationship_state[0].anchor_block_id == start.id
    assert nm2.state_agent[0].agent_id == 3
    assert nm2.state_transition[0].from_state_id == st.id
    # legacy file holding a `relationship` list: the key is ignored, no migration
    legacy = dict(data)
    legacy['relationship'] = [{"id": 1, "block_id": start.id, "agent_1_id": 1,
                               "agent_2_id": 2, "typ": "friend", "kind": "initial"}]
    nm3 = NarrativeMap.from_dict(legacy)
    assert nm3.relationship_state != [] and nm3.state_agent != []
    assert not hasattr(nm3, 'relationship')


def test_rg072_anchor_for_type():
    """RG072: initial -> unique Start block; final -> an End block; the other
    types (evolution, pivot, condition) anchor freely to any block."""
    from core.models.data_model import Block
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]  # Start
    s1 = CreateBlockUseCase(service).execute("Scene", lb="S1")
    end = Block(id=nm.get_next_id('block'), lb="E1", typ="End")
    nm.block.append(end)
    RelationshipService.check_anchor_for_type(nm, "initial", start.id)      # ok
    RelationshipService.check_anchor_for_type(nm, "final", end.id)          # ok
    RelationshipService.check_anchor_for_type(nm, "evolution", s1.id)       # free
    RelationshipService.check_anchor_for_type(nm, "pivot", start.id)        # free
    RelationshipService.check_anchor_for_type(nm, "condition", s1.id)       # free
    with pytest.raises(ValueError):  # initial anywhere but Start refused
        RelationshipService.check_anchor_for_type(nm, "initial", s1.id)
    with pytest.raises(ValueError):  # final on a non-End block refused
        RelationshipService.check_anchor_for_type(nm, "final", s1.id)
    with pytest.raises(ValueError):  # unknown anchor
        RelationshipService.check_anchor_for_type(nm, "evolution", 999)


def test_fn034_ordered_anchor_block_ids_min_rank_then_id():
    from core.services.journey_service import JourneyService
    from core.services.journey_sequence_service import JourneySequenceService
    from usecases.view_management import CreateTransitionUseCase
    from usecases.journey_management import CreateJourneyUseCase
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]  # rank 0 in the default journey
    j2 = CreateJourneyUseCase(service).execute(lb="J2")  # Start auto-attached (RG068)
    s1 = CreateBlockUseCase(service).execute("Scene", lb="S1")
    s2 = CreateBlockUseCase(service).execute("Scene", lb="S2")
    JourneyService.set_block_attachments(nm, s1.id, [j2.id])
    JourneyService.set_block_attachments(nm, s2.id, [nm.journey[0].id, j2.id])
    CreateTransitionUseCase(service).execute(start.id, s1.id)
    CreateTransitionUseCase(service).execute(start.id, s2.id)
    JourneySequenceService.recompute_all(nm)  # RG044
    # min ranks: start 0; s1 1 (j2); s2 min(1, 2) = 1 -> tie -> by id
    assert RelationshipService.ordered_anchor_block_ids(nm) == [start.id, s1.id, s2.id]


def test_rg074_would_create_cycle():
    """RG074: a transition creating a cycle in a journey's state sequence is
    detected; branching (pivot/condition) and divergence between journeys are
    not cycles."""
    from core.services.journey_service import JourneyService
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]
    s1 = CreateBlockUseCase(service).execute("Scene", lb="S1")
    s2 = CreateBlockUseCase(service).execute("Scene", lb="S2")
    st_a = make_state(nm, start.id, "initial", "A")
    nm.relationship_state.append(st_a)
    st_b = make_state(nm, s1.id, "evolution", "B")
    nm.relationship_state.append(st_b)
    st_c = make_state(nm, s2.id, "final", "C")
    nm.relationship_state.append(st_c)
    # A->B->C fine, no cycle yet
    assert RelationshipService.would_create_cycle(nm, st_a.id, st_b.id) is False
    nm.state_transition.append(State_transition(id=nm.get_next_id('state_transition'),
                                                from_state_id=st_a.id, to_state_id=st_b.id))
    nm.state_transition.append(State_transition(id=nm.get_next_id('state_transition'),
                                                from_state_id=st_b.id, to_state_id=st_c.id))
    # C->A would close a cycle in the (single) journey -> refused
    assert RelationshipService.would_create_cycle(nm, st_c.id, st_a.id) is True
    # self-loop refused
    assert RelationshipService.would_create_cycle(nm, st_a.id, st_a.id) is True
    # a transition between states of different journeys is not a cycle here
    j2 = JourneyService.attach_block(nm, s2.id, nm.journey[0].id)  # s2 already in j1; no-op safe
    assert RelationshipService.would_create_cycle(nm, st_a.id, st_c.id) is False  # A->C: no path C->A


def test_rg073_find_state_transition_ordered_pair():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    st1 = make_state(nm, nm.block[0].id, "initial", "A")
    st2 = make_state(nm, nm.block[0].id, "evolution", "B")
    tr = State_transition(id=nm.get_next_id('state_transition'),
                          from_state_id=st1.id, to_state_id=st2.id)
    nm.state_transition.append(tr)
    assert RelationshipService.find_state_transition(nm, st1.id, st2.id) is tr
    assert RelationshipService.find_state_transition(nm, st2.id, st1.id) is None  # ordered pair


def test_project_save_load_roundtrip_with_state_lists(tmp_path):
    """RG061: the three new lists (relationship_state, state_transition,
    state_agent) survive a full save/load through the project file."""
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    start = nm.block[0]
    s1 = CreateBlockUseCase(service).execute("Scene", lb="S1")
    st1 = make_state(nm, start.id, "initial", "begin")
    st2 = make_state(nm, s1.id, "final", "end")
    nm.state_transition.append(State_transition(
        id=nm.get_next_id('state_transition'), from_state_id=st1.id, to_state_id=st2.id,
        note="tr note"))
    nm.state_agent.append(StateAgent(id=nm.get_next_id('state_agent'),
                                     state_id=st1.id, agent_id=3))
    nm.state_agent.append(StateAgent(id=nm.get_next_id('state_agent'),
                                     state_id=st2.id, agent_id=4))

    path = tmp_path / "project_with_states.json"
    assert service.save_project(str(path))

    other = ProjectService()
    assert other.load_project(str(path))
    nm2 = other.current_project.narrative_maps[0]
    assert [s.lb for s in nm2.relationship_state] == ["begin", "end"]
    assert [s.typ for s in nm2.relationship_state] == ["initial", "final"]
    assert [s.anchor_block_id for s in nm2.relationship_state] == [start.id, s1.id]
    assert len(nm2.state_transition) == 1
    assert nm2.state_transition[0].note == "tr note"
    assert (nm2.state_transition[0].from_state_id, nm2.state_transition[0].to_state_id) == (st1.id, st2.id)
    assert sorted((sa.state_id, sa.agent_id) for sa in nm2.state_agent) == [
        (st1.id, 3), (st2.id, 4)]
