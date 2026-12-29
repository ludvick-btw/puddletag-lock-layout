"""Locks puddletag's layout at every start: the panels' title bars, with
their close and float buttons, are hidden. Plugins → Lock layout unlocks
the panels until it is ticked again (or until the next start).
Plugins → Lock layout: top gap… sets the empty strip left above each panel."""

import os

from PyQt6.QtCore import QCoreApplication, QLocale, QSize, QTimer, QTranslator
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QDockWidget, QInputDialog, QWidget

from ... import puddletag
from ...puddleobjects import PuddleConfig, language_locale, saved_language

SECTION = 'lock_layout'
CONTEXT = 'Lock layout plugin'

# The plugin's texts are translated like puddletag's own: one .qm file per
# language in the translations folder (lock_layout_pl.qm), made with Qt
# Linguist from the matching .ts file.
TRANSLATIONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translations')
_translators = []  # Must live as long as puddletag.


def _languages():
    """Our translations, by language name (pl, de, pt_BR)."""
    try:
        names = os.listdir(TRANSLATIONS)
    except OSError:
        return {}
    return {
        n[len('lock_layout_') : -3]: os.path.join(TRANSLATIONS, n)
        for n in names
        if n.startswith('lock_layout_') and n.endswith('.qm')
    }


def _chosen_language(langs):
    """The language puddletag runs in, as it chooses it: the one set in
    Preferences, else the system's."""
    lang = PuddleConfig().get('main', 'lang', 'auto')
    if lang == 'default':
        return None
    name = saved_language(lang, langs)
    if name is not None:
        return name
    for tag in QLocale.system().uiLanguages():
        wanted = language_locale(tag)
        if wanted is None:
            continue
        if wanted.language() == QLocale.Language.English:
            return None
        for name in sorted(langs):
            locale = language_locale(name)
            if locale is not None and locale.language() == wanted.language():
                return name
    return None


def _load_translation():
    langs = _languages()
    name = _chosen_language(langs)
    if name:
        translator = QTranslator()
        if translator.load(langs[name]):
            QCoreApplication.installTranslator(translator)
            _translators.append(translator)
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
        window,
        QCoreApplication.translate('Lock layout plugin', 'Lock layout'),
        QCoreApplication.translate('Lock layout plugin', 'Top gap above panels (pixels):'),
        _gap(),
        0,
        100,
    )
    if ok:
        PuddleConfig().set(SECTION, 'top_gap', value)
        if state['locked']:
            _set_locked(window, True)


def init(parent=None):
    _load_translation()
    lock = QAction(QCoreApplication.translate('Lock layout plugin', 'Lock layout'), parent)
    lock.setObjectName('Lock layout at start')
    lock.setCheckable(True)
    lock.setChecked(True)
    lock.toggled.connect(lambda locked: _set_locked(parent, locked))

    gap = QAction(QCoreApplication.translate('Lock layout plugin', 'Lock layout: top gap...'), parent)
    gap.setObjectName('Lock layout top gap')
    gap.triggered.connect(lambda: _ask_gap(parent))

    # puddletag translates its own menu names.
    puddletag.add_shortcuts('&Plugins', [lock, gap])
    # After the window has restored its docks.
    QTimer.singleShot(0, lambda: _set_locked(parent, True))
