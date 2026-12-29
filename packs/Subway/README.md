# Subway, a Plasma 6 theme

The city underground: white subway tile with mosaic trim, black station signs with a white pinstripe, and coloured route bullets. **Tile** is light and **Tunnel** dark.

```sh
./install.sh             # Tile
./install.sh tunnel      # Tunnel; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a station sign across the top: the launcher and your apps on the left, the tray and the date and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** Tile has a title bar of running-bond tiles with a mosaic trim underneath. Tunnel has a black station sign with a white pinstripe. The buttons are route bullets (red close, green maximise, yellow minimise) with their symbol always showing, and they get a ring on hover.
- **Panel and popups:** Tile bars carry a two-row mosaic trim, and Tunnel bars a white pinstripe. The focused app gets a line-coloured bar underneath.
- **Arrivals widget:** a black platform board with route bullets: C for processor, M for memory, D for disk, N for network, T for temperature and U for uptime. The status line at the foot reads "Good service on all lines.", or names the lines with delays when something is busy.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "stand clear of the closing doors" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Tile `#ebe9e1`, Tunnel `#141414`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Public Sans (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
