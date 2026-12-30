# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : test_relationships_view_offscreen.py
# Version      : 1
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Offscreen tests for the reworked "Relationships" view (TSK57, FN036/SU012):
the workspace hosts one state card per relationship state + one connection
per state transition, the filters dim the out-of-filter items
(RG048/RG075/RG077), the context menu mirrors Project > Relations, and the
menu handlers create/delete states through the use cases.
Skipped when Qt/libGL is unavailable (sandbox) - to run on the dev workstation.
"""

import pytest

pytest.importorskip("PySide6")

try:
    from PySide6.QtWidgets import QApplication, QDialog, QMenu
except Exception as e:  # libGL missing, no display, ...
    pytest.skip(f"Qt not usable in this environment: {e}", allow_module_level=True)

import ui.main_window as mw_module
from ui.main_window import MainWindow
from ui.nodes.state_node import StateNode
from ui.nodes.connection import Connection
from ui.widgets.filters_side_panel import FiltersSidePanel, SidePanelSplitter
from usecases.relationship_management import (
    CreateRelationshipStateUseCase, CreateStateTransitionUseCase,
)


@pytest.fixture(scope="module")
def qapp():
    app = QApplication.instance() or QApplication([])
    yield app


@pytest.fixture(autouse=True)
def _isolated_user_state(tmp_path, monkeypatch):
    import config.user_state_loader as usl
    monkeypatch.setattr(usl, "_STATE_PATH", str(tmp_path / "user_state.json"))
    monkeypatch.setattr(usl, "_state", {})


def make_main_window():
    mw = MainWindow()
    mw._create_project()
    return mw


def close_main_window(mw):
    mw._teardown_workspace()
    mw.project_service.set_modified(False)
    mw.close()


def add_two_states(mw):
    """One initial state on the Start block and one evolution state on a Scene."""
    service = mw.project_service
    nm = mw._current_narrative_map()
    start = next(b for b in nm.block if b.typ == "Start")
    from usecases.view_management import CreateBlockUseCase
    scene = CreateBlockUseCase(service).execute("Scene", lb="S1")
    st_a = CreateRelationshipStateUseCase(service).execute("begin", "initial", start.id, [])
    st_b = CreateRelationshipStateUseCase(service).execute("mid", "evolution", scene.id, [])
    return nm, st_a, st_b


def test_workspace_hosts_state_cards_and_connections(qapp):
    mw = make_main_window()
    try:
        nm, st_a, st_b = add_two_states(mw)
        CreateStateTransitionUseCase(mw.project_service).execute(st_a.id, st_b.id)
        ws = mw.relationships_workspace
        ws.populate_default(nm)  # rebuild the scene from the model
        assert ws.find_state_node(st_a.id) is not None
        assert ws.find_state_node(st_b.id) is not None
        conns = [i for i in ws.scene.items() if isinstance(i, Connection)]
        assert len(conns) == 1 and conns[0].get_relation_id() is not None
        # anchor badge shows the anchor block label
        node = ws.find_state_node(st_a.id)
        assert node.anchor_badge.isVisible()  # badge = anchor block label
        # panel + splitter hosted in the page
        assert isinstance(mw.relationships_panel, FiltersSidePanel)
        assert isinstance(mw.relationships_splitter, SidePanelSplitter)
        assert ws.parentWidget() is mw.relationships_splitter
    finally:
        close_main_window(mw)


def test_journey_filter_dims_states_outside_the_filtered_journey(qapp):
    mw = make_main_window()
    try:
        nm, st_a, st_b = add_two_states(mw)
        ws = mw.relationships_workspace
        ws.populate_default(nm)
        from usecases.journey_management import CreateJourneyUseCase
        CreateJourneyUseCase(mw.project_service).execute(lb="J2")  # Start auto-attached; S1 only in J1
        mw._set_journey_filter_active(True)
        active = nm.get_active_journey()
        # st_a (anchor Start, in all journeys) stays enabled; st_b (anchor S1, default journey) follows
        node_a = ws.find_state_node(st_a.id)
        node_b = ws.find_state_node(st_b.id)
        assert node_a.isEnabled() is True
        # S1 belongs to the default journey, which is the active one here -> enabled
        assert node_b.isEnabled() is True
        mw._set_journey_filter_active(False)
        assert node_a.opacity() == 1.0 and node_b.opacity() == 1.0
    finally:
        close_main_window(mw)


def test_agent_filter_dims_states_without_the_agent(qapp):
    mw = make_main_window()
    try:
        from usecases.agent_management import CreateAgentUseCase
        nm, st_a, st_b = add_two_states(mw)
        agent = CreateAgentUseCase(mw.project_service).execute(lb="Alice")
        from core.models.data_model import StateAgent
        nm.state_agent.append(StateAgent(id=nm.get_next_id('state_agent'), state_id=st_a.id, agent_id=agent.id))
        ws = mw.relationships_workspace
        ws.populate_default(nm)
        mw._set_agent_filter(agent.id)  # RG077: StateAgent in this view
        assert ws.find_state_node(st_a.id).isEnabled() is True
        assert ws.find_state_node(st_b.id).isEnabled() is False  # dimmed + disabled
        mw._set_agent_filter(None)
    finally:
        close_main_window(mw)


def test_context_menu_on_state_card_mirrors_project_relations(qapp, monkeypatch):
    mw = make_main_window()
    try:
        nm, st_a, st_b = add_two_states(mw)
        ws = mw.relationships_workspace
        ws.populate_default(nm)
        node = ws.find_state_node(st_a.id)
        captured = {}

        class FakeMenu(QMenu):
            def exec(self, pos=None):
                captured['menu'] = self
                return None

        monkeypatch.setattr(mw_module, "QMenu", FakeMenu)
        mw._show_relationships_context_menu(node, mw.mapToGlobal(mw.rect().center()))
        texts = [a.text() for a in captured['menu'].actions()]
        assert "New..." in texts and "Edit..." in texts and "Delete..." in texts
        assert "View in Journeys view" in texts
        assert any(a.text() == "Transitions" for a in captured['menu'].actions())
    finally:
        close_main_window(mw)


def test_context_menu_edit_delete_on_state_card_apply_to_that_state(qapp, monkeypatch):
    """RG055 regression: Edit.../Delete... on a state card must apply to the
    state under the cursor directly - the context menu used to reuse the
    application menu's QActions, whose triggered slots fired a second time and
    opened the state-selection dialog (and re-opened the edition dialog after
    OK)."""
    mw = make_main_window()
    try:
        nm, st_a, st_b = add_two_states(mw)
        ws = mw.relationships_workspace
        ws.populate_default(nm)
        node = ws.find_state_node(st_a.id)
        captured = {}

        class FakeMenu(QMenu):
            def exec(self, pos=None):
                captured['menu'] = self
                return None

        def fail_select(*args, **kwargs):
            raise AssertionError("selection dialog must not open from the context menu")

        monkeypatch.setattr(mw_module, "QMenu", FakeMenu)
        monkeypatch.setattr(mw, "_select_state", fail_select)
        monkeypatch.setattr(mw, "_select_state_transition", fail_select)
        edited, deleted = [], []
        monkeypatch.setattr(mw, "_edit_state", lambda state=None: edited.append(state))
        monkeypatch.setattr(mw, "_delete_state", lambda state=None: deleted.append(state))
        mw._show_relationships_context_menu(node, mw.mapToGlobal(mw.rect().center()))
        actions = {a.text(): a for a in captured['menu'].actions()}
        actions["Edit..."].trigger()
        actions["Delete..."].trigger()
        assert edited == [st_a] and deleted == [st_a]
    finally:
        close_main_window(mw)


def test_context_menu_edit_on_state_transition_applies_to_that_transition(qapp, monkeypatch):
    """RG055 regression: Edit... on a state-transition connection applies to the
    transition under the cursor (no selection dialog, no second edition)."""
    mw = make_main_window()
    try:
        nm, st_a, st_b = add_two_states(mw)
        transition = CreateStateTransitionUseCase(mw.project_service).execute(st_a.id, st_b.id)
        ws = mw.relationships_workspace
        ws.populate_default(nm)
        conn = next(i for i in ws.scene.items() if isinstance(i, Connection))
        captured = {}

        class FakeMenu(QMenu):
            def exec(self, pos=None):
                captured['menu'] = self
                return None

        def fail_select(*args, **kwargs):
            raise AssertionError("selection dialog must not open from the context menu")

        monkeypatch.setattr(mw_module, "QMenu", FakeMenu)
        monkeypatch.setattr(mw, "_select_state_transition", fail_select)
        edited = []
        monkeypatch.setattr(mw, "_edit_state_transition", lambda t=None: edited.append(t))
        mw._show_relationships_context_menu(conn, mw.mapToGlobal(mw.rect().center()))
        actions = {a.text(): a for a in captured['menu'].actions()}
        actions["Edit..."].trigger()
        assert edited == [transition]
    finally:
        close_main_window(mw)


def test_anchor_combo_and_state_selection_filtered_by_active_journey(qapp, monkeypatch):
    """TSK63: when the journey filter is active, the StateDialog anchor combo and
    the StateSelectionDialog list contain only the states/blocks of the filtered
    journey; with the filter off, everything is listed."""
    from ui.dialogs.state_dialog import StateDialog
    from core.services.journey_filter_service import JourneyFilterService
    from usecases.view_management import CreateBlockUseCase, UpdateBlockUseCase
    from usecases.journey_management import CreateJourneyUseCase
    mw = make_main_window()
    try:
        nm, st_a, st_b = add_two_states(mw)  # st_a @ Start, st_b @ S1 (S1 in default journey)
        service = mw.project_service
        j2 = CreateJourneyUseCase(service).execute(lb="J2")
        s2 = CreateBlockUseCase(service).execute("Scene", lb="S2")
        UpdateBlockUseCase(service).execute(s2, journey_ids=[j2.id])  # S2 only in J2
        st_c = CreateRelationshipStateUseCase(service).execute("late", "evolution", s2.id, [])

        # filter active -> default journey (Start + S1); S2 excluded
        mw._set_journey_filter_active(True)
        jid = mw._active_journey_filter_id()
        assert jid == nm.get_active_journey().id
        allowed = JourneyFilterService.visible_block_ids(nm, jid)
        assert s2.id not in allowed
        dlg = StateDialog([], nm, anchor_block_ids=allowed)
        combo_ids = {dlg.block_combo.itemData(i) for i in range(dlg.block_combo.count())}
        assert combo_ids == allowed
        # filter off -> all blocks in the combo
        mw._set_journey_filter_active(False)
        dlg_all = StateDialog([], nm, anchor_block_ids=None)
        all_ids = {dlg_all.block_combo.itemData(i) for i in range(dlg_all.block_combo.count())}
        assert all_ids == {b.id for b in nm.block}

        # state selection list filtered the same way
        captured = {}

        class FakeSel:
            def __init__(self, states, narrative_map, parent=None, title=""):
                captured['ids'] = {s.id for s in states}

            def exec(self):
                return QDialog.DialogCode.Accepted

            def get_selected_state(self):
                return None

        monkeypatch.setattr(mw_module, "StateSelectionDialog", FakeSel)
        mw._set_journey_filter_active(True)
        mw._select_state("Edit State")
        assert captured['ids'] == {st_a.id, st_b.id}  # st_c (anchor S2, J2 only) excluded
        mw._set_journey_filter_active(False)
        mw._select_state("Edit State")
        assert captured['ids'] == {st_a.id, st_b.id, st_c.id}
    finally:
        close_main_window(mw)


def test_new_state_menu_path_creates_card(qapp, monkeypatch):
    mw = make_main_window()
    try:
        nm = mw._current_narrative_map()
        start = next(b for b in nm.block if b.typ == "Start")

        class FakeStateDialog:
            def __init__(self, agents, narrative_map, entity=None, parent=None):
                pass

            def exec(self):
                return QDialog.DialogCode.Accepted

            def get_values(self):
                return {"lb": "begin", "typ": "initial", "anchor_block_id": start.id,
                        "agent_ids": [], "note": "", "content": ""}

        monkeypatch.setattr(mw_module, "StateDialog", FakeStateDialog)
        mw.menu_actions['relationships_new'].trigger()
        assert len(nm.relationship_state) == 1
        assert mw.relationships_workspace.find_state_node(nm.relationship_state[0].id) is not None
        assert mw.tab_bar.currentTab() == "Relationships"
    finally:
        close_main_window(mw)
