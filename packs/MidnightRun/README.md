# Midnight Run, a Plasma 6 theme

After-school space-ship broadcasts: a bridge HUD in phosphor green, cyan
scan lines and orange alerts. **Midnight** is dark and **Daybreak** light.

```sh
./install.sh            # Midnight
./install.sh daybreak   # Daybreak; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a bridge strip across the top: apps on the left, the clock dead centre, CPU and memory graphs and the tray on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, live graphs, the tray and the clock in the middle) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** rounded double-line frames with a green glow. A segmented "ticker" sits in the title bar, with a cyan scan line under it. The buttons are capsules, and close is orange.
- **Panel:** a floating console with corner bolts. Open apps get glowing capsules: green for the focused app, orange when one needs attention.
- **Bridge Console widget:**
  - a radar with one blip per CPU core, which moves outward as that core works harder;
  - gauges for REACTOR (CPU), SHIELDS (free memory), HULL TEMP and WEAPONS (GPU);
  - COMMS for network traffic and MISSION TIME for uptime.

  It shows "ALL SYSTEMS GO", or a blinking warning when something runs hot.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an ENGAGING splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Daybreak `#a3bada`, Midnight `#060b18`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** Orbitron (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
