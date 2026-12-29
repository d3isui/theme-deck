# Drive, a Plasma 6 theme

A modern fighter's HUD, as a desktop: thin slanted lifebars in hot crimson-pink and electric blue, a magenta timer, a row of slanted green drive segments, small down-arrow player markers and chrome lettering split into cyan and red like a glitching broadcast. **Stage** is dark and **Overcast** light. Inspired by classic fighting-game HUDs, but no logos, names, fighters or stages, just the HUD vibe.

```sh
./install.sh             # Stage
./install.sh overcast    # Overcast; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a navy HUD title bar with a thin pink lifebar split into cyan and red along its bottom edge, a pink player chip and a down-arrow marker. Buttons are slanted bars that split into cyan and red when you point at them.
- **Panel and popups:** Popups have a split pink line across the top, slanted green drive segments along the bottom, a player marker in one corner and pink and blue chips in the others. The active app gets a pink wash with a split underline.
- **Drive Gauge widget:** processor and memory fill slanted lifebars out from a magenta timer holding the clock, six slanted drive segments charge with graphics load and video memory used / total, the day is splashed across the middle in split chrome, and corner gauges carry the processor and graphics temperatures.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "ready" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Stage `#141626`, Overcast `#d4dae8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Saira ExtraCondensed (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
