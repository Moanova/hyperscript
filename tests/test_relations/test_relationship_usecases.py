# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : test_relationship_usecases.py
# Version      : 2
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Unit tests for the relationship_management use cases (TSK54 rework): FN034
(create / edit / delete a relationship state) - typed from the config list
(FN037), anchored to exactly one block (RG071), participating agents as
StateAgent links unique per (state, agent), RG076 cascades on delete."""

import pytest

from core.models.data_model import State_transition
from core.services.project_service import ProjectService
from usecases.project_management import CreateProjectUseCase
from usecases.agent_management import CreateAgentUseCase
from usecases.view_management import CreateBlockUseCase
from usecases.relationship_management import (
    CreateRelationshipStateUseCase, UpdateRelationshipStateUseCase, DeleteRelationshipStateUseCase,
)


def make_service():
    service = ProjectService()
    CreateProjectUseCase(service).execute()
    return service


def make_agents(service, n=2):
    return [CreateAgentUseCase(service).execute(lb=f"Agent {i + 1}") for i in range(n)]


def test_fn034_create_state_with_agents():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    a1, a2 = make_agents(service)
    start = nm.block[0]
    state = CreateRelationshipStateUseCase(service).execute(
        "begin", "initial", start.id, [a1.id, a2.id], note="n", content="c")
    assert state is not None
    assert state.typ == "initial" and state.anchor_block_id == start.id
    assert state.lb == "begin" and state.note == "n" and state.content == "c"
    assert state in nm.relationship_state
    assert sorted(sa.agent_id for sa in nm.state_agent if sa.state_id == state.id) == sorted([a1.id, a2.id])
    assert service.is_modified is True


def test_fn034_create_duplicate_agent_link_ignored():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    (a1,) = make_agents(service, n=1)
    state = CreateRelationshipStateUseCase(service).execute(
        "s", "evolution", nm.block[0].id, [a1.id, a1.id])
    # RG071: unique (state, agent) pair - the duplicate id yields a single link
    assert len([sa for sa in nm.state_agent if sa.state_id == state.id]) == 1


def test_fn037_invalid_type_refused():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    a1, a2 = make_agents(service)
    with pytest.raises(ValueError):
        CreateRelationshipStateUseCase(service).execute("s", "friend", nm.block[0].id, [a1.id, a2.id])


def test_create_unknown_agent_or_block_refused():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    a1, a2 = make_agents(service)
    with pytest.raises(ValueError):
        CreateRelationshipStateUseCase(service).execute("s", "evolution", nm.block[0].id, [999, a2.id])
    with pytest.raises(ValueError):
        CreateRelationshipStateUseCase(service).execute("s", "evolution", 999, [a1.id, a2.id])


def test_create_without_project_returns_none():
    service = ProjectService()
    assert CreateRelationshipStateUseCase(service).execute("s", "evolution", 1, []) is None


def test_fn034_update_state():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    a1, a2, a3 = make_agents(service, n=3)
    start = nm.block[0]
    s1 = CreateBlockUseCase(service).execute("Scene", lb="S1")
    state = CreateRelationshipStateUseCase(service).execute(
        "old", "evolution", start.id, [a1.id])
    result = UpdateRelationshipStateUseCase(service).execute(
        state, lb="new", typ="pivot", anchor_block_id=s1.id, agent_ids=[a2.id, a3.id],
        note="", content="new content")
    assert result is state
    assert state.lb == "new" and state.typ == "pivot" and state.anchor_block_id == s1.id
    assert state.note is None and state.content == "new content"  # "" clears the note
    assert state.modification_date_time is not None
    assert sorted(sa.agent_id for sa in nm.state_agent if sa.state_id == state.id) == sorted([a2.id, a3.id])
    assert service.is_modified is True
    with pytest.raises(ValueError):  # invalid type (FN037)
        UpdateRelationshipStateUseCase(service).execute(state, typ="unknown")
    with pytest.raises(ValueError):  # unknown anchor block
        UpdateRelationshipStateUseCase(service).execute(state, anchor_block_id=999)


def test_fn034_delete_state_cascades():
    service = make_service()
    nm = service.current_project.narrative_maps[0]
    a1 = make_agents(service, n=1)[0]
    start = nm.block[0]
    st1 = CreateRelationshipStateUseCase(service).execute("s1", "initial", start.id, [a1.id])
    st2 = CreateRelationshipStateUseCase(service).execute("s2", "final", start.id, [a1.id])
    nm.state_transition.append(State_transition(
        id=nm.get_next_id('state_transition'), from_state_id=st1.id, to_state_id=st2.id))
    assert DeleteRelationshipStateUseCase(service).execute(st1.id) is True
    assert nm.relationship_state == [st2]      # RG076: only st1 removed
    assert nm.state_transition == []           # its transition cascaded
    assert [sa.state_id for sa in nm.state_agent] == [st2.id]  # its links cascaded
    assert service.is_modified is True
    assert DeleteRelationshipStateUseCase(service).execute(st1.id) is False  # already gone
