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
from core.models.data_model import (Agent, Block, NarrativeMap, Project,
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


    # ------------------------------------------------------------------
    # Anchor ordering and type-based anchoring (FN034 dialog, RG072)
    # ------------------------------------------------------------------
    @staticmethod
    def block_min_rank(narrative_map: NarrativeMap, block_id: int) -> int:
        """Minimum rank of a block across all journeys (its journey_node
        sequence_order values, RG044); 0 when the block has no attachment."""
        ranks = [jn.sequence_order for jn in narrative_map.journey_node
                 if jn.block_id == block_id]
        return min(ranks) if ranks else 0

    @staticmethod
    def ordered_anchor_block_ids(narrative_map: NarrativeMap) -> List[int]:
        """Block ids ordered by minimum rank across all journeys (ties by block
        id) - the FN034 ordering rule for the anchor block list of the state
        creation/edit dialog."""
        return sorted((b.id for b in narrative_map.block),
                      key=lambda bid: (RelationshipService.block_min_rank(narrative_map, bid), bid))

    @staticmethod
    def get_start_block(narrative_map: NarrativeMap) -> Optional[Block]:
        """The unique Start block of the map (RG025/RG068), or None."""
        return next((b for b in narrative_map.block if b.typ == "Start"), None)

    @staticmethod
    def check_anchor_for_type(narrative_map: NarrativeMap, typ: str, anchor_block_id: int) -> None:
        """RG072: anchoring depends on the state type - an `initial` state must be
        anchored to the map's unique Start block (RG068); a `final` state to an
        End block; the other types (evolution, pivot, condition) anchor freely to
        any narrative block. Raises ValueError on violation."""
        anchor = next((b for b in narrative_map.block if b.id == anchor_block_id), None)
        if anchor is None:
            raise ValueError("Unknown anchor block id")
        if typ == "initial":
            start = RelationshipService.get_start_block(narrative_map)
            if start is None or anchor.id != start.id:
                raise ValueError("An 'initial' state must be anchored to the Start block")  # RG072
        elif typ == "final":
            if anchor.typ != "End":
                raise ValueError("A 'final' state must be anchored to an End block")  # RG072

    # ------------------------------------------------------------------
    # State transitions (RG073/RG074/RG075)
    # ------------------------------------------------------------------
    @staticmethod
    def find_state_transition(narrative_map: NarrativeMap,
                              from_state_id: int, to_state_id: int) -> Optional[State_transition]:
        """RG073: the unique state transition of the ordered (source, target)
        pair, or None."""
        for t in narrative_map.state_transition:
            if t.from_state_id == from_state_id and t.to_state_id == to_state_id:
                return t
        return None

    @staticmethod
    def states_of_journey(narrative_map: NarrativeMap, journey_id: int) -> List[Relationship_state]:
        """RG075: the relationship states belonging to a journey = those whose
        anchor block is attached to it (derived, never stored)."""
        anchor_ids = {jn.block_id for jn in narrative_map.journey_node
                      if jn.journey_id == journey_id}
        return [s for s in narrative_map.relationship_state if s.anchor_block_id in anchor_ids]

    @staticmethod
    def would_create_cycle(narrative_map: NarrativeMap,
                           from_state_id: int, to_state_id: int) -> bool:
        """RG074: adding the transition from -> to creates a cycle in the state
        sequence of a journey iff, within that journey's states (anchor blocks
        attached to it), `to` can already reach `from`. Branching at
        pivot/condition states stays possible at the graph level."""
        if from_state_id == to_state_id:
            return True
        anchor_of = {s.id: s.anchor_block_id for s in narrative_map.relationship_state}
        if from_state_id not in anchor_of or to_state_id not in anchor_of:
            return False
        journeys_of = lambda bid: {jn.journey_id for jn in narrative_map.journey_node
                                   if jn.block_id == bid}
        common = journeys_of(anchor_of[from_state_id]) & journeys_of(anchor_of[to_state_id])
        adjacency: Dict[int, List[int]] = {}
        for t in narrative_map.state_transition:
            adjacency.setdefault(t.from_state_id, []).append(t.to_state_id)
        for journey_id in common:
            state_ids = {s.id for s in RelationshipService.states_of_journey(narrative_map, journey_id)}
            # BFS from `to` to `from` inside this journey's subgraph
            seen = {to_state_id}
            stack = [to_state_id]
            while stack:
                current = stack.pop()
                if current == from_state_id:
                    return True
                for nxt in adjacency.get(current, []):
                    if nxt in state_ids and nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
        return False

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
