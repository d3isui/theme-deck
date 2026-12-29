# Ready, a Plasma 6 theme

An 8-bit home computer sitting at the READY prompt. **Classic** is dark: the
blue screen, light-blue border and raster bars. **Breadbin** is light: beige
plastic, vent slots and brown keycaps. No brand names, just the vibe.

```sh
./install.sh            # Classic
./install.sh breadbin   # Breadbin; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a full-width bar across the top like the screen border: the launcher, labelled apps, numbered desktops, the tray and a 24-hour clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, desktops, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a thick screen-border frame with square corners. Classic has raster bars beside the title and solid character-block buttons that invert on hover (close goes red). Breadbin has moulded vent slots and brown keycap buttons.
- **Panel and popups:** square, with a thick border edge facing the screen.
- **READY. widget:** a 40-column BASIC screen. It shows your real RAM and free bytes, then LISTs a program that is your system (`10 CPU=37:MEM=46:DSK=33`, load, uptime, network), PRINTs the time, and blinks its cursor.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** (an 8-bit palette) and a LOADING splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Classic `#443495`, Breadbin `#d7ccb4`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sixtyfour (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. They use its solid style. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
