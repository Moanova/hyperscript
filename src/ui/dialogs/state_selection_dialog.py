# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : state_selection_dialog.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Relationship-state selection dialog (TSK57, FN034).

Lists the relationship states of the map; Ok returns the selected state (Ok
disabled until a selection is made). A state is always selected at opening
(row 0). Row text: "lb (typ) @ anchor block label".

Use get_selected_state() after exec() == Accepted.
"""
from typing import List, Optional

from core.models.data_model import NarrativeMap, Relationship_state
from ui.dialogs.base_dialog import SelectionDialog


class StateSelectionDialog(SelectionDialog):
    """Single-choice relationship-state selection dialog."""

    def __init__(self, states: List[Relationship_state], narrative_map: NarrativeMap,
                 parent=None, title: str = "Select State"):
        self._narrative_map = narrative_map
        super().__init__(states, parent=parent, title=title)
        self.list_widget.setCurrentRow(0)  # fires _selection_changed

    def _item_text(self, state: Relationship_state) -> str:
        anchor = next((b for b in self._narrative_map.block
                       if b.id == state.anchor_block_id), None)
        anchor_lb = anchor.lb if anchor else "?"
        return f"{state.lb} ({state.typ}) @ {anchor_lb}"

    def get_selected_state(self) -> Optional[Relationship_state]:
        """Return the selected Relationship_state, or None if there is no selection."""
        return self.get_selected()
