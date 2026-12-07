# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : update_state_transition_usecase.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
from datetime import datetime
from typing import Optional

from core.models.data_model import State_transition
from core.services.project_service import ProjectService


class UpdateStateTransitionUseCase:
    """FN040/SU013 (TSK56): edit a state transition - only its note (the
    source/target pair is fixed at creation)."""

    def __init__(self, project_service: ProjectService):
        self.project_service = project_service

    def execute(self, transition: State_transition,
                note: Optional[str] = None) -> State_transition:
        # None means "unchanged"; pass "" to clear the note
        """Apply the note update to the state transition and return it."""
        if note is not None:
            transition.note = note if note.strip() else None
        transition.modification_date_time = datetime.now()
        self.project_service.set_modified(True)
        return transition
