# Critical, a Plasma 6 theme

A giant robot seen through a command-centre HUD, as a desktop: a black screen ruled with orange-red technical wireframe, corner brackets, tick scales, hexagon gauges, hazard triangles and stray purple and green readouts. **Alert** is dark and **Readout** light. Inspired by a classic giant-robot look, but no logos, organisation marks, names or characters, just the vibe.

```sh
./install.sh             # Alert
./install.sh readout     # Readout; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a hexagon gauge and a hazard triangle by the title over a tick scale and an orange rule. Buttons are hexagons (green and purple) and a hazard triangle to close.
- **Panel and popups:** Bars and popups carry tick scales; popups have HUD corner brackets, a purple side rule and a hazard triangle. The active app is bracketed in HUD orange.
- **HUD Readout widget:** corner brackets, the time in monospaced orange, a cluster of hexagon gauges that fill for processor, memory, graphics load and video memory used / total, a live trace of the processor, and a banner that flashes "load critical" when anything passes 85%.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "systems coming online" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Alert `#0a080a`, Readout `#2a1e1c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Share Tech Mono (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
