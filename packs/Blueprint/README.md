# Blueprint, a Plasma 6 theme

Drafting vellum and cyanotype: double-ruled frames, registration ticks and
graph paper. **Cyanotype** is dark and **Vellum** light.

```sh
./install.sh            # Cyanotype
./install.sh vellum     # Vellum; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: the drawing's title block, in the bottom-right corner, with your apps, the tray and the date. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a drafted title strip with a double rule under it and a title-block cell holding a centring mark. The buttons are circled symbols; close fills red-pencil when you point at it. Window titles are set in an architect's hand.
- **Panel and popups:** double-ruled frames whose corner ticks overshoot, like a drafted border. Widgets sit on graph paper.
- **Schematic widget:** your machine as a general-arrangement drawing. It shows four parts (processor, memory, storage, graphics), each with a dimension-line gauge. A title block underneath holds the host, kernel, time in service and network rate.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a SHEET 1 OF 1 splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Vellum `#e8eef1`, Cyanotype `#133562`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Architects Daughter (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
