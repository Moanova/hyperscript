# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : state_node.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""
State node of the "Relationships" workspace (TSK57, FN036).

Visual representation of a Relationship_state entity: same dimensions and
mechanisms as a narrative block node, but the border color is the STATE TYPE
color (`state_type_colors` indexed on `state_types`, config.json). The node
label shows the state type; the tooltip shows the label, note and anchor
block (RG054). The badge (bottom-right corner, same style as the Journeys
participation badge) shows the ANCHOR BLOCK label - it is the anchor
indicator, not an agent badge (agents participating in the state are edited
via the state's Edit dialog, never shown as badges).
"""

from PySide6.QtWidgets import QGraphicsEllipseItem, QGraphicsTextItem, QGraphicsItem
from PySide6.QtGui import QBrush, QPen, QFont, QColor

from core.models.data_model import Relationship_state
from core.models.view_model import NodeLayout
from ui.nodes.base_node import TypedNode
from ui.utils import theme
from config.config_loader import get as _get_config


class StateNode(TypedNode):
    """Visual representation of a Relationship_state in the "Relationships" view."""

    BADGE_DIAMETER = _get_config("journeys_view_badge_diameter_px", 16.0)
    BADGE_BG_COLOR = theme.color("badge_bg_color", theme.BADGE_BG_COLOR)
    BADGE_BORDER_COLOR = theme.color("badge_border_color", theme.BADGE_BORDER_COLOR)
    BADGE_TEXT_COLOR = theme.color("badge_text_color", theme.BADGE_TEXT_COLOR)

    def __init__(self, state: Relationship_state, layout: NodeLayout):
        super().__init__(state, layout)
        self._update_colors()
        self._init_anchor_badge()

    def _type_border_color(self) -> QColor:
        """Border color of the state's type (`state_type_colors`, config.json)."""
        return QColor(theme.state_type_color(getattr(self.entity, 'typ', 'evolution')))

    def _init_anchor_badge(self) -> None:
        """Create the anchor badge items, hidden until a label is set."""
        diameter = self.BADGE_DIAMETER
        self.anchor_badge = QGraphicsEllipseItem(0, 0, diameter, diameter, self)
        self.anchor_badge.setBrush(QBrush(self.BADGE_BG_COLOR))
        self.anchor_badge.setPen(QPen(self.BADGE_BORDER_COLOR))
        self.anchor_badge.setFlag(QGraphicsItem.ItemIsSelectable, False)
        self.anchor_badge.setFlag(QGraphicsItem.ItemIsMovable, False)

        self.anchor_badge_text = QGraphicsTextItem(self.anchor_badge)
        font = QFont("Arial", 7)
        font.setBold(True)
        self.anchor_badge_text.setFont(font)
        self.anchor_badge_text.setDefaultTextColor(self.BADGE_TEXT_COLOR)

        self.anchor_badge.hide()
        self._position_anchor_badge()

    def _position_anchor_badge(self) -> None:
        """Bottom-right corner of the node: two thirds of the badge inside,
        one third outside (same placement as the Journeys participation badge)."""
        if getattr(self, 'anchor_badge', None) is None:
            return
        diameter = self.BADGE_DIAMETER
        outside = round(diameter / 3)
        rect = self.rect()
        self.anchor_badge.setPos(rect.width() - diameter + outside,
                                 rect.height() - diameter + outside)
        text_rect = self.anchor_badge_text.boundingRect()
        self.anchor_badge_text.setPos(
            (diameter - text_rect.width()) / 2,
            (diameter - text_rect.height()) / 2
        )

    def refresh_anchor_badge(self, anchor_label: str = "") -> None:
        """Refresh the anchor badge with the anchor block's label (or hide it
        when the state has no defined anchor)."""
        self._anchor_label = anchor_label
        if anchor_label:
            text = anchor_label if len(anchor_label) <= 3 else anchor_label[:2] + "+"
            self.anchor_badge_text.setPlainText(text)
            self._position_anchor_badge()
            self.anchor_badge.show()
        else:
            self.anchor_badge.hide()
        self.update_entity_data()

    def update_entity_data(self) -> None:
        """Refresh label (state type) and tooltip (lb + note + anchor line)."""
        super().update_entity_data()
        anchor_line = f"Anchor: {self._anchor_label}" if getattr(self, '_anchor_label', '') else ""
        if anchor_line:
            tooltip = self.toolTip()
            self.setToolTip(tooltip + "\n" + anchor_line if tooltip else anchor_line)

    def update_from_layout(self) -> None:
        """Update visual properties, repositioning the badge after resize."""
        super().update_from_layout()
        self._position_anchor_badge()
