# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : create_state_transition_usecase.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
from typing import Optional

from core.models.data_model import State_transition
from core.services.project_service import ProjectService
from core.services.relationship_service import RelationshipService


class CreateStateTransitionUseCase:
    """FN040/RG073/RG074 (TSK56): create a directed transition between two
    distinct relationship states (source -> target) with a note.

    Refused (returns None) when a transition already exists for the ordered
    pair (RG073) or when the new transition would create a cycle in the state
    sequence of a journey (RG074). Raises ValueError on invalid input (unknown
    or identical states)."""

    def __init__(self, project_service: ProjectService):
        self.project_service = project_service

    def execute(self, from_state_id: int, to_state_id: int,
                note: Optional[str] = None) -> Optional[State_transition]:
        """Create the state transition; return it, or None when refused."""
        project = self.project_service.current_project
        if project is None:
            return None
        narrative_map = project.narrative_maps[0]  # MVP: single map
        if from_state_id == to_state_id:
            raise ValueError("A state transition links two distinct states")  # RG073
        if RelationshipService.get_state(narrative_map, from_state_id) is None \
                or RelationshipService.get_state(narrative_map, to_state_id) is None:
            raise ValueError("Unknown state id")
        if RelationshipService.find_state_transition(
                narrative_map, from_state_id, to_state_id) is not None:
            return None  # RG073: duplicate ordered pair refused
        if RelationshipService.would_create_cycle(narrative_map, from_state_id, to_state_id):
            return None  # RG074: cycle in a journey's state sequence refused
        transition = State_transition(
            id=narrative_map.get_next_id('state_transition'),
            from_state_id=from_state_id,
            to_state_id=to_state_id,
            note=(note if note and note.strip() else None),
        )
        narrative_map.state_transition.append(transition)
        self.project_service.set_modified(True)
        return transition
