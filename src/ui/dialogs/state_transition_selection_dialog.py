# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : state_transition_selection_dialog.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""State-transition selection dialog (TSK57, FN040).

Lists the state transitions of the map; Ok returns the selected one (Ok
disabled until a selection is made). A transition is always selected at
opening (row 0). Row text: "source lb -> target lb".

Use get_selected_transition() after exec() == Accepted.
"""
from typing import List, Optional

from core.models.data_model import NarrativeMap, State_transition
from ui.dialogs.base_dialog import SelectionDialog


class StateTransitionSelectionDialog(SelectionDialog):
    """Single-choice state-transition selection dialog."""

    def __init__(self, transitions: List[State_transition], narrative_map: NarrativeMap,
                 parent=None, title: str = "Select State Transition"):
        self._narrative_map = narrative_map
        super().__init__(transitions, parent=parent, title=title)
        self.list_widget.setCurrentRow(0)  # fires _selection_changed

    def _item_text(self, transition: State_transition) -> str:
        states = {s.id: s for s in self._narrative_map.relationship_state}
        src = states.get(transition.from_state_id)
        dst = states.get(transition.to_state_id)
        src_lb = src.lb if src else "?"
        dst_lb = dst.lb if dst else "?"
        return f"{src_lb} -> {dst_lb}"

    def get_selected_transition(self) -> Optional[State_transition]:
        """Return the selected State_transition, or None if there is no selection."""
        return self.get_selected()
