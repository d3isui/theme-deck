# Thornwork, a Plasma 6 theme

A heavy-metal anime fighter's HUD, as a desktop: black gothic filigree of hooked thorns and spikes, thin pale-salmon lifebars, electric-blue tension gauges, a spiked black medallion holding the timer and gold blackletter call-outs. **Requiem** is dark and **Parchment** light. Inspired by classic fighting-game HUDs, but no logos, names, fighters or stages, just the HUD vibe.

```sh
./install.sh             # Requiem
./install.sh parchment   # Parchment; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title bar with a centred blackletter title, hooked thorns and a gold spark by the edge, and salmon and blue lines along the bottom. Buttons are spiked stars (red to close, gold and blue for the rest).
- **Panel and popups:** Popups have a row of thorns over a salmon line across the top, hooked thorns in both top corners and a blue tension line along the bottom. The active app gets a salmon wash with a blue line under it.
- **Tension widget:** a spiked black medallion holding the clock in blackletter, thin salmon lifebars for processor and memory under rows of thorns, blue tension gauges for graphics load and video memory used / total, and a gold blackletter call-out (Stillness, Footsies, Pressure, Overdrive) that rises with the load.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the duel begins" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Requiem `#141214`, Parchment `#d8d0c4`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** UnifrakturCook (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
