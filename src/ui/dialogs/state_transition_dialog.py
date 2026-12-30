# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : state_transition_dialog.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""State-transition creation/edition dialog (TSK57, FN040/SU013).

Creation: choice of the source state and the target state (combos of the
map's relationship states) + a note. Edition: note only (the ordered pair is
fixed at creation). The pair uniqueness (RG073) and the cycle refusal (RG074)
are enforced by the use case.

get_values() returns {'from_state_id', 'to_state_id', 'note'} (edition:
{'note'} with the pair unchanged).
"""
from typing import List, Optional

from PySide6.QtWidgets import QComboBox, QTextEdit, QSizePolicy

from core.models.data_model import NarrativeMap, State_transition, Relationship_state
from ui.dialogs.base_dialog import FormDialog


class StateTransitionDialog(FormDialog):
    """Creation/edition dialog of a state transition."""

    def __init__(self, narrative_map: NarrativeMap,
                 transition: Optional[State_transition] = None, parent=None):
        """
        Args:
            narrative_map: the narrative map (state lists)
            transition: the State_transition being edited, or None for creation
        """
        super().__init__(parent)
        self._narrative_map = narrative_map
        self.transition = transition
        self._setup_ui("Edit State Transition" if transition is not None else "New State Transition")
        self._setup_content()

    def _state_combo(self, states: List[Relationship_state], current_id: Optional[int] = None) -> QComboBox:
        combo = QComboBox()
        for s in sorted(states, key=lambda s: (s.lb, s.id)):
            combo.addItem(f"{s.lb} ({s.typ})", s.id)
        if current_id is not None:
            idx = combo.findData(current_id)
            if idx >= 0:
                combo.setCurrentIndex(idx)
        return combo

    def _setup_content(self):
        states = self._narrative_map.relationship_state
        if self.transition is None:
            # Creation: source + target choices (RG073: ordered pair)
            self.source_combo = self._state_combo(states)
            self.target_combo = self._state_combo(states)
            self.form.addRow("From state:", self.source_combo)
            self.form.addRow("To state:", self.target_combo)
        # Note (compact area)
        self.note_edit = QTextEdit()
        self.note_edit.setPlainText(getattr(self.transition, 'note', None) or "")
        self.note_edit.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.note_edit.setMaximumHeight(self.NOTE_MAX_HEIGHT_PX)
        self.form.addRow("Note:", self.note_edit)
        self._add_error_label()

    def _validate(self):
        if self.transition is None:
            if self.source_combo.currentData() is None or self.target_combo.currentData() is None:
                self.error_label.setText("Source and target states are required")
                return
            if self.source_combo.currentData() == self.target_combo.currentData():
                self.error_label.setText("Source and target must be two distinct states")  # RG073
                return
        self.accept()

    def get_values(self) -> dict:
        """Return the values entered by the user."""
        values = {'note': self.note_edit.toPlainText()}
        if self.transition is None:
            values['from_state_id'] = self.source_combo.currentData()
            values['to_state_id'] = self.target_combo.currentData()
        return values
