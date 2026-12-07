# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : relationships_workspace.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""
Relationships workspace (TSK57): the QGraphicsView of the "Relationships" tab.

Graph of relationship states (StateNode) linked by state transitions
(Connection), same appearance and mechanisms as the "Journeys" view (FN036):
grid, snap on release, single selection (RG049), port-to-port state-transition
creation (FN040), dimmed + disabled items outside the active filters
(RG048/RG077), right-click selects the item under the cursor (RG055).

The workspace NEVER writes the business model (RG058): it emits signals and
the MainWindow applies the use cases (RG071-RG074 validation).
"""
import logging
from typing import Dict, Optional

from PySide6.QtWidgets import QGraphicsView, QGraphicsEllipseItem, QGraphicsItem
from PySide6.QtCore import Qt, QPointF, Signal
from PySide6.QtGui import QColor, QPen, QPainterPath

from core.models.view_model import WorkspaceLayout
from core.models.data_model import Relationship_state, State_transition
from core.services.layout_service import LayoutService
from core.services.journey_filter_service import JourneyFilterService
from core.services.agent_filter_service import AgentFilterService
from ui.nodes.state_node import StateNode
from ui.nodes.connection import Connection
from ui.views.base_workspace import BaseGraphicsWorkspace
from ui.utils import theme
from config.config_loader import get as _get_config

_GRID_MINOR_SIZE = _get_config("grid_minor_size", 20)
_GRID_MAJOR_SIZE = _get_config("grid_major_size", 80)
_TEMP_CONNECTION_COLOR = _get_config("temp_connection_color", theme.CONNECTION_COLOR)

logger = logging.getLogger(__name__)

# Distance (px) to a port for a click to count as a port click
_PORT_CLICK_THRESHOLD = 15


class RelationshipsWorkspace(BaseGraphicsWorkspace):
    """Workspace of the "Relationships" view: state cards + state transitions."""

    # Emitted when the user traced a state transition from a source state's
    # outgoing port to a target state's incoming port (FN040); MainWindow
    # applies the CreateStateTransitionUseCase (RG073/RG074 validation)
    state_transition_created = Signal(object, object)  # source StateNode, target StateNode

    # Emitted when the single selection changes (RG049)
    selection_changed = Signal(object)  # StateNode/Connection or None

    def __init__(self, narrative_map=None, info_bar=None, main_window=None):
        super().__init__()
        self.narrative_map = narrative_map

        self.grid_lines = []
        self._state_nodes: Dict[int, StateNode] = {}
        self._connections: Dict[int, Connection] = {}

        self._init_view(info_bar=info_bar, main_window=main_window)
        self._draw_grid()

        self.setAcceptDrops(True)

        # State-transition creation mode (traced from the source's outgoing port)
        self.transition_creation_mode = False
        self.temp_connection = None
        self.source_node = None
        self.waiting_for_source = False
        self.waiting_for_target = False

        # Filters (FN029/FN039, RG048/RG063/RG077): visual only, off by default,
        # not persisted (RG047); RG064: both active = intersection
        self.journey_filter_active = False
        self.agent_filter_agent_id: Optional[int] = None

    def _on_scroll_changed(self, value) -> None:
        """Scroll repaint hook of the base view: redraw the grid."""
        self._draw_grid()

    # ------------------------------------------------------------------
    # Grid / scene geometry
    # ------------------------------------------------------------------

    def _draw_grid(self):
        """Draw grid lines for the visible viewport area only (z=-2, strictly
        below the connections at z=-1)."""
        for line in self.grid_lines:
            if self.scene.items().count(line):
                self.scene.removeItem(line)
        self.grid_lines.clear()

        viewport_rect = self.viewport().rect()
        scene_rect = self.mapToScene(viewport_rect).boundingRect()
        margin = 100
        scene_rect.adjust(-margin, -margin, margin, margin)

        pen_main = QPen(QColor(theme.GRID_MINOR_COLOR))
        pen_main.setWidth(1)
        start_x = int(scene_rect.left() - (scene_rect.left() % _GRID_MINOR_SIZE))
        for x in range(start_x, int(scene_rect.right()) + _GRID_MINOR_SIZE, _GRID_MINOR_SIZE):
            line = self.scene.addLine(x, scene_rect.top(), x, scene_rect.bottom(), pen_main)
            line.setZValue(-2)
            self.grid_lines.append(line)
        start_y = int(scene_rect.top() - (scene_rect.top() % _GRID_MINOR_SIZE))
        for y in range(start_y, int(scene_rect.bottom()) + _GRID_MINOR_SIZE, _GRID_MINOR_SIZE):
            line = self.scene.addLine(scene_rect.left(), y, scene_rect.right(), y, pen_main)
            line.setZValue(-2)
            self.grid_lines.append(line)

        pen_sub = QPen(QColor(theme.GRID_MAJOR_COLOR))
        pen_sub.setWidth(1)
        start_x = int(scene_rect.left() - (scene_rect.left() % _GRID_MAJOR_SIZE))
        for x in range(start_x, int(scene_rect.right()) + _GRID_MAJOR_SIZE, _GRID_MAJOR_SIZE):
            line = self.scene.addLine(x, scene_rect.top(), x, scene_rect.bottom(), pen_sub)
            line.setZValue(-2)
            self.grid_lines.append(line)
        start_y = int(scene_rect.top() - (scene_rect.top() % _GRID_MAJOR_SIZE))
        for y in range(start_y, int(scene_rect.bottom()) + _GRID_MAJOR_SIZE, _GRID_MAJOR_SIZE):
            line = self.scene.addLine(scene_rect.left(), y, scene_rect.right(), y, pen_sub)
            line.setZValue(-2)
            self.grid_lines.append(line)

    def resizeEvent(self, event):
        """Redraw the grid for the new visible area."""
        super().resizeEvent(event)
        self._draw_grid()

    def showEvent(self, event):
        """Redraw the grid when the tab is first shown (hidden pages get no
        resize event at populate time)."""
        super().showEvent(event)
        self._draw_grid()

    # ------------------------------------------------------------------
    # Mouse events: selection (RG049) + state-transition creation (FN040)
    # ------------------------------------------------------------------

    def mouseMoveEvent(self, event):
        """Update the temp trace, then auto-scroll on drag."""
        QGraphicsView.mouseMoveEvent(self, event)
        if self.transition_creation_mode and self.temp_connection and self.source_node:
            self._update_temp_connection(self.mapToScene(event.position().toPoint()))
        self._auto_scroll_on_drag(event)

    def mousePressEvent(self, event):
        """Single selection (RG049); in creation mode, port selection."""
        item = self.itemAt(event.position().toPoint())
        if item is not None and not item.isEnabled():
            item = None  # outside the active filters: behaves as empty area

        if self.transition_creation_mode and event.button() == Qt.LeftButton:
            self._handle_port_selection(item, event)
            return

        super().mousePressEvent(event)

        if event.button() == Qt.LeftButton:
            if item is None:
                self._clear_all_selections()
            elif item.isEnabled() and item.isVisible():
                if item.flags() & QGraphicsItem.ItemIsSelectable:
                    self._select_item_only(item)

    def _handle_port_selection(self, item, event):
        """Port clicks during state-transition creation: outgoing port of the
        source state first, then incoming port of the target state."""
        node = None
        is_output = False
        for candidate in reversed(self.items(event.position().toPoint())):
            if candidate is self.temp_connection:
                continue
            if not candidate.isEnabled():
                continue
            parent = candidate.parentItem()
            if isinstance(candidate, QGraphicsEllipseItem) and isinstance(parent, StateNode):
                node = parent
                is_output = (candidate is parent.output_port)
                break
            if isinstance(candidate, StateNode):
                mouse_scene_pos = self.mapToScene(event.position().toPoint())
                if (mouse_scene_pos - candidate.get_right_port_position()).manhattanLength() < _PORT_CLICK_THRESHOLD:
                    node = candidate
                    is_output = True
                    break
                if (mouse_scene_pos - candidate.get_left_port_position()).manhattanLength() < _PORT_CLICK_THRESHOLD:
                    node = candidate
                    is_output = False
                    break
                break  # node body, not near a port

        if node is None:
            if self.info_bar:
                self.info_bar.show_message("State transition creation cancelled")
            self.exit_transition_creation_mode()
            return

        if self.waiting_for_source:
            if not is_output:
                if self.info_bar:
                    self.info_bar.show_message("Start from the outgoing port (right) of the source state")
                self.exit_transition_creation_mode()
                return
            self.source_node = node
            self.waiting_for_source = False
            self.waiting_for_target = True
            self._create_temp_connection(node.get_right_port_position(),
                                         self.mapToScene(event.position().toPoint()))
        elif self.waiting_for_target:
            if is_output:
                if self.info_bar:
                    self.info_bar.show_message("End on the incoming port (left) of the target state")
                self.exit_transition_creation_mode()
                return
            target_node = node
            source_node = self.source_node
            self.exit_transition_creation_mode()
            self.state_transition_created.emit(source_node, target_node)  # RG058: model written by MainWindow

    def enter_transition_creation_mode(self):
        """Enter state-transition creation mode (Project > Relations > Transitions > New)."""
        self.transition_creation_mode = True
        self.waiting_for_source = True
        self.waiting_for_target = False
        self.source_node = None
        self._clear_temp_connection()
        self.setCursor(Qt.CrossCursor)

    def exit_transition_creation_mode(self):
        """Exit state-transition creation mode and clean up."""
        self.transition_creation_mode = False
        self.waiting_for_source = False
        self.waiting_for_target = False
        self.source_node = None
        self._clear_temp_connection()
        self.setCursor(Qt.ArrowCursor)

    def _create_temp_connection(self, start_pos: QPointF, end_pos: QPointF):
        self._clear_temp_connection()
        path = QPainterPath()
        path.moveTo(start_pos)
        path.lineTo(end_pos)
        pen = QPen(QColor(_TEMP_CONNECTION_COLOR), 2, Qt.DashLine)
        pen.setDashPattern(Connection.DASH_PATTERN)
        self.temp_connection = self.scene.addPath(path, pen)
        self.temp_connection.setZValue(100)

    def _update_temp_connection(self, end_pos: QPointF):
        if self.temp_connection and self.source_node:
            path = QPainterPath()
            path.moveTo(self.source_node.get_right_port_position())
            path.lineTo(end_pos)
            self.temp_connection.setPath(path)

    def _clear_temp_connection(self):
        if self.temp_connection:
            self.scene.removeItem(self.temp_connection)
            self.temp_connection = None

    # ------------------------------------------------------------------
    # Filters (FN029/FN039, RG048/RG075/RG077)
    # ------------------------------------------------------------------

    def _item_in_filter(self, item) -> bool:
        """True when the item passes the active filters (RG064 intersection)."""
        if not self.narrative_map:
            return True
        if self.journey_filter_active:  # FN029/RG048/RG075
            active = self.narrative_map.get_active_journey()
            journey_id = active.id if active else None
            if isinstance(item, Connection):
                if item.get_relation_id() not in JourneyFilterService.visible_state_transition_ids(
                        self.narrative_map, journey_id):
                    return False
            elif isinstance(item, StateNode):
                if item.entity.id not in JourneyFilterService.visible_relationship_state_ids(
                        self.narrative_map, journey_id):
                    return False
        if self.agent_filter_agent_id is not None:  # FN039/RG077 (dual: StateAgent here)
            agent_id = self.agent_filter_agent_id
            if isinstance(item, Connection):
                if item.get_relation_id() not in AgentFilterService.visible_state_transition_ids(
                        self.narrative_map, agent_id):
                    return False
            elif isinstance(item, StateNode):
                if item.entity.id not in AgentFilterService.visible_relationship_state_ids(
                        self.narrative_map, agent_id):
                    return False
        return True

    def apply_filters(self) -> None:
        """Recompute enabled state and opacity of every item (dimmed +
        disabled outside the filters; purely visual, RG047)."""
        for item in self.scene.items():
            if isinstance(item, (Connection, StateNode)):
                in_filter = self._item_in_filter(item)
                item.setEnabled(in_filter)
                self._apply_item_opacity(item)

    def _apply_item_opacity(self, item) -> None:
        if item.parentItem() is not None:
            return
        any_filter = self.journey_filter_active or self.agent_filter_agent_id is not None
        dimmed = any_filter and not self._item_in_filter(item)
        item.setOpacity(JourneyFilterService.filter_opacity() if dimmed else 1.0)

    def set_journey_filter_active(self, active: bool) -> None:
        self.journey_filter_active = active
        self.apply_filters()

    def set_agent_filter(self, agent_id) -> None:
        """RG077 (dual): in this view the agent filter acts on the states the
        agent participates in (StateAgent)."""
        self.agent_filter_agent_id = agent_id
        self.apply_filters()

    # ------------------------------------------------------------------
    # Scene population (state cards, state transitions, anchor badges)
    # ------------------------------------------------------------------

    def create_state_node(self, state: Relationship_state, layout, select: bool = True,
                          skip_overlap_check: bool = False):
        """Create a StateNode from the business state and its layout (RG050:
        position adjusted to avoid overlap unless loading saved positions)."""
        node = StateNode(state, layout)
        if not skip_overlap_check:
            existing_rects = [
                (item.pos().x(), item.pos().y(), item.rect().width(), item.rect().height())
                for item in self.scene.items() if isinstance(item, StateNode)
            ]
            layout.x, layout.y = LayoutService.find_non_overlapping_position(
                layout.x, layout.y, layout.width, layout.height, existing_rects)
        self.add_item_at(layout.x, layout.y, node)
        self._state_nodes[state.id] = node
        node.register_position_observer(lambda n=node: self._on_node_moved(n))
        if select:
            self._select_item_only(node)
        self.refresh_anchor_badge(node)
        self.apply_filters()
        return node

    def refresh_anchor_badge(self, node: StateNode) -> None:
        """Refresh the anchor badge of a state node from the model (the badge
        shows the anchor block's label)."""
        if not self.narrative_map:
            return
        anchor = next((b for b in self.narrative_map.block
                       if b.id == node.entity.anchor_block_id), None)
        node.refresh_anchor_badge(anchor.lb if anchor else "")

    def refresh_all_anchor_badges(self) -> None:
        for item in self.scene.items():
            if isinstance(item, StateNode):
                self.refresh_anchor_badge(item)

    def create_state_connection(self, source_node: StateNode, target_node: StateNode,
                                transition: State_transition, select: bool = False):
        """Create a Connection visual item for a State_transition entity."""
        connection_layout = LayoutService.create_connection_layout(
            source_node.entity.id, target_node.entity.id, relation_id=transition.id)
        connection = Connection(connection_layout, source_node, target_node, transition)
        self.scene.addItem(connection)
        self._connections[transition.id] = connection
        connection.update_path()
        if select:
            self._select_item_only(connection)
        self.apply_filters()
        return connection

    def find_state_node(self, state_id: int):
        """Find the StateNode of a relationship state id."""
        node = self._state_nodes.get(state_id)
        if node is not None:
            return node
        for item in self.scene.items():
            if isinstance(item, StateNode) and item.entity.id == state_id:
                return item
        return None

    def focus_state(self, state_id: int):
        """Select the state card and scroll to it (cross-view highlight)."""
        node = self.find_state_node(state_id)
        if node is not None:
            self._select_item_only(node)
            self.ensure_visible(node.pos().x(), node.pos().y())

    def next_free_creation_position(self):
        """First free grid cell in the currently visible area (same rule as
        the "Journeys" view), with a scene-center fallback."""
        w = _get_config("node_default_width", 80.0)
        h = _get_config("node_default_height", 40.0)
        existing_rects = [
            (item.pos().x(), item.pos().y(), item.rect().width(), item.rect().height())
            for item in self.scene.items() if isinstance(item, StateNode)
        ]
        visible = self.mapToScene(self.viewport().rect()).boundingRect()
        left = LayoutService.snap_to_grid(visible.left())
        top = LayoutService.snap_to_grid(visible.top())
        x, y = LayoutService.find_first_free_cell(
            left, top, w, h, existing_rects,
            _GRID_MAJOR_SIZE, _GRID_MAJOR_SIZE,
            bounds=(visible.left(), visible.top(), visible.right(), visible.bottom()))
        fits_visible = (left <= x and x + w <= visible.right()
                        and top <= y and y + h <= visible.bottom())
        is_free = not any(
            LayoutService.rects_overlap(x, y, w, h, ex, ey, ew, eh)
            for ex, ey, ew, eh in existing_rects)
        if fits_visible and is_free:
            return x, y
        return LayoutService.snap_to_grid(2000.0), LayoutService.snap_to_grid(2000.0)

    def _on_node_moved(self, moved_node):
        """Re-route the connections not endpoint of the moved node and notify
        the MainWindow (a move marks the project modified)."""
        for item in self.scene.items():
            if not isinstance(item, Connection):
                continue
            if item.source_node is moved_node or item.target_node is moved_node:
                continue
            item.update_path()
        self.workspace_modified.emit()

    def _select_item_only(self, item):
        """Select only the given item, deselect the others (RG049)."""
        for existing_item in self.scene.items():
            if (existing_item is not item
                    and existing_item.flags() & QGraphicsItem.ItemIsSelectable
                    and existing_item.isEnabled()):
                existing_item.setSelected(False)
        if item.flags() & QGraphicsItem.ItemIsSelectable:
            item.setSelected(True)
        self.selection_changed.emit(item)

    def _clear_all_selections(self):
        for existing_item in self.scene.items():
            if existing_item.flags() & QGraphicsItem.ItemIsSelectable and existing_item.isEnabled():
                existing_item.setSelected(False)
        self.selection_changed.emit(None)

    def get_selected_item(self):
        """Return the single selected item (StateNode or Connection), or None."""
        selected = [i for i in self.scene.selectedItems()
                    if isinstance(i, (StateNode, Connection))]
        return selected[0] if selected else None

    def remove_connection(self, connection: Connection) -> bool:
        if connection is None:
            return False
        self._connections.pop(connection.get_relation_id(), None)
        self.scene.removeItem(connection)
        self.apply_filters()
        return True

    def remove_node(self, node: StateNode) -> bool:
        """Remove a state node and its attached state transitions from the scene."""
        if node is None:
            return False
        for connection in [item for item in self.scene.items()
                           if isinstance(item, Connection)
                           and (item.source_node is node or item.target_node is node)]:
            self._connections.pop(connection.get_relation_id(), None)
            self.scene.removeItem(connection)
        self._state_nodes.pop(node.entity.id, None)
        self.scene.removeItem(node)
        self.apply_filters()
        return True

    # ------------------------------------------------------------------
    # Visual layout persistence (RG060): state_nodes / state_transition_connections
    # ------------------------------------------------------------------

    def collect_workspace_layout(self) -> WorkspaceLayout:
        """Collect the current visual layout for persistence (RG060)."""
        layout = WorkspaceLayout(narrative_map_id=self.narrative_map.id)
        for item in self.scene.items():
            if isinstance(item, Connection):
                layout.add_state_connection(item.layout)
            elif isinstance(item, StateNode):
                layout.add_state_node(item.layout)
        layout.zoom_level = self.transform().m11()
        layout.scroll_x = float(self.horizontalScrollBar().value())
        layout.scroll_y = float(self.verticalScrollBar().value())
        return layout

    def populate_from_layout(self, workspace_layout: WorkspaceLayout, narrative_map) -> int:
        """Rebuild the visual state cards and state transitions from a saved layout."""
        node_count = 0
        for node_id in sorted(workspace_layout.state_nodes.keys()):
            node_layout = workspace_layout.state_nodes[node_id]
            entity = next((s for s in narrative_map.relationship_state if s.id == node_layout.node_id), None)
            if entity is None:
                logger.warning("Relationship state entity not found for node_id=%s", node_layout.node_id)
                continue
            self.create_state_node(entity, node_layout, select=False, skip_overlap_check=True)
            node_count += 1
        for relation_id in sorted(workspace_layout.state_transition_connections.keys()):
            conn_layout = workspace_layout.state_transition_connections[relation_id]
            source_node = self.find_state_node(conn_layout.source_node_id)
            target_node = self.find_state_node(conn_layout.target_node_id)
            transition = next((t for t in narrative_map.state_transition if t.id == conn_layout.relation_id), None)
            if not (source_node and target_node and transition):
                logger.warning("State transition %s: source/target/transition not found", relation_id)
                continue
            self.create_state_connection(source_node, target_node, transition)
        self._clear_all_selections()
        self.apply_filters()
        return node_count

    def populate_default(self, narrative_map) -> int:
        """Create the visual items with default positions (no saved layout):
        the states in a column from the left edge of the scene."""
        node_count = 0
        step_y = 120.0
        anchor_x = LayoutService.snap_to_grid(float(_GRID_MAJOR_SIZE))
        anchor_y = LayoutService.snap_to_grid(float(_GRID_MAJOR_SIZE))
        for index, state in enumerate(narrative_map.relationship_state):
            layout = LayoutService.create_node_layout(
                node_id=state.id, node_type=state.typ,
                x=anchor_x, y=anchor_y + index * step_y)
            self.create_state_node(state, layout, select=False, skip_overlap_check=True)
            node_count += 1
        for transition in narrative_map.state_transition:
            source_node = self.find_state_node(transition.from_state_id)
            target_node = self.find_state_node(transition.to_state_id)
            if source_node and target_node:
                self.create_state_connection(source_node, target_node, transition)
        self._clear_all_selections()
        self.apply_filters()
        return node_count

    # ------------------------------------------------------------------
    # Context menu (RG055): select the item under the cursor, then let the
    # MainWindow build the dynamically aligned menu
    # ------------------------------------------------------------------

    def _on_context_menu_requested(self, pos):
        scene_pos = self.mapToScene(self.viewport().mapFrom(self, pos))
        item = self.scene.itemAt(scene_pos, self.transform())
        if item is not None and not item.isEnabled():
            item = None  # outside the active filters: behaves as empty area
        if item is not None and not isinstance(item, (StateNode, Connection)):
            parent = item.parentItem()
            item = parent if isinstance(parent, StateNode) else None

        if isinstance(item, (StateNode, Connection)):
            self._select_item_only(item)
        else:
            self._clear_all_selections()

        self.context_menu_requested.emit(item, self.mapToGlobal(pos))
