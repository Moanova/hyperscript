# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : test_main_window_smoke_offscreen.py
# Version      : 2
# Date         : 2026-12-07
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Offscreen smoke test for MainWindow project opening (TSK54 rework).

Checks that creating a project through MainWindow builds the workspaces and
hosts them in their pages; the "Relationships" page stays empty until the
reworked view lands (TSK57). Skipped when Qt/libGL is unavailable (sandbox) -
to run on the dev workstation.
"""

import pytest

pytest.importorskip("PySide6")

try:
    from PySide6.QtWidgets import QApplication, QDialog
except Exception as e:  # libGL missing, no display, ...
    pytest.skip(f"Qt not usable in this environment: {e}", allow_module_level=True)

import ui.main_window as mw_module
from ui.main_window import MainWindow
from ui.widgets.filters_side_panel import FiltersSidePanel  # TSK33


class FakeJourneyDialog:
    """TSK39 (1.8): _new_journey opens the edition dialog - mocked here."""

    def __init__(self, *args, **kwargs):
        pass

    def exec(self):
        return QDialog.DialogCode.Accepted

    def get_values(self):
        return {"lb": "Journey 2", "note": ""}


@pytest.fixture(scope="module")
def qapp():
    app = QApplication.instance() or QApplication([])
    yield app


@pytest.fixture(autouse=True)
def _isolated_user_state(tmp_path, monkeypatch):
    """TSK35: redirect user_state.json reads/writes to a temp file (the real
    one is tracked in git)."""
    import config.user_state_loader as usl
    monkeypatch.setattr(usl, "_STATE_PATH", str(tmp_path / "user_state.json"))
    monkeypatch.setattr(usl, "_state", {})


def test_create_project_builds_all_workspaces(qapp):
    mw = MainWindow()
    try:
        mw._create_project()  # FN005: create + open + _init_workspace
        assert mw.project_opened is True
        assert mw.journeys_workspace is not None
        assert mw.agents_workspace is not None
        # TSK54 rework: no "Relationships" workspace until TSK57; the page exists and is empty
        assert mw.relationships_workspace is None
        assert mw.relationships_page is mw.view_pages["Relationships"]
        assert mw.relationships_page.layout().count() == 0
        # each workspace is hosted in its page
        assert mw.journeys_workspace.parentWidget() is not None
        # TSK33: the "Journeys" page hosts the shared filters side panel
        assert mw.journeys_splitter is not None
        assert isinstance(mw.journeys_panel, FiltersSidePanel)
        assert mw.journeys_workspace.parentWidget() is mw.journeys_splitter
        assert isinstance(mw.preview_panel, FiltersSidePanel)
        # TSK30 (1.1): the default active view on project creation is "Agents"
        assert mw.tab_bar.currentTab() == "Agents"
        assert mw.pages.currentWidget() is mw.view_pages["Agents"]
    finally:
        mw._teardown_workspace()
        mw.close()


def test_journey_filter_requested_activates_journey(qapp, monkeypatch):
    """TSK30 (4.1): the side panel journey combo emits the chosen journey id;
    the MainWindow handler activates that journey (FN026) and enables the
    filter (FN029); None = "All journeys" disables the filter."""
    mw = MainWindow()
    try:
        mw._create_project()
        monkeypatch.setattr(mw_module, "JourneyDialog", FakeJourneyDialog)  # TSK39 (1.8)
        mw._new_journey()  # second journey (FN023, via the real menu path)
        nm = mw._current_narrative_map()
        j2 = nm.journey[-1]
        received = []
        mw.journeys_panel.journey_filter_requested.connect(lambda jid: received.append(jid))
        # choosing the second journey in the panel activates it + filter on
        mw.journeys_panel.journey_combo.setCurrentIndex(2)
        assert received[-1] == j2.id
        assert nm.get_active_journey() is j2
        assert mw.journey_filter_active is True
        # "All journeys" disables the filter (active journey unchanged)
        mw._on_journey_filter_requested(None)  # TSK33: handler shared by the panels
        assert mw.journey_filter_active is False
        assert nm.get_active_journey() is j2
    finally:
        mw._teardown_workspace()
        mw.project_service.set_modified(False)  # avoid the quit confirmation dialog
        mw.close()


def test_window_initial_geometry_without_fixed_minimum(qapp):
    """TSK34 (retour 4): planoscript pattern - initial geometry 1280x720 via
    setGeometry, NO fixed minimum size (the views drive the effective min)."""
    mw = MainWindow()
    try:
        assert mw.geometry().width() == 1280 and mw.geometry().height() == 720
        assert mw.minimumSize().width() < 1280
        assert mw.minimumSize().height() < 720
    finally:
        mw.close()
