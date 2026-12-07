# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : delete_relationship_state_usecase.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
from core.services.project_service import ProjectService
from core.services.relationship_service import RelationshipService


class DeleteRelationshipStateUseCase:
    """FN034/RG076 (TSK54 rework): delete a relationship state with its
    cascade (state transitions and StateAgent links), with prior confirmation
    in the UI. Returns True when the state was removed."""

    def __init__(self, project_service: ProjectService):
        self.project_service = project_service

    def execute(self, state_id: int) -> bool:
        """Delete the state and its cascade; return True on success."""
        project = self.project_service.current_project
        if project is None:
            return False
        narrative_map = project.narrative_maps[0]  # MVP: single map
        before = len(narrative_map.relationship_state)
        RelationshipService.remove_state_cascade(narrative_map, state_id)
        if len(narrative_map.relationship_state) == before:
            return False
        self.project_service.set_modified(True)
        return True
