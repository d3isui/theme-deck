# Tagteam, a Plasma 6 theme

A three-on-three crossover fighter's HUD, as a desktop: fat slanted lifebars glowing from cyan to yellow to orange, thin blue partner bars tucked underneath, a big red-and-silver X emblem over the timer and hexagonal LEVEL badges beside the hyper meters. **Versus** is dark and **Snowfield** light. Inspired by classic fighting-game HUDs, but no logos, names, fighters or stages, just the HUD vibe.

```sh
./install.sh             # Versus
./install.sh snowfield   # Snowfield; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a navy title bar with a fat yellow lifebar and a blue partner bar along its bottom edge and a red-and-silver X by the title. Buttons are hexagons (red to close, yellow and cyan for the rest).
- **Panel and popups:** Popups have a yellow lifebar with a blue partner bar across the top, a purple corner cut, a blue hyper meter along the bottom and a LEVEL hexagon in the corner. The active app gets a cyan-rimmed slot with a yellow bar under it.
- **Versus widget:** processor and memory lead in fat glowing lifebars with blue partner bars for graphics load and video memory used / total, the clock under a big red-and-silver X, the core count, load, uptime and temperature either side, and hyper meters with LEVEL hexagons that count up with the load.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "pick your three" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Versus `#141a34`, Snowfield `#c6d4ea`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Squada One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
