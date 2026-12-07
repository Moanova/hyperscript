# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : create_relationship_state_usecase.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
from typing import List, Optional

from core.models.data_model import Relationship_state, StateAgent
from core.services.project_service import ProjectService
from core.services.participation_service import ParticipationService
from core.services.relationship_service import RelationshipService


class CreateRelationshipStateUseCase:
    """FN034/RG071 (TSK54 rework): create a relationship state - typed (the
    type is read from the configuration list, FN037), anchored to exactly one
    block, with its participating agents (StateAgent links, unique per
    (state, agent)). Raises ValueError on invalid input (unknown agent/block,
    invalid state type)."""

    def __init__(self, project_service: ProjectService):
        self.project_service = project_service

    def execute(self, lb: str, typ: str, anchor_block_id: int, agent_ids: List[int],
                note: Optional[str] = None, content: Optional[str] = None) -> Optional[Relationship_state]:
        """Create the relationship state and its StateAgent links; return the state."""
        project = self.project_service.current_project
        if project is None:
            return None
        narrative_map = project.narrative_maps[0]  # MVP: single map
        if not RelationshipService.validate_state_type(typ):  # FN037
            raise ValueError(f"Invalid relationship state type: {typ}. "
                             f"Must be one of: {RelationshipService.state_types()}")
        if ParticipationService.get_block(narrative_map, anchor_block_id) is None:
            raise ValueError("Unknown anchor block id")
        RelationshipService.check_anchor_for_type(narrative_map, typ, anchor_block_id)  # RG072
        for agent_id in agent_ids:
            if ParticipationService.get_agent(project, agent_id) is None:
                raise ValueError("Unknown agent id")
        state = Relationship_state(
            id=narrative_map.get_next_id('relationship_state'),
            lb=lb,
            typ=typ,  # validated by Relationship_state.__post_init__
            anchor_block_id=anchor_block_id,  # mandatory anchor (RG071)
            note=(note if note and note.strip() else None),
            content=(content if content and content.strip() else None),
        )
        narrative_map.relationship_state.append(state)
        seen = set()
        for agent_id in agent_ids:  # RG071: unique (state, agent) pair
            if agent_id in seen:
                continue
            seen.add(agent_id)
            narrative_map.state_agent.append(StateAgent(
                id=narrative_map.get_next_id('state_agent'),
                state_id=state.id,
                agent_id=agent_id,
            ))
        self.project_service.set_modified(True)
        return state
