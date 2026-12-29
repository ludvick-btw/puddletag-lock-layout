# puddletag-lock-layout

A [puddletag](https://github.com/puddletag/puddletag) plugin that locks the window layout at every start.

- Hides the panels' title bars (with their close and float buttons).
- Stops panels from being moved, floated or closed.
- Leaves a small gap above each panel, so its first label isn't glued to the top edge.

In the **Plugins** menu:

- **Lock layout** – tick or untick to lock or unlock, no restart needed.
- **Lock layout: top gap...** – the gap above panels in pixels (0–100, default 6), remembered in puddletag's settings.

## Install

**Arch Linux:** in this folder run `makepkg -si`.

**Anywhere else:** copy `info` and `__init__.py` into
`~/.local/share/puddletag/plugins/lock_layout/`.

Then in puddletag: *Edit → Preferences → Plugins*, tick **Lock layout at start**, and restart puddletag.

## License

GPL-3.0-or-later, like puddletag.
