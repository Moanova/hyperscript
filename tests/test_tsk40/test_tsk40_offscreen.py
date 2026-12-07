# Application  : Hyperscript
# Script       : test_tsk40_offscreen.py
# Version      : 1
# Date         : 2026-11-26
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Offscreen tests for TSK40 (session 12 TSC corrections, revised TSK54
rework): side panel section labels renamed - "Journey" -> "Journey Filter",
"Agent" -> "Agent Filter" (the "Block Sequence" list of the old matrix view
is gone with the TSK54 rework)."""

import pytest

pytest.importorskip("PySide6")

try:
    from PySide6.QtWidgets import QApplication, QLabel
except Exception as e:  # libGL missing, no display, ...
    pytest.skip(f"Qt not usable in this environment: {e}", allow_module_level=True)

from ui.main_window import MainWindow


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


def _label_texts(panel):
    return [lbl.text() for lbl in panel.findChildren(QLabel)]


# ---------------------------------------------------------------------
# TSK40: renommages des sections du panneau latéral
# ---------------------------------------------------------------------
def test_tsk40_panel_section_labels_renamed(qapp):
    mw = make_main_window()
    try:
        for panel in (mw.journeys_panel, mw.preview_panel):
            texts = _label_texts(panel)
            assert "Journey Filter" in texts
            assert "Agent Filter" in texts
            assert "Journey" not in texts
            assert "Agent" not in texts
            assert "Block Sequence" not in texts  # block list removed (TSK54 rework)
    finally:
        close_main_window(mw)


# ---------------------------------------------------------------------
# TSK40: règle 2.4 inversée - parcours sur "All journeys", type si filtré
# ---------------------------------------------------------------------
