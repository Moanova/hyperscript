# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : state_dialog.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Relationship-state creation/edition dialog (TSK57, FN034/SU011).

Fields: label, state type (combo from the `state_types` configuration list,
FN037), anchor block (combo ordered by minimum rank across all journeys,
FN034; constrained by RG072 in the use case), participating agents
(multiple-choice list, unique per state - RG071), note, content.

get_values() returns {'lb', 'typ', 'anchor_block_id', 'agent_ids', 'note', 'content'}.
"""
from typing import List, Optional

from PySide6.QtWidgets import QLineEdit, QComboBox, QListWidget, QListWidgetItem
from PySide6.QtCore import Qt

from core.models.data_model import Agent, NarrativeMap, Relationship_state
from core.services.relationship_service import RelationshipService
from ui.dialogs.base_dialog import FormDialog


class StateDialog(FormDialog):
    """Creation/edition dialog of a relationship state."""

    AGENTS_LIST_MAX_HEIGHT_PX = 120

    def __init__(self, agents: List[Agent], narrative_map: NarrativeMap,
                 entity: Optional[Relationship_state] = None, parent=None,
                 anchor_block_ids=None):
        """
        Args:
            agents: the project's Agent entities
            narrative_map: the narrative map (anchor block list)
            entity: the Relationship_state being edited, or None for creation
            anchor_block_ids: optional set of block ids allowed in the anchor
                combo (TSK63: journey filter); None = all blocks
        """
        super().__init__(parent)
        self._agents = list(agents)
        self._narrative_map = narrative_map
        self._anchor_block_ids = anchor_block_ids
        self.entity = entity
        self._setup_ui("Edit State" if entity is not None else "New State")
        self._setup_content()

    def _setup_content(self):
        entity = self.entity
        # Label
        self.lb_edit = QLineEdit()
        self.lb_edit.setText(getattr(entity, 'lb', '') or '')
        self.form.addRow("Label:", self.lb_edit)

        # State type (FN037: the configuration list)
        self.typ_combo = QComboBox()
        self.typ_combo.addItems(RelationshipService.state_types())
        if entity is not None and entity.typ in RelationshipService.state_types():
            self.typ_combo.setCurrentText(entity.typ)
        self.form.addRow("State type:", self.typ_combo)

        # Anchor block (FN034 ordering; RG072 enforced by the use case; TSK63:
        # restricted to anchor_block_ids when the journey filter is active)
        blocks = {b.id: b for b in self._narrative_map.block}
        self.block_combo = QComboBox()
        for block_id in RelationshipService.ordered_anchor_block_ids(self._narrative_map):
            if self._anchor_block_ids is not None and block_id not in self._anchor_block_ids:
                continue
            b = blocks[block_id]
            self.block_combo.addItem(f"{b.lb} ({b.typ})", block_id)
        if entity is not None:
            idx = self.block_combo.findData(entity.anchor_block_id)
            if idx >= 0:
                self.block_combo.setCurrentIndex(idx)
        self.form.addRow("Anchor block:", self.block_combo)

        # Participating agents (RG071: unique per state)
        current = set()
        if entity is not None:
            current = set(RelationshipService.get_state_agent_ids(self._narrative_map, entity.id))
        self.agents_list = QListWidget()
        for agent in sorted(self._agents, key=lambda a: (a.lb, a.id)):
            item = QListWidgetItem(f"{agent.lb} ({agent.typ})")
            item.setData(Qt.ItemDataRole.UserRole, agent.id)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Checked if agent.id in current else Qt.CheckState.Unchecked)
            self.agents_list.addItem(item)
        self.agents_list.setMaximumHeight(self.AGENTS_LIST_MAX_HEIGHT_PX)
        self.form.addRow("Agents:", self.agents_list)

        # Note + content
        self._add_note_field(getattr(entity, 'note', None) or "")
        self._add_content_field(getattr(entity, 'content', None) or "")

        self._add_error_label()

    def _validate(self):
        if not self.lb_edit.text().strip():
            self.error_label.setText("Label cannot be empty")
            return
        if self.block_combo.currentData() is None:
            self.error_label.setText("An anchor block is required")  # RG071
            return
        self.accept()

    def get_agent_ids(self) -> List[int]:
        """Return the ids of the checked agents."""
        ids = []
        for i in range(self.agents_list.count()):
            item = self.agents_list.item(i)
            if item.checkState() == Qt.CheckState.Checked:
                ids.append(item.data(Qt.ItemDataRole.UserRole))
        return ids

    def get_values(self) -> dict:
        """Return the values entered by the user."""
        return {
            'lb': self.lb_edit.text().strip(),
            'typ': self.typ_combo.currentText(),
            'anchor_block_id': self.block_combo.currentData(),
            'agent_ids': self.get_agent_ids(),
            'note': self.note_edit.toPlainText(),
            'content': self.content_edit.toPlainText(),
        }
