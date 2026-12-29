# Undertow, a Plasma 6 theme

Aqua ink pouring through black water: slashed corners, sharp white type, a red armband stripe and a clock that watches the moon and the hour after midnight. **Tide** is dark (black water) and **Shallows** light (bright aqua). No logos or names, just the vibe.

```sh
./install.sh             # Tide
./install.sh shallows    # Shallows; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with named windows: the launcher, your windows, the tray and the date and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an aqua slash with a red band beside the title and an aqua rule under it. Buttons are slanted outlines that fill in when you point at them; close is red.
- **Panel and popups:** Bars and popups have two corners cut on a slant, a thin aqua edge and a short red armband stripe in the corner. The active window gets an aqua bar with slanted ends.
- **Tide Clock widget:** tonight's moon (worked out from the date) and its phase, the time and date, a red banner during the hour after midnight, and slanted bars for processor, memory, graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the hour after midnight" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Tide `#060a18`, Shallows `#2abef5`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Oxanium (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
