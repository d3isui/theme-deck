# Formwork, a Plasma 6 theme

Board-formed concrete, tie holes in a grid, and a single slit of light.
**Noon** is light and **Dusk** dark, with the slit glowing gold.

```sh
./install.sh            # Noon
./install.sh dusk       # Dusk; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a concrete beam along the bottom with a slit of light along its top edge: the launcher and your apps on the left, the tray and a 24-hour clock on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a square concrete slab with a tie hole at each end of the title and a board seam underneath. The buttons are recessed holes that fill with light on hover (close has a warm glint at the bottom of its well).
- **Panel and popups:** square concrete cards with a tie hole in each corner. The focused app is marked by a slit of light.
- **Light widget:** a concrete panel whose tie holes are your processor cores, each filling with light as that core works. A slit of light crosses the panel through the day, from morning on the left to night on the right. Below are the time, the load and the uptime.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Noon `#c7c5bf`, Dusk `#292927`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Space Grotesk (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
