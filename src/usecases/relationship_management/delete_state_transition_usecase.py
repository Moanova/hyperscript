# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : delete_state_transition_usecase.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
from core.services.project_service import ProjectService


class DeleteStateTransitionUseCase:
    """FN040/SU013 (TSK56): delete a state transition (with prior confirmation
    in the UI). Returns True when the transition was removed."""

    def __init__(self, project_service: ProjectService):
        self.project_service = project_service

    def execute(self, transition_id: int) -> bool:
        """Delete the state transition; return True on success."""
        project = self.project_service.current_project
        if project is None:
            return False
        narrative_map = project.narrative_maps[0]  # MVP: single map
        kept = [t for t in narrative_map.state_transition if t.id != transition_id]
        if len(kept) == len(narrative_map.state_transition):
            return False
        narrative_map.state_transition[:] = kept
        self.project_service.set_modified(True)
        return True
