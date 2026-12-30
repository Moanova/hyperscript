# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : main_window.py
# Version      : 1
# Date         : 2026-11-10
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""
Main window of Hyperscript.

Shell: menu bar built from docs/specification/05_menu-EN.yaml (non
implemented entries are stubbed via self.menu_actions[...] = ... addAction(...,
lambda: None) - keep the stubs when refactoring menus), welcome screen when no
project is open, bottom info bar, file actions (new/open/save/save as/close/
quit with save confirmation - FN002/FN005/FN006/FN008/FN009/FN010) and the
About dialogs (FN003/FN004).

The workspaces (views "Journeys"/"Agents"/"Relationships"/"Export") are
activated by the tab bar; "Journeys" (TSK11) and "Agents" (TSK19b) are
implemented: blocks/transitions graph with journey + agent filters
(FN029/FN039), agent cards on anchor dots, context menus dynamically
aligned with the application menu (RG055), layout persistence (RG060/RG067).
The other tabs show a placeholder page.
"""

import logging
import os

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QLabel, QDialog,
    QMessageBox, QFileDialog, QStackedWidget, QMenu
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QCloseEvent

from ui.widgets.info_bar import InfoBar
from ui.widgets.tab_bar import TabBar
from ui.widgets.filters_side_panel import FiltersSidePanel, SidePanelSplitter, PANEL_WIDTH_PX  # TSK33/TSK35
from ui.views import JourneysWorkspace, AgentsWorkspace, RelationshipsWorkspace, PreviewWorkspace
from ui.nodes.block_node import BlockNode
from ui.nodes.connection import Connection
from ui.nodes.agent_card import AgentCardItem
from ui.nodes.state_node import StateNode
from ui.utils import theme
from ui.dialogs.about_dialog import AboutDialog
from ui.dialogs.change_log_dialog import ChangeLogDialog
from ui.dialogs import (
    BlockDialog, TransitionDialog, JourneyDialog, JourneySelectionDialog,
    AgentDialog, AgentSelectionDialog, AgentAssociationDialog,
    StateDialog, StateSelectionDialog, StateTransitionDialog, StateTransitionSelectionDialog,
)
from core.services.journey_service import JourneyService
from core.services.journey_filter_service import JourneyFilterService
from core.services.participation_service import ParticipationService
from core.services.project_service import ProjectService
from core.services.about_service import AboutService
from core.services.change_log_service import ChangeLogService
from core.services.layout_service import LayoutService
from usecases.project_management import CreateProjectUseCase
from usecases.file_management import (
    LoadProjectUseCase, SaveProjectUseCase, QuitApplicationUseCase, ExportProjectUseCase
)
from usecases.view_management import (
    CreateBlockUseCase, UpdateBlockUseCase, DuplicateBlockUseCase, DeleteBlockUseCase,
    CreateTransitionUseCase, UpdateTransitionUseCase, DeleteTransitionUseCase
)
from usecases.journey_management import (
    CreateJourneyUseCase, UpdateJourneyUseCase, ActivateJourneyUseCase,
    SetDefaultJourneyUseCase, DeleteJourneyUseCase
)
from usecases.agent_management import (
    CreateAgentUseCase, UpdateAgentUseCase, DuplicateAgentUseCase, DeleteAgentUseCase,
)
from usecases.participation_management import (
    AssociateParticipationUseCase, DissociateParticipationUseCase,
)
from usecases.relationship_management import (
    CreateRelationshipStateUseCase, UpdateRelationshipStateUseCase, DeleteRelationshipStateUseCase,
    CreateStateTransitionUseCase, UpdateStateTransitionUseCase, DeleteStateTransitionUseCase,
)
from config.config_loader import get as _get_config
from config.user_state_loader import get as _get_user_state, set as _set_user_state

logger = logging.getLogger(__name__)


class MainWindow(QMainWindow):
    """Main application window."""

    # Emitted when the model is marked modified (hook on ProjectService);
    # used later to refresh views (e.g. the export preview) on modification
    map_modified = Signal()

    # ---------------------------------------------------------------------
    # Environment setup
    # ---------------------------------------------------------------------
    def __init__(self):
        super().__init__()

        # Whether a project is currently open
        self.project_opened = False

        # Dependencies initialization
        self.project_service = ProjectService()
        # Model modification hook (core stays Qt-free); re-emitted as a Qt signal
        self.project_service.on_modified = lambda: self.map_modified.emit()
        self.map_modified.connect(self._on_map_modified)  # TSK38: refresh the "Preview" view on model change when active
        self.create_project_usecase = CreateProjectUseCase(self.project_service)
        self.load_project_usecase = LoadProjectUseCase(self.project_service)
        self.save_project_usecase = SaveProjectUseCase(self.project_service)
        self.export_project_usecase = ExportProjectUseCase(self.project_service)  # TSK42
        self.quit_usecase = QuitApplicationUseCase(self.project_service)
        self.about_service = AboutService()
        self.change_log_service = ChangeLogService()
        # View/journey use cases (TSK08/TSK09)
        self.create_block_usecase = CreateBlockUseCase(self.project_service)
        self.update_block_usecase = UpdateBlockUseCase(self.project_service)
        self.duplicate_block_usecase = DuplicateBlockUseCase(self.project_service)
        self.delete_block_usecase = DeleteBlockUseCase(self.project_service)
        self.create_transition_usecase = CreateTransitionUseCase(self.project_service)
        self.update_transition_usecase = UpdateTransitionUseCase(self.project_service)
        self.delete_transition_usecase = DeleteTransitionUseCase(self.project_service)
        self.create_journey_usecase = CreateJourneyUseCase(self.project_service)
        self.update_journey_usecase = UpdateJourneyUseCase(self.project_service)
        self.activate_journey_usecase = ActivateJourneyUseCase(self.project_service)
        self.set_default_journey_usecase = SetDefaultJourneyUseCase(self.project_service)
        self.delete_journey_usecase = DeleteJourneyUseCase(self.project_service)
        # Agent / participation use cases (TSK17/TSK18)
        self.create_agent_usecase = CreateAgentUseCase(self.project_service)
        self.update_agent_usecase = UpdateAgentUseCase(self.project_service)
        self.duplicate_agent_usecase = DuplicateAgentUseCase(self.project_service)
        self.delete_agent_usecase = DeleteAgentUseCase(self.project_service)
        self.associate_participation_usecase = AssociateParticipationUseCase(self.project_service)
        self.dissociate_participation_usecase = DissociateParticipationUseCase(self.project_service)
        # Relationship state / state transition use cases (TSK56/TSK57)
        self.create_state_usecase = CreateRelationshipStateUseCase(self.project_service)
        self.update_state_usecase = UpdateRelationshipStateUseCase(self.project_service)
        self.delete_state_usecase = DeleteRelationshipStateUseCase(self.project_service)
        self.create_state_transition_usecase = CreateStateTransitionUseCase(self.project_service)
        self.update_state_transition_usecase = UpdateStateTransitionUseCase(self.project_service)
        self.delete_state_transition_usecase = DeleteStateTransitionUseCase(self.project_service)

        # Window dimensions (TSK34 retour 4, planoscript pattern): initial
        # geometry only, NO fixed minimum size - the effective minimum is
        # driven by the views' own minimum sizes (TSK30 3.3); FN028: fully
        # functional at 1280x720
        self.setWindowTitle(_get_config("app_window_title", "Hyperscript"))
        self.setGeometry(100, 100, int(_get_config("window_width", 1280)),
                         int(_get_config("window_height", 720)))

        # Central widget: menu bar on top, tab bar + stacked views in the
        # middle (welcome page / project views), info bar at the bottom
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self._create_menu_bar()

        # Tab bar, visible only when a project is open (04_interface section 3)
        self.tab_bar = TabBar(["Agents", "Journeys", "Relationships", "Preview"])  # TSK28: Agents first; TSK30: default active tab; TSK38: "Preview" renamed from "Export"
        self.tab_bar.hide()
        main_layout.addWidget(self.tab_bar)
        self.tab_bar.currentChanged.connect(self._on_tab_changed)

        self.pages = QStackedWidget()
        main_layout.addWidget(self.pages, 1)

        # Welcome page (no project opened)
        self.welcome_page = QWidget()
        self.pages.addWidget(self.welcome_page)

        # View pages (project open); "Journeys" (TSK11) and "Agents" (TSK19b)
        # get a workspace when a project is opened, the others a placeholder
        self.view_pages = {}
        self.journeys_page = QWidget()
        QVBoxLayout(self.journeys_page).setContentsMargins(0, 0, 0, 0)
        self.pages.addWidget(self.journeys_page)
        self.view_pages["Journeys"] = self.journeys_page
        self.agents_page = QWidget()
        QVBoxLayout(self.agents_page).setContentsMargins(0, 0, 0, 0)
        self.pages.addWidget(self.agents_page)
        self.view_pages["Agents"] = self.agents_page
        self.relationships_page = QWidget()  # TSK57: the "Relationships" workspace is added in _init_workspace
        QVBoxLayout(self.relationships_page).setContentsMargins(0, 0, 0, 0)
        self.pages.addWidget(self.relationships_page)
        self.view_pages["Relationships"] = self.relationships_page
        self.preview_page = QWidget()  # TSK38: "Preview" (ex-"Export") page; workspace added in _init_workspace
        QVBoxLayout(self.preview_page).setContentsMargins(0, 0, 0, 0)
        self.pages.addWidget(self.preview_page)
        self.view_pages["Preview"] = self.preview_page

        self.info_bar = InfoBar()
        main_layout.addWidget(self.info_bar)

        # Workspace state (created when a project is opened)
        self.journeys_workspace = None
        self.journeys_splitter = None  # TSK33: page-level splitter hosting the filters side panel
        self.journeys_panel = None     # TSK33: FiltersSidePanel of the "Journeys" view (no block list)
        self._syncing_panel_width = False  # TSK35: recursion guard for the panel width sync
        self.agents_workspace = None
        self.preview_workspace = None   # TSK38: "Preview" view (reading preview)
        self.preview_splitter = None    # TSK38: page-level splitter hosting the preview + filters side panel
        self.preview_panel = None       # TSK38: FiltersSidePanel of the "Preview" view (no block list)
        self.relationships_workspace = None  # TSK57
        self.relationships_splitter = None  # TSK57: page-level splitter hosting the filters side panel
        self.relationships_panel = None     # TSK57: FiltersSidePanel of the "Relationships" view
        self._last_journeys_block_id = None  # FN032: block selected in "Journeys"
        self.journey_filter_active = False  # RG047/RG048: off by default, not persisted
        self.agent_filter_agent_id = None  # RG047/RG063: agent filter off by default, not persisted

        self._show_welcome_message()
        self._update_menu_state()

    # ---------------------------------------------------------------------
    # Menu bar (05_menu-EN.yaml); MVP-greyed entries stay disabled (RG007)
    # ---------------------------------------------------------------------
    def _create_menu_bar(self):
        self.menu_actions = {}
        self.menu_bar = self.menuBar()
        self.menu_bar.setStyleSheet(theme.MENU_BAR_STYLESHEET)

        # Files
        file_menu = self.menu_bar.addMenu("Files")
        self.menu_actions['new'] = file_menu.addAction("New Project...", self._create_project, "Ctrl+N")
        self.menu_actions['open'] = file_menu.addAction("Open...", self._open_project, "Ctrl+O")
        self.menu_actions['close'] = file_menu.addAction("Close", self._close_project, "Ctrl+W")
        self.menu_actions['save'] = file_menu.addAction("Save", self._save_project, "Ctrl+S")  # RG006
        self.menu_actions['save_as'] = file_menu.addAction("Save as...", self._save_project_as, "Ctrl+Shift+S")
        file_menu.addSeparator()
        self.menu_actions['export_project'] = file_menu.addAction("Export Project...", self._export_project)  # TSK42
        self.menu_actions['export_map'] = file_menu.addAction("Export Map...", lambda: None)  # stays greyed (MVP_GREYED, TSK42)
        self.menu_actions['import_map'] = file_menu.addAction("Import Map...", lambda: None)  # stays greyed (MVP_GREYED, TSK42)
        file_menu.addSeparator()
        self.menu_actions['recent_projects'] = file_menu.addAction("Recent Projects", lambda: None)  # greyed out in the MVP
        file_menu.addSeparator()
        self.menu_actions['quit'] = file_menu.addAction("Quit", self._on_quit, "Ctrl+Q")

        # Edit (all entries greyed out in the MVP)
        edit_menu = self.menu_bar.addMenu("Edit")
        self.menu_actions['undo'] = edit_menu.addAction("Undo", lambda: None, "Ctrl+Z")
        self.menu_actions['redo'] = edit_menu.addAction("Redo", lambda: None, "Ctrl+Y")
        edit_menu.addSeparator()
        self.menu_actions['cut'] = edit_menu.addAction("Cut", lambda: None, "Ctrl+X")
        self.menu_actions['copy'] = edit_menu.addAction("Copy", lambda: None, "Ctrl+C")
        self.menu_actions['paste'] = edit_menu.addAction("Paste", lambda: None, "Ctrl+V")

        # Display
        display_menu = self.menu_bar.addMenu("Display")
        self.journey_menu = display_menu.addMenu("Journey")  # dynamic checkable list, built with the journeys (FN026/FN029)
        self.menu_actions['journey'] = self.journey_menu
        self.agent_menu = display_menu.addMenu("Agent")  # dynamic checkable list, built with the agents (FN039/RG063)
        self.menu_actions['agent_filter'] = self.agent_menu
        zoom_menu = display_menu.addMenu("Zoom")
        self.menu_actions['zoom_in'] = zoom_menu.addAction("In", lambda: None, "Ctrl+=")
        self.menu_actions['zoom_out'] = zoom_menu.addAction("Out", lambda: None, "Ctrl+-")
        self.menu_actions['zoom_reset'] = zoom_menu.addAction("Reset", lambda: None, "Ctrl+0")

        # Project
        project_menu = self.menu_bar.addMenu("Project")
        view_menu = project_menu.addMenu("View")
        # TSK39 (1.1): the View entries activate the target view (tab bar + page)
        self.menu_actions['view_journeys'] = view_menu.addAction("Journeys", lambda: self._switch_view("Journeys"))
        self.menu_actions['view_agents'] = view_menu.addAction("Agents", lambda: self._switch_view("Agents"))
        self.menu_actions['view_relationships'] = view_menu.addAction("Relationships", lambda: self._switch_view("Relationships"))
        self.menu_actions['view_preview'] = view_menu.addAction("Preview", lambda: self._switch_view("Preview"))  # TSK38: renamed from "Export"
        agents_menu = project_menu.addMenu("Agents")
        self.menu_actions['agents_new'] = agents_menu.addAction("New...", lambda: self._new_agent())
        self.menu_actions['agents_edit'] = agents_menu.addAction("Edit...", lambda: self._edit_agent())
        self.menu_actions['agents_copy'] = agents_menu.addAction("Copy", lambda: self._copy_agent())
        self.menu_actions['agents_delete'] = agents_menu.addAction("Delete...", lambda: self._delete_agent())
        # TSK39 (1.3): normalized label "Add Participation" (same label in the block context menu)
        self.menu_actions['agents_associate'] = agents_menu.addAction("Add Participation", lambda: self._associate_agent_with_block())
        blocks_menu = project_menu.addMenu("Blocks")
        new_block_menu = blocks_menu.addMenu("New")
        self.menu_actions['blocks_new_scene'] = new_block_menu.addAction("Scene", lambda: self._create_new_block("Scene"))
        self.menu_actions['blocks_new_pivot'] = new_block_menu.addAction("Pivot", lambda: self._create_new_block("Pivot"))
        self.menu_actions['blocks_new_condition'] = new_block_menu.addAction("Condition", lambda: self._create_new_block("Condition"))
        self.menu_actions['blocks_new_ending'] = new_block_menu.addAction("Ending", lambda: self._create_new_block("End"))
        self.menu_actions['blocks_new'] = new_block_menu
        self.menu_actions['blocks_edit'] = blocks_menu.addAction("Edit...", self._edit_selected_block)
        self.menu_actions['blocks_copy'] = blocks_menu.addAction("Copy", self._duplicate_selected_block)
        self.menu_actions['blocks_delete'] = blocks_menu.addAction("Delete...", self._delete_selected_block)
        transitions_menu = project_menu.addMenu("Transitions")
        self.menu_actions['transitions_new'] = transitions_menu.addAction("New", self._start_transition_creation)
        self.menu_actions['transitions_edit'] = transitions_menu.addAction("Edit...", self._edit_selected_transition)
        self.menu_actions['transitions_delete'] = transitions_menu.addAction("Delete...", self._delete_selected_transition)
        journeys_menu = project_menu.addMenu("Journeys")
        self.menu_actions['journeys_new'] = journeys_menu.addAction("New", self._new_journey)
        self.menu_actions['journeys_edit'] = journeys_menu.addAction("Edit...", self._edit_journey)
        # TSK39 (1.9): "Copy" removed from the Journeys submenu (duplicate journey deleted)
        self.menu_actions['journeys_set_default'] = journeys_menu.addAction("Set as Default...", self._set_default_journey)
        self.menu_actions['journeys_delete'] = journeys_menu.addAction("Delete...", self._delete_journey)
        relationships_menu = project_menu.addMenu("Relationships")
        self.menu_actions['relationships_new'] = relationships_menu.addAction("New...", lambda: self._new_state())
        self.menu_actions['relationships_edit'] = relationships_menu.addAction("Edit...", lambda: self._edit_state())
        self.menu_actions['relationships_delete'] = relationships_menu.addAction("Delete...", lambda: self._delete_state())
        state_transitions_menu = relationships_menu.addMenu("Transitions")
        self.menu_actions['state_transitions_new'] = state_transitions_menu.addAction("New", self._start_state_transition_creation)
        self.menu_actions['state_transitions_edit'] = state_transitions_menu.addAction("Edit...", lambda: self._edit_state_transition())
        self.menu_actions['state_transitions_delete'] = state_transitions_menu.addAction("Delete...", lambda: self._delete_state_transition())

        # About (always enabled)
        about_menu = self.menu_bar.addMenu("About")
        self.menu_actions['change_log'] = about_menu.addAction("Change Log", self._show_changelog)
        self.menu_actions['about'] = about_menu.addAction("About Hyperscript", self._show_about)

    # Entries greyed out in the MVP, even with a project open (RG007)
    MVP_GREYED = {
        'export_map', 'import_map', 'recent_projects',
        'undo', 'redo', 'cut', 'copy', 'paste',
        'zoom_in', 'zoom_out', 'zoom_reset',
    }

    # Entries enabled only when a project is open (RG007/RG008)
    PROJECT_DEPENDENT = {
        'close', 'save', 'save_as', 'export_project',  # TSK42
        'journey', 'agent_filter',
        'view_journeys', 'view_agents', 'view_relationships', 'view_preview',  # TSK38: view_export renamed view_preview
        'agents_new',
        'blocks_new', 'blocks_edit', 'blocks_copy', 'blocks_delete',
        'transitions_new', 'transitions_edit', 'transitions_delete',
        'journeys_new', 'journeys_edit', 'journeys_set_default', 'journeys_delete',
        'relationships_new',
    }

    # Entries that additionally require at least one relationship state (TSK57)
    STATE_DEPENDENT = {
        'relationships_edit', 'relationships_delete',
    }

    # Entries that additionally require at least two states (a source and a
    # distinct target) for creating a state transition (TSK57, RG073)
    TWO_STATES_DEPENDENT = {
        'state_transitions_new',
    }

    # Entries that additionally require at least one state transition (TSK57)
    STATE_TRANSITION_DEPENDENT = {
        'state_transitions_edit', 'state_transitions_delete',
    }

    # Entries that additionally require at least one agent in the project (TSK18)
    AGENT_DEPENDENT = {
        'agents_edit', 'agents_copy', 'agents_delete', 'agents_associate',
    }

    def _update_menu_state(self):
        """Enable or disable menu entries based on the project state (RG006/RG007/RG008)."""
        has_project = self.project_opened
        for key, action in self.menu_actions.items():
            if key in self.MVP_GREYED:
                action.setEnabled(False)
            elif key in self.AGENT_DEPENDENT:
                has_agents = has_project and bool(self.project_service.current_project.agent)
                action.setEnabled(has_agents)
            elif key in self.STATE_DEPENDENT:
                nm = self._current_narrative_map() if has_project else None
                action.setEnabled(has_project and nm is not None and bool(nm.relationship_state))
            elif key in self.TWO_STATES_DEPENDENT:
                nm = self._current_narrative_map() if has_project else None
                action.setEnabled(has_project and nm is not None and len(nm.relationship_state) >= 2)
            elif key in self.STATE_TRANSITION_DEPENDENT:
                nm = self._current_narrative_map() if has_project else None
                action.setEnabled(has_project and nm is not None and bool(nm.state_transition))
            elif key in self.PROJECT_DEPENDENT:
                action.setEnabled(has_project)
            else:
                action.setEnabled(True)
        # TSK39 (1.3/1.5/1.6/1.7): entries bound to the "Journeys" view and its
        # current selection - the whole "Transitions" menu and Blocks
        # Edit/Delete require the "Journeys" view active; Edit/Delete (and
        # "Add Participation") additionally require an active block/transition
        journeys_active = has_project and self.tab_bar.currentTab() == "Journeys"
        selected = self._get_selected_item() if journeys_active else None
        has_block = isinstance(selected, BlockNode)
        has_transition = isinstance(selected, Connection)
        self.menu_actions['transitions_new'].setEnabled(journeys_active)
        self.menu_actions['transitions_edit'].setEnabled(journeys_active and has_transition)
        self.menu_actions['transitions_delete'].setEnabled(journeys_active and has_transition)
        self.menu_actions['blocks_edit'].setEnabled(journeys_active and has_block)
        self.menu_actions['blocks_delete'].setEnabled(journeys_active and has_block)
        has_agents = has_project and bool(self.project_service.current_project.agent)
        self.menu_actions['agents_associate'].setEnabled(journeys_active and has_block and has_agents)
        # "Save" is enabled only when the open project is modified (RG006)
        self.menu_actions['save'].setEnabled(has_project and self.project_service.is_modified)

    # ---------------------------------------------------------------------
    # Welcome screen (no project open)
    # ---------------------------------------------------------------------
    def _show_welcome_message(self):
        """Display the welcome screen with a clickable 'create a new project' link (04_interface)."""
        while self.welcome_page.layout() is None or self.welcome_page.layout().count():
            item = self.welcome_page.layout().takeAt(0) if self.welcome_page.layout() else None
            if item is None:
                break
            if item.widget():
                item.widget().deleteLater()

        welcome_widget = QWidget()
        welcome_layout = QVBoxLayout(welcome_widget)
        welcome_label = QLabel(f"""
            <h2 style="color: {theme.TEXT_PRIMARY};">Build the plan of your new script.</h2>
            <p style="color: {theme.TEXT_SECONDARY};">Start by <a href="new" style="color: {theme.BLOCK_SCENE_COLOR}; text-decoration: underline;">creating a new project</a> or open an existing project.</p>
        """)
        welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_label.setOpenExternalLinks(False)
        welcome_label.setTextFormat(Qt.TextFormat.RichText)
        welcome_label.setWordWrap(True)
        welcome_label.linkActivated.connect(lambda link: self._create_project())
        welcome_label.setStyleSheet(f"QLabel {{ padding: 40px; background-color: {theme.BG_PRIMARY}; }}")
        self.welcome_page.setStyleSheet(f"background-color: {theme.BG_PRIMARY};")
        welcome_layout.addWidget(welcome_label)
        if self.welcome_page.layout() is None:
            QVBoxLayout(self.welcome_page)
        self.welcome_page.layout().addWidget(welcome_widget)
        self.pages.setCurrentWidget(self.welcome_page)

    # ---------------------------------------------------------------------
    # Project and application state management
    # ---------------------------------------------------------------------
    def _create_project(self):
        """Create a new project (FN005)."""
        if self.project_service.is_modified:
            reply = QMessageBox.question(
                self,
                "Confirmation",
                "The current project has been modified. Do you want to save it before creating a new one?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No | QMessageBox.StandardButton.Cancel
            )
            if reply == QMessageBox.StandardButton.Cancel:
                return
            if reply == QMessageBox.StandardButton.Yes and not self._save_project():
                return

        project = self.create_project_usecase.execute()
        self.project_opened = True
        self._init_workspace()
        self.pages.setCurrentWidget(self.view_pages["Agents"])  # TSK30 (1.1): default view is "Agents"
        self.setWindowTitle(f"{_get_config('app_window_title', 'Hyperscript')} : {project.lb}")
        self._update_menu_state()
        logger.debug("Project created: %s", project)

    def _open_project(self):
        """Open a project from the file system (FN006)."""
        if self.project_service.is_modified:
            reply = QMessageBox.question(
                self,
                "Confirmation",
                "The current project has been modified. Do you want to save it before opening a new one?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No | QMessageBox.StandardButton.Cancel
            )
            if reply == QMessageBox.StandardButton.Cancel:
                return
            if reply == QMessageBox.StandardButton.Yes and not self._save_project():
                return

        default_dir = self._get_default_project_dir()
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open a Project",
            default_dir,
            "Hyperscript Project Files (*.json);;All Files (*)"
        )
        if not file_path:
            return  # cancelled by the user

        # Remember the chosen directory for next time
        _set_user_state("last_project_dir", os.path.dirname(file_path))

        if self.load_project_usecase.execute(file_path):
            self.project_opened = True
            self._init_workspace()
            self.pages.setCurrentWidget(self.view_pages["Agents"])  # TSK30 (1.1): default view is "Agents"
            project = self.project_service.current_project
            self.setWindowTitle(f"{_get_config('app_window_title', 'Hyperscript')} : {project.lb} ({file_path})")
            self._update_menu_state()
        else:
            QMessageBox.critical(
                self,
                "Error opening the file",
                f"The file cannot be opened: {file_path}"
            )
        logger.debug("Project loaded: %s", self.project_service.current_project)

    def _get_default_export_dir(self) -> str:
        """Default directory for the export dialog: last used export dir
        (user state), else the default project dir."""
        last_dir = _get_user_state("last_export_dir")
        if last_dir and os.path.isdir(last_dir):
            return last_dir
        return self._get_default_project_dir()

    def _export_project(self):
        """TSK42 (SU007/FN013): export the project as a standalone HTML reading
        document (index.html + one page per journey + agents.html + style.css)
        written directly in the folder chosen by the user (TSK39 5.3, session
        14: no more sub-folder named after the project). Read-only: nothing is
        marked modified (RG058)."""
        if not self.project_opened:
            return
        parent_dir = QFileDialog.getExistingDirectory(
            self, "Export Project...", self._get_default_export_dir())
        if not parent_dir:
            return  # cancelled by the user
        _set_user_state("last_export_dir", parent_dir)
        target = self.export_project_usecase.target_folder(parent_dir)
        # TSK39 5.3 (session 14): the chosen folder is the export target itself;
        # ask before overwriting only if it already contains a previous export
        if target and os.path.isfile(os.path.join(target, "index.html")):
            reply = QMessageBox.question(
                self,
                "Confirmation",
                f"'{target}' already contains an export. Overwrite its files?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply != QMessageBox.StandardButton.Yes:
                return
        result = self.export_project_usecase.execute(parent_dir)
        if result:
            self.info_bar.show_message(f"Project exported to {result}")
        else:
            QMessageBox.critical(
                self,
                "Error exporting the project",
                "The project could not be exported to the chosen folder."
            )

    def _get_default_project_dir(self) -> str:
        """
        Resolve the default directory for the file dialogs.

        Priority: last used directory (user state) > configured default
        (config.json) > user home. The resolved directory is created if it
        does not exist. A leading ``~/`` in the configured path is resolved
        against the user home.
        """
        last_dir = _get_user_state("last_project_dir")
        if last_dir and os.path.isdir(last_dir):
            return last_dir

        home = os.path.expanduser("~")
        configured = os.path.expanduser(_get_config("projects_default_dir", "~/HyperscriptProjects"))

        parent = os.path.dirname(configured)
        if os.path.normcase(parent) == os.path.normcase(home):
            documents_dir = os.path.join(home, "Documents")
            if os.path.isdir(documents_dir):
                configured = os.path.join(documents_dir, os.path.basename(configured))

        try:
            os.makedirs(configured, exist_ok=True)
        except OSError:
            pass
        return configured

    def _save_project(self):
        """Save the project to its associated file, or ask for a location if it has none (FN008)."""
        file_path = self.project_service.file_path
        if file_path and os.path.isdir(os.path.dirname(file_path)):
            return self._do_save(file_path)
        return self._save_project_as()

    def _save_project_as(self) -> bool:
        """Save the project under a chosen name/location (FN009/RG012)."""
        default_dir = self._get_default_project_dir()
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save as...",
            default_dir,
            "Hyperscript Project Files (*.json);;All Files (*)"
        )
        if not file_path:
            return False
        if not file_path.lower().endswith('.json'):
            file_path += '.json'

        _set_user_state("last_project_dir", os.path.dirname(file_path))
        return self._do_save(file_path)

    def _do_save(self, file_path: str) -> bool:
        """Execute the save and handle the result (FN008/FN009)."""
        try:
            success = self.save_project_usecase.execute(file_path)
            if success:
                # Layout persistence (RG060): the visual layout is stored in a
                # dedicated file next to the project file
                if self.journeys_workspace is not None:
                    nm = self.project_service.current_project.narrative_maps[0]
                    layout = self.journeys_workspace.collect_workspace_layout()
                    if self.relationships_workspace is not None:  # TSK57: same file, state_nodes keys
                        rel_layout = self.relationships_workspace.collect_workspace_layout()
                        layout.state_nodes = rel_layout.state_nodes
                        layout.state_transition_connections = rel_layout.state_transition_connections
                    LayoutService.save_workspace_layout(file_path, nm.id, layout)
                # RG067: agent card positions are persisted at project level
                if self.agents_workspace is not None:
                    LayoutService.save_project_layout(
                        file_path, self.agents_workspace.collect_project_layout())
                project = self.project_service.current_project
                self.setWindowTitle(f"{_get_config('app_window_title', 'Hyperscript')} : {project.lb} ({file_path})")
                self._update_menu_state()  # is_modified is now False: Save is disabled (RG006)
            return success
        except Exception as e:
            QMessageBox.critical(self, "Error saving the project", str(e))
            return False

    def _close_project(self) -> bool:
        """Close the current project, with save confirmation if modified (FN010)."""
        if not self.project_opened:
            return True
        if self.project_service.is_modified:
            reply = QMessageBox.question(
                self,
                "Confirmation",
                "The project has been modified. Do you want to save it before closing?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No | QMessageBox.StandardButton.Cancel
            )
            if reply == QMessageBox.StandardButton.Cancel:
                return False
            if reply == QMessageBox.StandardButton.Yes and not self._save_project():
                return False

        self._teardown_workspace()
        self.project_service.close_project()
        self._show_welcome_message()
        self.info_bar.clear()
        self.project_opened = False
        self.setWindowTitle(_get_config("app_window_title", "Hyperscript"))
        self._update_menu_state()
        return True

    def closeEvent(self, event: QCloseEvent):
        """Confirm before quitting when the project is modified (FN002)."""
        if self._handle_quit():
            event.accept()
        else:
            event.ignore()

    def _handle_quit(self) -> bool:
        if not self.quit_usecase.should_ask_confirmation():
            return True
        reply = QMessageBox.question(
            self,
            "Confirmation",
            "The project has been modified. Do you want to save it before quitting?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No | QMessageBox.StandardButton.Cancel
        )
        if reply == QMessageBox.StandardButton.Yes:
            return self._save_project()
        return reply == QMessageBox.StandardButton.No

    def _on_quit(self):
        self.close()  # triggers closeEvent

    # ---------------------------------------------------------------------
    # Workspaces (views) — "Journeys" implemented in the MVP (TSK11)
    # ---------------------------------------------------------------------
    def _current_narrative_map(self):
        project = self.project_service.current_project
        return project.narrative_maps[0] if project else None  # MVP: single map

    def _init_workspace(self):
        """Create the Journeys and Agents workspaces and populate them from
        the saved layouts (RG060/RG067) or with default positions (FN028)."""
        nm = self._current_narrative_map()
        if nm is None:
            return
        self._teardown_workspace()
        project = self.project_service.current_project
        workspace = JourneysWorkspace(narrative_map=nm, info_bar=self.info_bar, main_window=self)
        workspace.transition_created.connect(self._on_transition_created)
        workspace.workspace_modified.connect(self._on_workspace_modified)
        workspace.context_menu_requested.connect(self._show_workspace_context_menu)
        # TSK33: the "Journeys" page gets the filters side panel; the splitter
        # lives at page level, the workspace itself is unchanged
        journeys_panel = FiltersSidePanel(project=project, narrative_map=nm)
        journeys_panel.journey_filter_requested.connect(self._on_journey_filter_requested)  # TSK30 (4.1), shared with the other panels
        journeys_panel.agent_filter_requested.connect(self._set_agent_filter)
        journeys_splitter = SidePanelSplitter(workspace, journeys_panel, parent=self.journeys_page)
        self.journeys_page.layout().addWidget(journeys_splitter)
        self.journeys_workspace = workspace
        self.journeys_splitter = journeys_splitter
        self.journeys_panel = journeys_panel

        saved = None
        if self.project_service.file_path:
            saved = LayoutService.load_workspace_layout(self.project_service.file_path, nm.id)
        if saved is not None:
            workspace.populate_from_layout(saved, nm)
        else:
            workspace.populate_default(nm)

        # Agents view (TSK19b): one card per project agent, positions from
        # the project-level layout (RG067) or free anchor-dot positions
        agents_workspace = AgentsWorkspace(project=project, info_bar=self.info_bar, main_window=self)
        agents_workspace.workspace_modified.connect(self._on_workspace_modified)
        agents_workspace.context_menu_requested.connect(self._show_agents_context_menu)
        self.agents_page.layout().addWidget(agents_workspace)
        self.agents_workspace = agents_workspace
        saved_project_layout = None
        if self.project_service.file_path:
            saved_project_layout = LayoutService.load_project_layout(self.project_service.file_path)
        agents_workspace.populate_agents(project, saved_project_layout)

        workspace.selection_changed.connect(self._on_journeys_selection_changed)

        # Relationships view (TSK57): graph of state cards + state transitions,
        # with the same filters side panel as "Journeys"; state layouts are read
        # from the same per-map layout file (state_nodes keys, RG060)
        rel_workspace = RelationshipsWorkspace(narrative_map=nm, info_bar=self.info_bar, main_window=self)
        rel_workspace.state_transition_created.connect(self._on_state_transition_created)
        rel_workspace.workspace_modified.connect(self._on_workspace_modified)
        rel_workspace.context_menu_requested.connect(self._show_relationships_context_menu)
        relationships_panel = FiltersSidePanel(project=project, narrative_map=nm)
        relationships_panel.journey_filter_requested.connect(self._on_journey_filter_requested)
        relationships_panel.agent_filter_requested.connect(self._set_agent_filter)
        relationships_splitter = SidePanelSplitter(rel_workspace, relationships_panel, parent=self.relationships_page)
        self.relationships_page.layout().addWidget(relationships_splitter)
        self.relationships_workspace = rel_workspace
        self.relationships_splitter = relationships_splitter
        self.relationships_panel = relationships_panel
        if saved is not None:
            rel_workspace.populate_from_layout(saved, nm)
        else:
            rel_workspace.populate_default(nm)

        # TSK38: the "Preview" page - reading preview (PreviewWorkspace) + the
        # same filters side panel as "Journeys" (show_block_list=False); the
        # splitter lives at page level
        preview_panel = FiltersSidePanel(project=project, narrative_map=nm)
        preview_panel.journey_filter_requested.connect(self._on_journey_filter_requested)  # shared with the other panels
        preview_panel.agent_filter_requested.connect(self._set_agent_filter)
        preview_workspace = PreviewWorkspace()
        preview_splitter = SidePanelSplitter(preview_workspace, preview_panel, parent=self.preview_page)
        self.preview_page.layout().addWidget(preview_splitter)
        self.preview_workspace = preview_workspace
        self.preview_splitter = preview_splitter
        self.preview_panel = preview_panel

        # TSK35: side panel width - resizable/collapsible handle; the width is
        # shared by the map views during the session but NOT persisted
        # (decision session 11): every project creation/open starts at the
        # standard width (PANEL_WIDTH_PX), whatever user_state.json holds
        for sp in (self.journeys_splitter, self.relationships_splitter, self.preview_splitter):
            sp.panel_width_changed.connect(lambda w, src=sp: self._on_side_panel_width_changed(w, src))
            sp.set_panel_width(PANEL_WIDTH_PX)

        # RG047/RG048/RG063: the filters are disabled by default, not persisted
        # (map views only — never applied to the "Agents" view)
        self.journey_filter_active = False
        workspace.set_journey_filter_active(False)
        rel_workspace.set_journey_filter_active(False)
        self.agent_filter_agent_id = None
        workspace.set_agent_filter(None)
        rel_workspace.set_agent_filter(None)
        if self.journeys_panel is not None:  # TSK33: build the "Journeys" panel combos (filters off, RG047)
            self.journeys_panel.refresh()
        if self.relationships_panel is not None:  # TSK57: "Relationships" panel combos
            self.relationships_panel.refresh()
        if self.preview_panel is not None:  # TSK38: build the "Preview" panel combos (filters off, RG047)
            self.preview_panel.refresh()
        self._rebuild_journey_menu()
        self._rebuild_agent_menu()
        self._refresh_preview()  # TSK38: initial reading preview
        self.tab_bar.show()
        self.tab_bar.forceCurrentTab("Agents")  # TSK30 (1.1): default active tab is "Agents"

    def _teardown_workspace(self):
        if self.journeys_workspace is not None:
            self.journeys_workspace.setParent(None)
            self.journeys_workspace.deleteLater()
            self.journeys_workspace = None
        if self.journeys_splitter is not None:  # TSK33: also destroys the side panel
            self.journeys_splitter.setParent(None)
            self.journeys_splitter.deleteLater()
            self.journeys_splitter = None
            self.journeys_panel = None
        if self.agents_workspace is not None:
            self.agents_workspace.setParent(None)
            self.agents_workspace.deleteLater()
            self.agents_workspace = None
        if self.relationships_splitter is not None:  # TSK57: also destroys the side panel
            self.relationships_splitter.setParent(None)
            self.relationships_splitter.deleteLater()
            self.relationships_splitter = None
            self.relationships_workspace = None
            self.relationships_panel = None
        if self.preview_splitter is not None:  # TSK38: also destroys the preview + side panel
            self.preview_splitter.setParent(None)
            self.preview_splitter.deleteLater()
            self.preview_splitter = None
            self.preview_workspace = None
            self.preview_panel = None
        self._last_journeys_block_id = None
        self.journey_filter_active = False
        self.agent_filter_agent_id = None
        self.tab_bar.hide()

    def _switch_view(self, name: str):
        """TSK39 (1.1): Project > View - activate the target view. setCurrentTab
        (not forceCurrentTab) so currentChanged is emitted and the stacked page
        actually switches (TSK39 2.2)."""
        self.tab_bar.setCurrentTab(name)

    def _on_tab_changed(self, tab_name: str):
        page = self.view_pages.get(tab_name)
        if page is not None:
            self.pages.setCurrentWidget(page)
        self._update_menu_state()  # TSK39 (1.5/1.6/1.7): menu states follow the active view
        if tab_name == "Preview" and self.preview_workspace is not None:
            # TSK38: regenerate the reading preview on each switch to the view
            self._refresh_preview()
        if tab_name == "Relationships" and self.relationships_workspace is not None:
            # FN032: highlight the states anchored to the block selected in "Journeys"
            block_id = self._last_journeys_block_id
            if block_id is not None:
                nm = self._current_narrative_map()
                anchored = [s for s in nm.relationship_state if s.anchor_block_id == block_id] if nm else []
                if anchored:
                    self.relationships_workspace.focus_state(anchored[0].id)

    def _on_journeys_selection_changed(self, item):
        """Track the block selected in "Journeys" (FN032 cross-navigation) and
        refresh the menu states."""
        self._last_journeys_block_id = item.entity.id if isinstance(item, BlockNode) else None
        self._update_menu_state()  # TSK39 (1.3/1.5/1.7): menu states follow the selection

    # ---------------------------------------------------------------------
    # Blocks and transitions actions (FN014/FN016/FN018/FN020/FN022)
    # ---------------------------------------------------------------------
    def _create_new_block(self, typ: str):
        """FN014: create a block of the given type at the first free grid position
        in the currently visible area (TSK39 3.3). TSK39 (1.4): switch to the
        "Journeys" view when the action is triggered from another view."""
        if self.journeys_workspace is None:
            return
        self.tab_bar.setCurrentTab("Journeys")  # TSK39 (1.4)
        block = self.create_block_usecase.execute(typ, filter_active=self.journey_filter_active)  # RG040
        x, y = self.journeys_workspace.next_free_creation_position()
        layout = LayoutService.create_node_layout(block.id, block.typ, x, y)  # RG046: snapped
        self.journeys_workspace.create_block_node(block, layout, select=True)
        self._update_menu_state()

    def _start_transition_creation(self):
        """FN020: enter transition creation mode (trace from the source's outgoing port)."""
        if self.journeys_workspace is not None:
            self.journeys_workspace.enter_transition_creation_mode()
            self.info_bar.show_message(
                "Click the outgoing port (right) of the source block, then the incoming port (left) of the target block")

    def _on_transition_created(self, source_node, target_node):
        """Apply the transition creation use case (RG028 validation); the
        workspace never writes the model (RG058)."""
        transition = self.create_transition_usecase.execute(
            source_node.entity.id, target_node.entity.id)
        if transition is None:
            self.info_bar.show_message(
                "Transition refused: block-type matrix or duplicate ordered pair")  # RG028
            return
        self.journeys_workspace.create_connection_from_data(
            source_node, target_node, transition, select=True)
        self._update_menu_state()

    def _on_workspace_modified(self):
        """FN017: moving a block marks the project as modified."""
        self.project_service.set_modified(True)
        self._update_menu_state()

    def _on_map_modified(self):
        """TSK38: regenerate the reading preview on model change when the
        "Preview" view is active (never in the background; viewing the preview
        does not mark anything as modified)."""
        if self.preview_workspace is not None and self.tab_bar.currentTab() == "Preview":
            self._refresh_preview()

    def _refresh_preview(self):
        """TSK38: regenerate the reading preview from the model and the active
        filters (RG047/RG048/RG063/RG064). Read-only: never marks the map nor
        the project as modified."""
        if self.preview_workspace is None:
            return
        project = self.project_service.current_project
        nm = self._current_narrative_map()
        if project is None or nm is None:
            return
        journey = nm.get_active_journey() if self.journey_filter_active else None
        self.preview_workspace.refresh_preview(project, nm, journey, self.agent_filter_agent_id)

    def _get_selected_item(self):
        if self.journeys_workspace is None:
            return None
        return self.journeys_workspace.get_selected_item()

    def _duplicate_selected_block(self):
        """FN016: duplicate the selected block (Start is not duplicable, RG025)."""
        item = self._get_selected_item()
        if not isinstance(item, BlockNode):
            return
        copy = self.duplicate_block_usecase.execute(item.entity, filter_active=self.journey_filter_active)
        x, y = self.journeys_workspace.next_free_position(item.pos().x() + 120, item.pos().y())
        layout = LayoutService.create_node_layout(copy.id, copy.typ, x, y)
        self.journeys_workspace.create_block_node(copy, layout, select=True)
        self.tab_bar.setCurrentTab("Journeys")  # TSK39 (1.4): show the copy in the "Journeys" view
        self._update_menu_state()

    def _delete_selected_block(self):
        """FN018: delete the selected block, with confirmation; the cascade
        (RG023) is handled by the use case."""
        item = self._get_selected_item()
        if not isinstance(item, BlockNode):
            return
        reply = QMessageBox.question(
            self, "Confirmation",
            f"Delete block '{item.entity.lb}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply != QMessageBox.StandardButton.Yes:
            return
        removed = self.delete_block_usecase.execute(item.entity.id)  # RG023/RG025
        if removed is None:
            return
        self.journeys_workspace.remove_node(item)
        cascaded = sum(len(v) for k, v in removed.items() if k != 'block')
        if cascaded:
            self.info_bar.show_message(
                f"Block deleted; {cascaded} associated element(s) removed with it (cascade)")
        else:
            self.info_bar.show_message("Block deleted")
        self._update_menu_state()

    def _delete_selected_transition(self):
        """FN022: delete the selected transition, with confirmation."""
        item = self._get_selected_item()
        if not isinstance(item, Connection):
            return
        reply = QMessageBox.question(
            self, "Confirmation",
            "Delete the selected transition?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply != QMessageBox.StandardButton.Yes:
            return
        if self.delete_transition_usecase.execute(item.get_relation_id()):
            self.journeys_workspace.remove_connection(item)
            self.info_bar.show_message("Transition deleted")
            self._update_menu_state()

    # ---------------------------------------------------------------------
    # Journeys actions (FN023/FN025/FN027) + Display > Journey (FN026/FN029)
    # ---------------------------------------------------------------------
    def _on_side_panel_width_changed(self, width, source):
        """TSK35: keep the side panels of both map views at the same width.
        The width is session-only (decision session 11): it is NOT persisted
        to user_state.json - each project creation/open restarts at the
        standard width PANEL_WIDTH_PX."""
        if self._syncing_panel_width:
            return
        self._syncing_panel_width = True
        try:
            splitters = [self.journeys_splitter, self.relationships_splitter, self.preview_splitter]
            for sp in splitters:
                if sp is not None and sp is not source:
                    sp.set_panel_width(width)
        finally:
            self._syncing_panel_width = False

    def _resync_filter_panels(self):
        """TSK30 (4.1) + TSK33: rebuild the side panels of the map views after
        a journey/agent CRUD (the combo contents may have changed); the
        current filters are kept."""
        if self.journeys_panel is not None:
            self.journeys_panel.refresh()
        if self.relationships_panel is not None:  # TSK57: resync the "Relationships" side panel
            self.relationships_panel.refresh()
        if self.preview_panel is not None:  # TSK38: resync the "Preview" side panel
            self.preview_panel.refresh()

    def _new_journey(self):
        """FN023: create a journey through the edition dialog (TSK39 1.8: New...
        opens a window to enter the journey's label and note); the new journey is
        not activated - the active journey is unchanged."""
        nm = self._current_narrative_map()
        dialog = JourneyDialog(parent=self,
                               default_label=f"Journey {nm.get_next_id('journey')}" if nm else None)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        self.create_journey_usecase.execute(lb=values['lb'], note=values['note'])
        self._rebuild_journey_menu()
        self._resync_filter_panels()
        self._update_menu_state()

    def _delete_journey(self):
        """FN027: delete a journey chosen in a selection dialog, with confirmation
        (TSK39 1.8: Delete... opens a window instead of deleting silently).
        RG024: the last journey cannot be deleted."""
        nm = self._current_narrative_map()
        if nm is None or not nm.journey:
            return
        dialog = JourneySelectionDialog(nm.journey, parent=self, title="Delete Journey")
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        journey = dialog.get_selected_journey()
        if journey is None:
            return
        reply = QMessageBox.question(
            self, "Confirmation",
            f"Delete journey '{journey.lb}'? The attachments of its blocks are "
            f"reassigned to the default journey (RG034).",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply != QMessageBox.StandardButton.Yes:
            return
        result = self.delete_journey_usecase.execute(journey)
        if not result or not result.get('success'):
            QMessageBox.information(self, "Cannot delete journey",
                                    "The last journey of the map cannot be deleted.")
            return
        self._rebuild_journey_menu()
        if self.journeys_workspace is not None:
            self.journeys_workspace.apply_filters()
        self._resync_filter_panels()
        self._update_menu_state()

    def _rebuild_journey_menu(self):
        """Rebuild the Display > Journey menu dynamically (FN026/FN029):
        checkable 'All journeys' on top (checked = filter disabled), then one
        checkable entry per journey."""
        self.journey_menu.clear()
        all_action = self.journey_menu.addAction(_get_config("journey_list_all_label", "All journeys"))
        all_action.setCheckable(True)
        all_action.setChecked(not self.journey_filter_active)
        all_action.triggered.connect(lambda: self._set_journey_filter_active(False))
        self.journey_menu.addSeparator()
        nm = self._current_narrative_map()
        if nm is not None:
            active = nm.get_active_journey()
            for journey in nm.journey:
                # TSK39 5.1 (session 14): mark the default journey
                label = f"{journey.lb} (default)" if journey.default else journey.lb
                action = self.journey_menu.addAction(label)
                action.setCheckable(True)
                action.setChecked(self.journey_filter_active and active is journey)
                action.triggered.connect(lambda _checked=False, j=journey: self._activate_journey(j))

    def _activate_journey(self, journey):
        """FN026: activate a journey; the filter applies to it (FN029)."""
        self.activate_journey_usecase.execute(journey)
        self._set_journey_filter_active(True)
        self._update_menu_state()

    def _on_journey_filter_requested(self, journey_id):
        """TSK30 (4.1) + TSK33: the side panel journey combo of a map view
        ("Journeys" and "Relationships") mirrors Display > Journey - choosing
        a journey activates it (FN026) and enables the filter (FN029);
        "All journeys" (None) disables the filter."""
        if journey_id is None:
            self._set_journey_filter_active(False)
            return
        nm = self._current_narrative_map()
        journey = next((j for j in nm.journey if j.id == journey_id), None) if nm else None
        if journey is not None:
            self._activate_journey(journey)

    def _set_journey_filter_active(self, active: bool):
        """FN029/RG048: toggle the journey filter on the map views (visual only,
        RG047: does not mark the project as modified). TSK53 (session 14):
        re-checking "All journeys" also resets the active journey to the default
        one, without marking the project as modified (session state)."""
        self.journey_filter_active = active
        if not active:  # TSK53: reset active journey to the default (no set_modified)
            nm = self._current_narrative_map()
            if nm is not None:
                default = JourneyService.get_default_journey(nm)
                if default is not None and nm.active_journey_id != default.id:
                    self.activate_journey_usecase.execute(default, mark_modified=False)
        if self.journeys_workspace is not None:
            self.journeys_workspace.set_journey_filter_active(active)
        if self.relationships_workspace is not None:  # TSK57: RG075 on state cards
            self.relationships_workspace.set_journey_filter_active(active)
        if self.journeys_panel is not None:  # TSK33: resync the "Journeys" side panel
            self.journeys_panel.set_journey_filter_active(active)
        if self.relationships_panel is not None:  # TSK57: resync the "Relationships" side panel
            self.relationships_panel.set_journey_filter_active(active)
        if self.preview_panel is not None:  # TSK38: resync the "Preview" side panel
            self.preview_panel.set_journey_filter_active(active)
        if self.tab_bar.currentTab() == "Preview":  # TSK38: the preview is dynamic under the filters
            self._refresh_preview()
        self._rebuild_journey_menu()

    def _rebuild_agent_menu(self):
        """Rebuild the Display > Agent menu dynamically (FN039/RG063):
        checkable 'All agents' on top (checked = filter disabled), then one
        checkable entry per project agent."""
        self.agent_menu.clear()
        all_action = self.agent_menu.addAction(_get_config("agent_list_all_label", "All agents"))
        all_action.setCheckable(True)
        all_action.setChecked(self.agent_filter_agent_id is None)
        all_action.triggered.connect(lambda: self._set_agent_filter(None))
        self.agent_menu.addSeparator()
        project = self.project_service.current_project
        if project is not None:
            for agent in project.agent:
                action = self.agent_menu.addAction(agent.lb)
                action.setCheckable(True)
                action.setChecked(self.agent_filter_agent_id == agent.id)
                action.triggered.connect(lambda _checked=False, a=agent: self._set_agent_filter(a.id))

    def _set_agent_filter(self, agent_id):
        """FN039/RG063: set the agent filter on the map views (agent id, or
        None = 'All agents'); with the journey filter also active, the
        intersection applies (RG064). Visual only, not persisted (RG047)."""
        self.agent_filter_agent_id = agent_id
        if self.journeys_workspace is not None:
            self.journeys_workspace.set_agent_filter(agent_id)
        if self.relationships_workspace is not None:  # TSK57: RG077 dual - StateAgent here
            self.relationships_workspace.set_agent_filter(agent_id)
        if self.journeys_panel is not None:  # TSK33: resync the "Journeys" side panel
            self.journeys_panel.set_agent_filter(agent_id)
        if self.relationships_panel is not None:  # TSK57: resync the "Relationships" side panel
            self.relationships_panel.set_agent_filter(agent_id)
        if self.preview_panel is not None:  # TSK38: resync the "Preview" side panel
            self.preview_panel.set_agent_filter(agent_id)
        if self.tab_bar.currentTab() == "Preview":  # TSK38: the preview is dynamic under the filters
            self._refresh_preview()
        self._rebuild_journey_menu()
        self._rebuild_agent_menu()

    # ---------------------------------------------------------------------
    # Agents actions (FN031) + association with a block (FN030) - TSK18
    # ---------------------------------------------------------------------
    def _select_agent(self, title: str = "Select Agent"):
        """Agent selection dialog (FN031); None when cancelled."""
        project = self.project_service.current_project
        dialog = AgentSelectionDialog(project.agent, parent=self, title=title)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return None
        return dialog.get_selected_agent()

    def _new_agent(self):
        """FN031: create an agent (creation dialog)."""
        project = self.project_service.current_project
        dialog = AgentDialog(parent=self, default_label=f"Agent {project.get_next_id('agent')}")
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        agent = self.create_agent_usecase.execute(lb=values['lb'], typ=values['typ'],
                                                  note=values['note'], content=values['content'])
        if self.agents_workspace is not None:
            self.agents_workspace.add_agent_card(agent)  # TSK19b: one card per agent
        self.tab_bar.setCurrentTab("Agents")  # TSK39 (1.2): show the new agent in the "Agents" view
        self.info_bar.show_message(f"Agent '{values['lb']}' created")
        self._rebuild_agent_menu()
        self._resync_filter_panels()  # TSK33: resync both side panels (agent combos)
        self._update_menu_state()

    def _edit_agent(self, agent=None):
        """FN031: edit an agent (selection dialog + edition dialog). The agent
        can be passed directly (context menu of an agent card, TSK19b)."""
        if agent is None:
            agent = self._select_agent("Edit Agent")
        if agent is None:
            return
        dialog = AgentDialog(agent, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        self.update_agent_usecase.execute(agent, lb=values['lb'], typ=values['typ'],
                                          note=values['note'], content=values['content'])
        if self.agents_workspace is not None:
            self.agents_workspace.refresh_agent_card(agent)  # TSK19b
        self.info_bar.show_message(f"Agent '{agent.lb}' updated")
        self._refresh_participation_badges()  # agent labels appear in the block tooltips
        self._rebuild_agent_menu()
        self._resync_filter_panels()  # TSK33: resync both side panels (agent combos)
        self._update_menu_state()

    def _copy_agent(self, agent=None):
        """FN031: duplicate an agent (the agent can be passed directly from
        the context menu of an agent card, TSK19b)."""
        if agent is None:
            agent = self._select_agent("Copy Agent")
        if agent is None:
            return
        copy = self.duplicate_agent_usecase.execute(agent)
        if self.agents_workspace is not None:
            self.agents_workspace.add_agent_card(copy)  # TSK19b
        self.tab_bar.setCurrentTab("Agents")  # TSK39 (1.2): show the copy in the "Agents" view
        self.info_bar.show_message(f"Agent '{copy.lb}' created")
        self._rebuild_agent_menu()
        self._resync_filter_panels()  # TSK33: resync both side panels (agent combos)
        self._update_menu_state()

    def _delete_agent(self, agent=None):
        """FN031/RG033: delete an agent, with a confirmation reporting
        the number of cascaded elements; the cascade itself is done by the use case.
        The agent can be passed directly (context menu of an agent card, TSK19b)."""
        if agent is None:
            agent = self._select_agent("Delete Agent")
        if agent is None:
            return
        project = self.project_service.current_project
        n_part = len(ParticipationService.get_agent_participations(project, agent.id))
        n_states = len(ParticipationService.get_agent_state_links(project, agent.id))
        cascaded = n_part + n_states
        if cascaded:
            message = (f"Agent '{agent.lb}' is linked to {cascaded} element(s) "
                       f"({n_part} participation(s), {n_states} relationship state link(s)). "
                       f"Delete the agent and all of them?")
        else:
            message = f"Delete agent '{agent.lb}'?"
        reply = QMessageBox.question(self, "Confirmation", message,
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply != QMessageBox.StandardButton.Yes:
            return
        result = self.delete_agent_usecase.execute(agent.id)
        if result is None:
            self.info_bar.show_message("Cannot delete agent")
            return
        removed = result['removed']
        total = removed['participation'] + removed['state_agent']
        if total:
            self.info_bar.show_message(
                f"Agent deleted; {total} associated element(s) removed with it (cascade)")  # RG033
        else:
            self.info_bar.show_message("Agent deleted")
        self._refresh_participation_badges()
        if self.agents_workspace is not None:
            self.agents_workspace.remove_agent_card(agent.id)  # TSK19b
        self._rebuild_agent_menu()
        self._resync_filter_panels()  # TSK33: resync both side panels (agent combos)
        self._update_menu_state()

    def _associate_agent_with_block(self, agent=None):
        """FN030: 'Add Participation' (TSK39 1.3: normalized label) - pick an
        agent (or take the one of the agent card that opened the context menu,
        TSK19b), then the block currently selected in the Journeys view, and
        open the association dialog."""
        if agent is None:
            agent = self._select_agent("Associate Agent with Block")
        if agent is None:
            return
        item = self._get_selected_item()
        if not isinstance(item, BlockNode):
            self.info_bar.show_message("Select a block in the Journeys view first")
            return
        self._open_association_dialog(item.entity)

    def _open_association_dialog(self, block):
        """Open the agent association dialog for a block (FN030); the dialog's
        signals are applied through the use cases (RG058), then the block
        badges are refreshed. Also used by the block context menu (TSK19)."""
        project = self.project_service.current_project
        dialog = AgentAssociationDialog(
            project.agent, block, self._participating_agent_ids(block.id),
            new_agent_label=f"Agent {project.get_next_id('agent')}", parent=self)
        dialog.participation_toggled.connect(
            lambda agent_id, checked: self._on_participation_toggled(block, agent_id, checked, dialog))
        dialog.agent_create_requested.connect(
            lambda values: self._on_agent_create_requested(block, values, dialog))
        dialog.exec()
        self._update_menu_state()

    def _participating_agent_ids(self, block_id: int) -> set:
        nm = self.project_service.current_project.narrative_maps[0]  # MVP: single map
        return {p.agent_id for p in ParticipationService.get_block_participations(nm, block_id)}

    def _on_participation_toggled(self, block, agent_id: int, checked: bool, dialog):
        if checked:
            self.associate_participation_usecase.execute(agent_id, block.id)
            dialog.set_status(f"Agent associated with '{block.lb}'")
        else:
            self.dissociate_participation_usecase.execute(agent_id, block.id)
            dialog.set_status(f"Agent dissociated from '{block.lb}'")
        self._refresh_participation_badges()
        dialog.refresh(self.project_service.current_project.agent,
                       self._participating_agent_ids(block.id))

    def _on_agent_create_requested(self, block, values: dict, dialog):
        """FN030: create the agent and associate it with the block in one operation."""
        agent = self.create_agent_usecase.execute(lb=values['lb'], typ=values['typ'],
                                                  note=values['note'], content=values['content'])
        self.associate_participation_usecase.execute(agent.id, block.id)
        if self.agents_workspace is not None:
            self.agents_workspace.add_agent_card(agent)  # TSK19b
        self._rebuild_agent_menu()
        self._resync_filter_panels()  # TSK33: resync both side panels (agent combos)
        dialog.set_status(f"Agent '{agent.lb}' created and associated")
        self._refresh_participation_badges()
        dialog.refresh(self.project_service.current_project.agent,
                       self._participating_agent_ids(block.id))

    def _refresh_participation_badges(self):
        if self.journeys_workspace is not None:
            self.journeys_workspace.refresh_all_participation_badges()

    # ---------------------------------------------------------------------
    # Relationship states and state transitions (FN034/FN040, SU011/SU013) - TSK57
    # ---------------------------------------------------------------------
    def _active_journey_filter_id(self):
        """TSK63/RG047-RG048: id of the journey used by the journey filter when it
        is active, None when the filter is off (all journeys)."""
        nm = self._current_narrative_map()
        if nm is None or not self.journey_filter_active:
            return None
        journey = nm.get_active_journey()
        return journey.id if journey else None

    def _select_state(self, title: str = "Select State"):
        """State selection dialog (FN034); None when cancelled or no state.
        TSK63: when the journey filter is active, only the states whose anchor
        block belongs to the filtered journey are listed."""
        project = self.project_service.current_project
        nm = self._current_narrative_map()
        if project is None or nm is None or not nm.relationship_state:
            return None
        states = nm.relationship_state
        jid = self._active_journey_filter_id()
        if jid is not None:
            visible = JourneyFilterService.visible_relationship_state_ids(nm, jid)
            states = [s for s in states if s.id in visible]
        if not states:
            return None
        dialog = StateSelectionDialog(states, nm, parent=self, title=title)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return None
        return dialog.get_selected_state()

    def _select_state_transition(self, title: str = "Select State Transition"):
        """State-transition selection dialog (FN040); None when cancelled or none."""
        nm = self._current_narrative_map()
        if nm is None or not nm.state_transition:
            return None
        dialog = StateTransitionSelectionDialog(nm.state_transition, nm, parent=self, title=title)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return None
        return dialog.get_selected_transition()

    def _new_state(self):
        """FN034: create a relationship state (creation dialog); switch to the
        "Relationships" view and place the new card in the visible area."""
        project = self.project_service.current_project
        nm = self._current_narrative_map()
        if project is None or nm is None:
            return
        self.tab_bar.setCurrentTab("Relationships")
        jid = self._active_journey_filter_id()  # TSK63: restrict the anchor combo
        anchor_ids = JourneyFilterService.visible_block_ids(nm, jid) if jid is not None else None
        dialog = StateDialog(project.agent, nm, parent=self, anchor_block_ids=anchor_ids)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        try:
            state = self.create_state_usecase.execute(
                values['lb'], values['typ'], values['anchor_block_id'], values['agent_ids'],
                note=values['note'], content=values['content'])
        except ValueError as e:  # RG072 anchoring rule, FN037 type, unknown ids
            self.info_bar.show_message(f"State refused: {e}")
            return
        if self.relationships_workspace is not None:
            x, y = self.relationships_workspace.next_free_creation_position()
            layout = LayoutService.create_node_layout(
                node_id=state.id, node_type=state.typ, x=x, y=y)
            self.relationships_workspace.create_state_node(state, layout, select=True)
        self.info_bar.show_message(f"State '{state.lb}' created")
        self._update_menu_state()

    def _edit_state(self, state=None):
        """FN034: edit a relationship state (selection + edition dialogs)."""
        if state is None:
            state = self._select_state("Edit State")
        if state is None:
            return
        project = self.project_service.current_project
        nm = self._current_narrative_map()
        jid = self._active_journey_filter_id()  # TSK63: restrict the anchor combo
        anchor_ids = JourneyFilterService.visible_block_ids(nm, jid) if jid is not None else None
        dialog = StateDialog(project.agent, nm, entity=state, parent=self, anchor_block_ids=anchor_ids)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        try:
            self.update_state_usecase.execute(
                state, lb=values['lb'], typ=values['typ'], anchor_block_id=values['anchor_block_id'],
                agent_ids=values['agent_ids'], note=values['note'], content=values['content'])
        except ValueError as e:  # RG072 anchoring rule on the resulting pair
            self.info_bar.show_message(f"State refused: {e}")
            return
        if self.relationships_workspace is not None:
            node = self.relationships_workspace.find_state_node(state.id)
            if node is not None:
                node.update_entity_data()
                self.relationships_workspace.refresh_anchor_badge(node)
        self.info_bar.show_message(f"State '{state.lb}' updated")
        self._update_menu_state()

    def _delete_state(self, state=None):
        """FN034/RG076: delete a relationship state (with its cascade), with
        prior confirmation."""
        if state is None:
            state = self._select_state("Delete State")
        if state is None:
            return
        reply = QMessageBox.question(
            self, "Confirmation",
            f"Delete the state '{state.lb}' (anchor block #{state.anchor_block_id}) "
            f"and its state transitions?",  # RG076 cascade
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply != QMessageBox.StandardButton.Yes:
            return
        if self.delete_state_usecase.execute(state.id):
            if self.relationships_workspace is not None:
                node = self.relationships_workspace.find_state_node(state.id)
                self.relationships_workspace.remove_node(node)
            self.info_bar.show_message("State deleted")
        self._update_menu_state()

    def _start_state_transition_creation(self):
        """FN040: enter state-transition creation mode in the "Relationships"
        view (trace from the source state's outgoing port)."""
        if self.relationships_workspace is not None:
            self.tab_bar.setCurrentTab("Relationships")
            self.relationships_workspace.enter_transition_creation_mode()
            self.info_bar.show_message(
                "Click the outgoing port (right) of the source state, then the incoming port (left) of the target state")

    def _on_state_transition_created(self, source_node, target_node):
        """Apply the state-transition creation use case (RG073/RG074
        validation); the workspace never writes the model (RG058)."""
        transition = self.create_state_transition_usecase.execute(
            source_node.entity.id, target_node.entity.id)
        if transition is None:
            self.info_bar.show_message(
                "State transition refused: duplicate ordered pair or cycle in a journey")  # RG073/RG074
            return
        self.relationships_workspace.create_state_connection(
            source_node, target_node, transition, select=True)
        self._update_menu_state()

    def _edit_state_transition(self, transition=None):
        """FN040: edit a state transition (note only); selection dialog when no
        transition is given (application menu path)."""
        if transition is None:
            transition = self._select_state_transition("Edit State Transition")
        if transition is None:
            return
        nm = self._current_narrative_map()
        dialog = StateTransitionDialog(nm, transition=transition, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        self.update_state_transition_usecase.execute(transition, note=values['note'])
        self.info_bar.show_message("State transition updated")
        self._update_menu_state()

    def _delete_state_transition(self, transition=None):
        """FN040: delete a state transition, with prior confirmation; selection
        dialog when no transition is given (application menu path)."""
        if transition is None:
            transition = self._select_state_transition("Delete State Transition")
        if transition is None:
            return
        reply = QMessageBox.question(
            self, "Confirmation", "Delete this state transition?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply != QMessageBox.StandardButton.Yes:
            return
        if self.delete_state_transition_usecase.execute(transition.id):
            if self.relationships_workspace is not None:
                for item in list(self.relationships_workspace.scene.items()):
                    if isinstance(item, Connection) and item.get_relation_id() == transition.id:
                        self.relationships_workspace.remove_connection(item)
                        break
            self.info_bar.show_message("State transition deleted")
        self._update_menu_state()

    def _view_state_anchor_in_journeys(self, state):
        """FN032/RG056: switch to "Journeys" and focus the state's anchor block."""
        self.tab_bar.setCurrentTab("Journeys")
        if self.journeys_workspace is not None:
            self.journeys_workspace.focus_block(state.anchor_block_id)

    def _show_relationships_context_menu(self, item, global_pos):
        """RG055 + FN036: context menu of the "Relationships" view - on a state
        card or a state transition, the same labels and enabled states as
        `Project > Relations`, with the handlers applied to the item under
        the cursor; plus "View in Journeys view" (FN032) on a state card; on
        the empty grid, the creation entries. Fresh actions are created
        (pattern of `_show_agents_context_menu`): never reuse the application
        menu's own actions here, their triggered slots would fire a second
        time on top of the context-menu handler."""
        menu = QMenu(self)
        menu.setStyleSheet(theme.CONTEXT_MENU_STYLESHEET)
        if isinstance(item, StateNode):
            state = item.entity
            state_entries = (
                ('relationships_new', lambda: self._new_state()),
                ('relationships_edit', lambda s=state: self._edit_state(s)),
                ('relationships_delete', lambda s=state: self._delete_state(s)),
            )
            for key, handler in state_entries:
                src = self.menu_actions[key]
                action = menu.addAction(src.text())
                action.setEnabled(src.isEnabled())
                action.triggered.connect(lambda _checked=False, h=handler: h())
            trans_menu = menu.addMenu("Transitions")
            trans_entries = (
                ('state_transitions_new', lambda: self._start_state_transition_creation()),
                ('state_transitions_edit', lambda: self._edit_state_transition()),
                ('state_transitions_delete', lambda: self._delete_state_transition()),
            )
            for key, handler in trans_entries:
                src = self.menu_actions[key]
                action = trans_menu.addAction(src.text())
                action.setEnabled(src.isEnabled())
                action.triggered.connect(lambda _checked=False, h=handler: h())
            menu.addSeparator()
            view_action = menu.addAction("View in Journeys view")
            view_action.triggered.connect(lambda: self._view_state_anchor_in_journeys(state))
            menu.exec(global_pos)
            return
        if isinstance(item, Connection):
            transition = item.entity
            for key, handler in (
                ('state_transitions_edit', lambda t=transition: self._edit_state_transition(t)),
                ('state_transitions_delete', lambda t=transition: self._delete_state_transition(t)),
            ):
                src = self.menu_actions[key]
                action = menu.addAction(src.text())
                action.setEnabled(src.isEnabled())
                action.triggered.connect(lambda _checked=False, h=handler: h())
            menu.exec(global_pos)
            return
        # empty grid: creation entries (context-menu labels)
        new_state_action = menu.addAction("New State", lambda: self._new_state())
        new_state_action.setEnabled(self.menu_actions['relationships_new'].isEnabled())
        new_transition_action = menu.addAction("New Transition", self._start_state_transition_creation)
        new_transition_action.setEnabled(self.menu_actions['state_transitions_new'].isEnabled())
        menu.exec(global_pos)

    # ---------------------------------------------------------------------
    # Edition dialogs (FN015/FN021/FN024/FN038) - TSK12
    # ---------------------------------------------------------------------
    def _edit_selected_block(self):
        """FN015: edit the selected block (label, note, content, journey
        attachments RG042) + the participating agents (FN030, TSK39 3.1: same
        principle as the journey attachments)."""
        item = self._get_selected_item()
        if not isinstance(item, BlockNode):
            return
        nm = self._current_narrative_map()
        project = self.project_service.current_project
        attached = JourneyService.attachment_journey_ids(nm, item.entity.id)
        dialog = BlockDialog(item.entity, nm.journey, attached,
                             agents=project.agent,
                             participating_agent_ids=self._participating_agent_ids(item.entity.id),
                             parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        self.update_block_usecase.execute(
            item.entity, lb=values['lb'], note=values['note'], content=values['content'],
            journey_ids=values['journey_ids'])
        # TSK39 (3.1): apply the participation set chosen in the dialog (FN030)
        wanted = set(values['agent_ids'])
        current = self._participating_agent_ids(item.entity.id)
        for agent_id in wanted - current:
            self.associate_participation_usecase.execute(agent_id, item.entity.id)
        for agent_id in current - wanted:
            self.dissociate_participation_usecase.execute(agent_id, item.entity.id)
        item.update_entity_data()  # type label + tooltip refresh
        self.journeys_workspace.apply_filters()
        self._refresh_participation_badges()
        self._update_menu_state()

    def _edit_selected_transition(self):
        """FN021: edit the selected transition's note."""
        item = self._get_selected_item()
        if not isinstance(item, Connection):
            return
        dialog = TransitionDialog(item.get_transition(), parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        self.update_transition_usecase.execute(item.get_transition(), note=dialog.get_values()['note'])
        self._update_menu_state()

    def _edit_journey(self):
        """FN024: edit a journey (label, note) chosen via a selection dialog
        (TSK39 5.2, session 14: the journey is no longer implicitly the active
        one - a selection window is shown first, like the other entries)."""
        nm = self._current_narrative_map()
        if nm is None or not nm.journey:
            return
        selection = JourneySelectionDialog(nm.journey, parent=self, title="Edit Journey")
        if selection.exec() != QDialog.DialogCode.Accepted:
            return
        journey = selection.get_selected_journey()
        if journey is None:
            return
        dialog = JourneyDialog(journey, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        self.update_journey_usecase.execute(journey, lb=values['lb'], note=values['note'])
        self._rebuild_journey_menu()
        self._resync_filter_panels()
        self._update_menu_state()

    def _set_default_journey(self):
        """FN038/RG062: designate the default journey via a selection dialog
        (the active journey is not modified)."""
        nm = self._current_narrative_map()
        if nm is None or not nm.journey:
            return
        dialog = JourneySelectionDialog(nm.journey, parent=self, title="Set as Default Journey")
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        chosen = dialog.get_selected_journey()
        if chosen is not None:
            self.set_default_journey_usecase.execute(chosen)
            self._rebuild_journey_menu()
            self._resync_filter_panels()
            self._update_menu_state()

    # ---------------------------------------------------------------------
    # Context menu: dynamically aligned with the application menu (RG055)
    # ---------------------------------------------------------------------
    def _show_workspace_context_menu(self, item, global_pos):
        """Build the context menu from the application menu's own actions (same
        labels, shortcuts and enabled states), according to the selected
        graphical object; the chosen action triggers the same handler as the
        application menu."""
        menu = QMenu(self)
        menu.setStyleSheet(theme.CONTEXT_MENU_STYLESHEET)
        if isinstance(item, BlockNode):
            for key in ('blocks_edit', 'blocks_copy', 'blocks_delete'):
                menu.addAction(self.menu_actions[key])
            # FN030 (TSK19b) + TSK39 (1.3): context-menu label on a block,
            # normalized like the application menu entry ("Add Participation"),
            # same handler as Project > Agents > Add Participation
            project = self.project_service.current_project
            has_agents = project is not None and bool(project.agent)
            associate_action = menu.addAction(
                "Add Participation", lambda: self._open_association_dialog(item.entity))
            associate_action.setEnabled(has_agents and self.menu_actions['agents_associate'].isEnabled())
        elif isinstance(item, Connection):
            for key in ('transitions_edit', 'transitions_delete'):
                menu.addAction(self.menu_actions[key])
        else:
            # TSK16: on the empty grid the creation entries carry context-menu
            # labels ("New Block" / "New Transition"); the same handlers as
            # the application menu (Project > Blocks > New, Project >
            # Transitions > New) are triggered
            new_block_menu = menu.addMenu("New Block")
            for key in ('blocks_new_scene', 'blocks_new_pivot', 'blocks_new_condition', 'blocks_new_ending'):
                new_block_menu.addAction(self.menu_actions[key])
            menu.addAction("New Transition", self._start_transition_creation)
        menu.exec(global_pos)

    def _show_agents_context_menu(self, item, global_pos):
        """Context menu of the "Agents" view (RG055): same labels and enabled
        states as the application menu (Project > Agents), with the handlers
        applied to the agent of the card under the cursor (TSK19b); on the
        empty area, the creation entry ("New...")."""
        menu = QMenu(self)
        menu.setStyleSheet(theme.CONTEXT_MENU_STYLESHEET)
        if isinstance(item, AgentCardItem):
            agent = item.entity
            for key, handler in (('agents_edit', self._edit_agent),
                                 ('agents_copy', self._copy_agent),
                                 ('agents_delete', self._delete_agent),
                                 ('agents_associate', self._associate_agent_with_block)):
                src = self.menu_actions[key]
                action = menu.addAction(src.text())
                action.setEnabled(src.isEnabled())
                action.triggered.connect(lambda _checked=False, h=handler, a=agent: h(a))
        else:
            menu.addAction(self.menu_actions['agents_new'])
        menu.exec(global_pos)

    # ---------------------------------------------------------------------
    # About dialogs (FN003/FN004)
    # ---------------------------------------------------------------------
    def _show_changelog(self):
        ChangeLogDialog(self.change_log_service, self).exec()

    def _show_about(self):
        AboutDialog(self.about_service, self).exec()
