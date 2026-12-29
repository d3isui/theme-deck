# Mode 7, a Plasma 6 theme

The 16-bit console era: JRPG text-box windows, banded gradients, ABXY
colours and a Mode 7 floor. **Night** has the blue text boxes and
**Console** is the grey-and-lavender shell.

```sh
./install.sh           # Night
./install.sh console   # Console (light); run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a command window floating at the bottom centre: a **MENU** button, named window buttons, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** text-box frames (white border, pixel-rounded corners), a banded title gradient and a hard drop shadow. The buttons are ABXY discs: close is the red A, maximize the green Y, minimize the blue X. Each shows its symbol on hover.
- **Taskbar:** a text-box strip. The focused app gets the menu cursor ▶, open apps get a small bullet, and an app that needs attention shows a red "!".
- **Party Status widget:** your hardware as a party. Each part has a level (its load), a status ("OK", "BUSY", "WARM" or "HOT") and a bar. TIME is uptime and GIL is free disk space.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a NOW LOADING splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Console `#bab2e2`, Night `#1c2066`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** DotGothic16 (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
