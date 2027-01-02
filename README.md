# puddletag-lock-layout

A [puddletag](https://github.com/puddletag/puddletag) plugin that locks the window layout at every start.

- Hides the panels' title bars (with their close and float buttons).
- Stops panels from being moved, floated or closed.
- Translatable (Qt Linguist); Polish included.
- Leaves a small gap above each panel, so its first label isn't glued to the top edge.

In the **Plugins** menu:

- **Lock layout** – tick or untick to lock or unlock, no restart needed.
- **Lock layout: top gap...** – the gap above panels in pixels (0–100, default 6), remembered in puddletag's settings.

## Install

**Arch Linux:** put the `PKGBUILD` in an empty folder and run `makepkg -si` there.
It downloads the newest version from this repository (a `-git` package).

**Anywhere else:** copy `info`, `__init__.py` and the `translations` folder into
`~/.local/share/puddletag/plugins/lock_layout/`.

Then in puddletag: *Edit → Preferences → Plugins*, tick **Lock layout at start**, and restart puddletag.

## Translations

**New translations are very welcome!** The plugin speaks the language puddletag runs in, when it has a translation for it.
Translations are Qt Linguist files in `translations/`: `lock_layout_pl.ts` (Polish) and its compiled `lock_layout_pl.qm`.

To add a language, e.g. German:

1. Copy `lock_layout_pl.ts` to `lock_layout_de.ts` and change `language="pl_PL"` to `language="de_DE"` at its top.
2. Translate it in Qt Linguist, then *File → Release As…* `lock_layout_de.qm`.
3. Send both files as a pull request.

After changing texts in `__init__.py`, refresh the `.ts` files with
`pyside6-lupdate __init__.py -no-obsolete -ts translations/lock_layout_pl.ts` (or `lupdate`).

## License

GPL-3.0-or-later, like puddletag.

## Versions

To build an older version, put its commit at the end of `source=` in the PKGBUILD, e.g. `git+…/puddletag-lock-layout.git#commit=a00e5c4`.

| Version | Commit |
|---|---|
| 0.6 | `a00e5c4` |
| 0.5 | `ac3a661` |
