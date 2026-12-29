# Graphite, a Plasma 6 theme

Monochrome tiles: thin rounded hairline frames, blocky digits and a bar
visualizer. **Carbon** is dark and **Chalk** light.

```sh
./install.sh            # Carbon
./install.sh chalk      # Chalk; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a thin floating strip across the top: numbered desktops and your apps on the left, the date and time in the middle, the tray on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, desktops, the tray and the clock in the middle) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** hairline tiles with rounded corners and small square buttons.
- **Panel and popups:** the same hairline tiles, all in shades of one grey.
- **Pixel Clock widget:** the time in blocky digits, with a bar for every processor core underneath, like an audio visualiser. Memory use and uptime sit at the foot.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** (muted, nearly monochrome) and a block splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Chalk `#e6e6e4`, Carbon `#151515`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Silkscreen (SIL Open Font License, included in `fonts/`) for the clock. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
