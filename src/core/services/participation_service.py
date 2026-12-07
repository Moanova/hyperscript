# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : participation_service.py
# Version      : 1
# Date         : 2026-11-17
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""
Participation helpers (RG032/RG033, TSK17).

A participation links an agent (project level) to a block of a narrative map
(SU008). RG032: at most one participation per (block, agent) pair.
RG033: deleting an agent cascades to all its participations and to its
StateAgent links (relationship states, RG076).
RG041: journey membership is derived from the block - participations and
relationship states carry no journey attachment of their own.
"""

from typing import Dict, List, Optional

from core.models.data_model import Agent, Block, NarrativeMap, Participation, Project, StateAgent
from core.services.relationship_service import RelationshipService


class ParticipationService:
    """Pure business logic on participations; no Qt dependency (RG058)."""

    @staticmethod
    def get_agent(project: Project, agent_id: int) -> Optional[Agent]:
        """Return the project agent with the given id, or None."""
        for a in project.agent:
            if a.id == agent_id:
                return a
        return None

    @staticmethod
    def get_block(narrative_map: NarrativeMap, block_id: int) -> Optional[Block]:
        """Return the narrative-map block with the given id, or None."""
        for b in narrative_map.block:
            if b.id == block_id:
                return b
        return None

    @staticmethod
    def find_participation(narrative_map: NarrativeMap, block_id: int,
                           agent_id: int) -> Optional[Participation]:
        """RG032: the participation between a block and an agent, or None."""
        for p in narrative_map.participation:
            if p.block_id == block_id and p.agent_id == agent_id:
                return p
        return None

    @staticmethod
    def get_block_participations(narrative_map: NarrativeMap, block_id: int) -> List[Participation]:
        """Return the participations anchored on the given block."""
        return [p for p in narrative_map.participation if p.block_id == block_id]

    @staticmethod
    def get_agent_participations(project: Project, agent_id: int) -> List[Participation]:
        """All the participations of an agent, across all the map(s) of the project."""
        result = []
        for narrative_map in project.narrative_maps:
            result.extend(p for p in narrative_map.participation if p.agent_id == agent_id)
        return result

    @staticmethod
    def get_agent_state_links(project: Project, agent_id: int) -> List[StateAgent]:
        """All the StateAgent links of an agent (relationship states it
        participates in), across all maps."""
        return RelationshipService.get_agent_state_links(project, agent_id)

    @staticmethod
    def cascade_delete_agent(project: Project, agent_id: int) -> Dict[str, int]:
        """RG033/RG076: remove every participation and StateAgent link of the
        agent, across all the map(s) of the project. Returns the removal
        counts (for the UI information message)."""
        counts = {'participation': 0, 'state_agent': 0}
        for narrative_map in project.narrative_maps:
            kept_p = []
            for p in narrative_map.participation:
                if p.agent_id == agent_id:
                    counts['participation'] += 1
                else:
                    kept_p.append(p)
            narrative_map.participation[:] = kept_p
            counts['state_agent'] += len(
                RelationshipService.remove_agent_state_links(narrative_map, agent_id))
        return counts
