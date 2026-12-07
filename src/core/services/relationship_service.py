# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : relationship_service.py
# Version      : 2
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""
Relationship-state business logic (TSK54 rework, RG071-RG077, FN034/FN037).

A relationship is a chain of relationship states (Relationship_state) linked
by directed state transitions (State_transition, RG073). Each state is anchored
to exactly one narrative block (RG071); its journey membership is derived from
the anchor block (RG075), never stored. Agents participate in a state through
StateAgent links (unique per (state_id, agent_id)).

No Qt dependency (RG058).
"""

from typing import Dict, List, Optional

from config.config_loader import get as _get_config
from core.models.data_model import (Agent, NarrativeMap, Project,
                                    Relationship_state, State_transition, StateAgent)


class RelationshipService:
    """Pure business logic on relationship states; no Qt dependency (RG058)."""

    @staticmethod
    def state_types() -> List[str]:
        """FN037: the configurable list of relationship state types (config.json)."""
        return list(_get_config("state_types", []))

    @staticmethod
    def validate_state_type(typ: str) -> bool:
        """FN037: a state type must belong to the configured list."""
        return typ in RelationshipService.state_types()

    @staticmethod
    def get_state(narrative_map: NarrativeMap, state_id: int) -> Optional[Relationship_state]:
        """Return the relationship state with the given id, or None."""
        for s in narrative_map.relationship_state:
            if s.id == state_id:
                return s
        return None

    @staticmethod
    def get_block_states(narrative_map: NarrativeMap, block_id: int) -> List[Relationship_state]:
        """All the relationship states anchored to a block (RG071/RG075: membership
        in journeys derives from the anchor block)."""
        return [s for s in narrative_map.relationship_state if s.anchor_block_id == block_id]

    @staticmethod
    def state_transitions_from(narrative_map: NarrativeMap, state_id: int) -> List[State_transition]:
        """Outgoing state transitions of the given state (RG073)."""
        return [t for t in narrative_map.state_transition if t.from_state_id == state_id]

    @staticmethod
    def state_transitions_to(narrative_map: NarrativeMap, state_id: int) -> List[State_transition]:
        """Incoming state transitions of the given state (RG073)."""
        return [t for t in narrative_map.state_transition if t.to_state_id == state_id]

    @staticmethod
    def get_state_agents(narrative_map: NarrativeMap, state_id: int) -> List[StateAgent]:
        """All the StateAgent links of a state (the agents participating in it)."""
        return [sa for sa in narrative_map.state_agent if sa.state_id == state_id]

    @staticmethod
    def get_state_agent_ids(narrative_map: NarrativeMap, state_id: int) -> List[int]:
        """Ids of the agents participating in the given state."""
        return [sa.agent_id for sa in RelationshipService.get_state_agents(narrative_map, state_id)]

    @staticmethod
    def get_agent_states(narrative_map: NarrativeMap, agent_id: int) -> List[Relationship_state]:
        """All the relationship states the agent participates in (via StateAgent)."""
        state_ids = {sa.state_id for sa in narrative_map.state_agent if sa.agent_id == agent_id}
        return [s for s in narrative_map.relationship_state if s.id in state_ids]

    @staticmethod
    def get_agent_state_links(project: Project, agent_id: int) -> List[StateAgent]:
        """All the StateAgent links of an agent, across all the map(s) of the project."""
        result = []
        for narrative_map in project.narrative_maps:
            result.extend(sa for sa in narrative_map.state_agent if sa.agent_id == agent_id)
        return result

    @staticmethod
    def agents_of_state(narrative_map: NarrativeMap, state_id: int,
                        agent_by_id: Optional[Dict[int, Agent]] = None) -> List[Agent]:
        """The Agent entities participating in the given state."""
        ids = RelationshipService.get_state_agent_ids(narrative_map, state_id)
        if agent_by_id is not None:
            return [agent_by_id[a] for a in ids if a in agent_by_id]
        return []

    @staticmethod
    def remove_state_cascade(narrative_map: NarrativeMap, state_id: int) -> Dict[str, list]:
        """RG076: remove a state with its cascade - its state transitions (both
        directions) and its StateAgent links. Returns the removed elements."""
        removed = {
            'relationship_state': [s for s in narrative_map.relationship_state if s.id == state_id],
            'state_transition': (RelationshipService.state_transitions_from(narrative_map, state_id)
                                 + RelationshipService.state_transitions_to(narrative_map, state_id)),
            'state_agent': RelationshipService.get_state_agents(narrative_map, state_id),
        }
        narrative_map.relationship_state[:] = [s for s in narrative_map.relationship_state if s.id != state_id]
        narrative_map.state_transition[:] = [t for t in narrative_map.state_transition
                                             if t.from_state_id != state_id and t.to_state_id != state_id]
        narrative_map.state_agent[:] = [sa for sa in narrative_map.state_agent if sa.state_id != state_id]
        return removed

    @staticmethod
    def remove_block_states_cascade(narrative_map: NarrativeMap, block_id: int) -> Dict[str, list]:
        """RG076: remove every state anchored to the block, with their state
        transitions and StateAgent links. Returns the removed elements."""
        removed = {'relationship_state': [], 'state_transition': [], 'state_agent': []}
        for s in RelationshipService.get_block_states(narrative_map, block_id):
            part = RelationshipService.remove_state_cascade(narrative_map, s.id)
            for key in removed:
                removed[key].extend(part[key])
        return removed

    @staticmethod
    def remove_agent_state_links(narrative_map: NarrativeMap, agent_id: int) -> List[StateAgent]:
        """RG076/RG033: remove every StateAgent link of the agent. Returns the
        removed links."""
        removed = [sa for sa in narrative_map.state_agent if sa.agent_id == agent_id]
        narrative_map.state_agent[:] = [sa for sa in narrative_map.state_agent if sa.agent_id != agent_id]
        return removed
