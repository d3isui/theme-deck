# Double Take, a Plasma 6 theme

A comic printed slightly off-register: flat cyan, black ink lines, and a hot-pink second pass that landed 3 px off, with halftone dots in the corners. **Cyan** is light (cyan paper, black ink) and **Ink** dark (a black page with cyan lines). No logos or names, just the vibe.

```sh
./install.sh             # Cyan
./install.sh ink         # Ink; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with named windows: the launcher, your windows, the tray and the date and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a flat title band over a doubled ink-and-pink rule, with halftone dots on the left. Buttons are square ink boxes with a pink copy printed just off; they fill in when you point at them.
- **Panel and popups:** Square comic panels: an ink outline with a hot-pink outline 3 px down and right of it. Popups have a halftone wedge in the corner. The active window gets its own misprinted box.
- **Now widget:** the time printed big in two passes that didn't quite line up, the day, a bar of how much of today has gone, and what the machine is up to.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "registering" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Cyan `#40e0dc`, Ink `#121214`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bungee (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
