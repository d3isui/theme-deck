# Bokeh, a Plasma 6 theme

A tiled-window desk at night: slate panels with thick grey borders over
blurred city lights, soft pastel accents and a polybar-style status line.
**Slate** is dark and **Fog** light.

```sh
./install.sh            # Slate
./install.sh fog        # Fog; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a status line along the bottom: music controls on the left, your apps in the middle, the tray and the time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, music controls, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a 3px grey frame, a slim title and three coloured dot buttons.
- **Panel and popups:** square panels with thick grey borders. The focused app gets a green underline.
- **Units widget:** a checklist of common services and whether they are running: `[x]` running, `[ ]` stopped, `[!]` failed. Only services your system has are shown, checked every ten minutes. Underneath are htop-style bars for the first four cores and memory.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** (a soft pastel set) and a starting-services splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Fog `#dce0e3`, Slate `#1f282e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Fira Mono (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
