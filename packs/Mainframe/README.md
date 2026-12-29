# Mainframe, a Plasma 6 theme

The machine room: continuous green-bar printer paper with tractor-feed holes
by day, an amber phosphor terminal by night. **Amber** is dark and
**Greenbar** light.

```sh
./install.sh            # Amber
./install.sh greenbar   # Greenbar; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a thin status line along the bottom, like a terminal multiplexer, with your desktops, named windows, the tray and an ISO date. **Style 2**: a menu bar along the top (the launcher, the app's menus, desktops, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** the title bar is a band of printout. On paper, the side margins carry tractor-feed holes and a perforation; on amber, the title has scan lines. The buttons are bracketed: [_] [#] [X].
- **Panel and popups:** square frames with perforated edges. The focused window gets an inverse-video highlight.
- **Job Status widget:** a fixed-width report on green-bar rows, with block-character gauges for CPU, memory, disk and GPU. It also lists network, load, process count and uptime, and ends with a blinking `RC=0000 READY`.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** (amber is warm but keeps its colours distinct) and an IPL splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Greenbar `#d6ecd0`, Amber `#140e03`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** IBM Plex Mono (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
