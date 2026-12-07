# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : update_relationship_state_usecase.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
from datetime import datetime
from typing import List, Optional

from core.models.data_model import Relationship_state, StateAgent
from core.services.project_service import ProjectService
from core.services.participation_service import ParticipationService
from core.services.relationship_service import RelationshipService


class UpdateRelationshipStateUseCase:
    """FN034/RG071 (TSK54 rework): edit a relationship state - label, state
    type, anchor block, participating agents (StateAgent links, unique per
    (state, agent)), note, content."""

    def __init__(self, project_service: ProjectService):
        self.project_service = project_service

    def execute(self, state: Relationship_state, lb: Optional[str] = None,
                typ: Optional[str] = None, anchor_block_id: Optional[int] = None,
                agent_ids: Optional[List[int]] = None, note: Optional[str] = None,
                content: Optional[str] = None) -> Relationship_state:
        # None means "unchanged"; pass "" to clear note/content
        """Apply the updates to the relationship state and return it."""
        project = self.project_service.current_project
        narrative_map = project.narrative_maps[0]  # MVP: single map
        if lb is not None:
            state.lb = lb
        if typ is not None:
            if not RelationshipService.validate_state_type(typ):  # FN037
                raise ValueError(f"Invalid relationship state type: {typ}. "
                                 f"Must be one of: {RelationshipService.state_types()}")
            state.typ = typ
        if anchor_block_id is not None and anchor_block_id != state.anchor_block_id:
            if ParticipationService.get_block(narrative_map, anchor_block_id) is None:
                raise ValueError("Unknown anchor block id")
            state.anchor_block_id = anchor_block_id
        # RG072: the resulting (type, anchor) pair must satisfy the anchoring rule
        RelationshipService.check_anchor_for_type(narrative_map, state.typ, state.anchor_block_id)
        if agent_ids is not None:
            for agent_id in agent_ids:
                if ParticipationService.get_agent(project, agent_id) is None:
                    raise ValueError("Unknown agent id")
            narrative_map.state_agent[:] = [sa for sa in narrative_map.state_agent
                                            if sa.state_id != state.id]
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
        if note is not None:
            state.note = note if note.strip() else None
        if content is not None:
            state.content = content if content.strip() else None
        state.modification_date_time = datetime.now()
        self.project_service.set_modified(True)
        return state
