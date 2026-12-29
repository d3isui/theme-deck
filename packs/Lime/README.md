# Lime, a Plasma 6 theme

A 2012 tiling-desktop screenshot: charcoal, lime borders, small terminal
type, curved hatching and a big grey clock. **Night** is dark and **Day** light.

```sh
./install.sh            # Night
./install.sh day        # Day; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a status line along the bottom: numbered desktops and named windows, then the tray and the date and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, desktops, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a 2px lime frame on the focused window (grey on others), a slim title and tiny square buttons.
- **Panel and popups:** square boxes with lime rules. The focused window is boxed in lime.
- **Conky Clock widget:** big grey digits and a small date, then conky-style lines with lime keys: CPU, memory, disk, network, uptime and load.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a startx splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Day `#e2e4dc`, Night `#242424`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** VT323 (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
