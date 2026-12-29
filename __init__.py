"""Locks puddletag's layout at every start: the panels' title bars, with
their close and float buttons, are hidden. Plugins → Lock layout unlocks
the panels until it is ticked again (or until the next start).
Plugins → Lock layout: top gap… sets the empty strip left above each panel."""

from PyQt6.QtCore import QT_TRANSLATE_NOOP, QSize, QTimer
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QDockWidget, QInputDialog, QWidget

from ... import puddletag
from ...puddleobjects import PuddleConfig

SECTION = 'lock_layout'
state = {'locked': True}


def _gap():
    return PuddleConfig().get(SECTION, 'top_gap', 6, getint=True)


class _Spacer(QWidget):
    # A dock sizes its title bar by sizeHint(), not by a fixed height.
    def __init__(self, height):
        super().__init__()
        self._height = height

    def sizeHint(self):
        return QSize(0, self._height)

    def minimumSizeHint(self):
        return QSize(0, self._height)


def _spacer():
    return _Spacer(_gap())


def _set_locked(window, locked):
    state['locked'] = locked
    features = state.setdefault('features', {})
    for dock in window._docks:
        if locked:
            features.setdefault(dock, dock.features())
            # Without this a panel can still be dragged by its (empty)
            # title strip or by its tab.
            dock.setFeatures(QDockWidget.DockWidgetFeature.NoDockWidgetFeatures)
            dock.setTitleBarWidget(_spacer())
        else:
            dock.setFeatures(features.get(dock, dock.features()))
            dock.setTitleBarWidget(None)


def _ask_gap(window):
    value, ok = QInputDialog.getInt(
        window, 'Lock layout', 'Top gap above panels (pixels):', _gap(), 0, 100)
    if ok:
        PuddleConfig().set(SECTION, 'top_gap', value)
        if state['locked']:
            _set_locked(window, True)


def init(parent=None):
    lock = QAction('Lock layout', parent)
    lock.setObjectName('Lock layout at start')
    lock.setCheckable(True)
    lock.setChecked(True)
    lock.toggled.connect(lambda locked: _set_locked(parent, locked))

    gap = QAction('Lock layout: top gap...', parent)
    gap.setObjectName('Lock layout top gap')
    gap.triggered.connect(lambda: _ask_gap(parent))

    puddletag.add_shortcuts(QT_TRANSLATE_NOOP('Menus', '&Plugins'), [lock, gap])
    # After the window has restored its docks.
    QTimer.singleShot(0, lambda: _set_locked(parent, True))
