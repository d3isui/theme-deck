# Revenge, a Plasma 6 theme

A late-2000s fighter's HUD painted with a sumi brush, as a desktop: glossy orange-to-red lifebars in polished silver frames, a red K.O. badge over the timer, sweeping ink strokes and splatters, round revenge gauges in green and pink and segmented blue super bars. **Ink** is dark and **Rice** light. Inspired by classic fighting-game HUDs, but no logos, names, fighters or stages, just the HUD vibe.

```sh
./install.sh             # Ink
./install.sh rice        # Rice; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an ink-black title bar with a glossy orange-red lifebar along its bottom edge, a pale brush stroke and a green revenge ring by the title. Buttons are gold-rimmed medallions (red to close, orange and blue for the rest).
- **Panel and popups:** Popups have a glossy silver-rimmed lifebar across the top, segmented blue super bars along the bottom and a brush stroke in the corner. The active app gets a red wash with a glossy orange underline.
- **K.O. widget:** processor and memory lifebars either side of a red K.O. badge holding the clock, each name on a red brush stroke with a load grade under it, the day in brush lettering, and round revenge gauges with segmented super bars for graphics load and video memory used / total that shout SUPER! when full.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the rematch is on" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Ink `#1a1818`, Rice `#ddd5c2`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Caveat Brush (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
