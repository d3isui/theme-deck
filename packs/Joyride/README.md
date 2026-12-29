# Joyride, a Plasma 6 theme

A cartoon band's dune buggy: woodland camo, chunky ink outlines, red spray paint and tail lights. **Spray** is light (white paper, a camo stripe and a red tag) and **Camo** dark (the whole bar painted in olive camo). No logos or names, just the vibe.

```sh
./install.sh             # Spray
./install.sh camo        # Camo; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: music controls on the left, your apps centred, the tray and the day and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, music controls, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a camo stripe across the top of every window over a thick ink rule, and a star badge on the left. Buttons are round red tail lights with a glint; their symbol shows when you point at them.
- **Panel and popups:** Spray bars are white with a thick ink outline and a camo stripe along the bottom edge; Camo bars are camo all over inside an ink bezel. Popups get a camo stripe and a little red spray splat in the corner. The active app gets a red spray underline.
- **Dash widget:** a buggy's dashboard: processor load on the speedo, free memory in the fuel tank, uptime on the odometer, and tail lights that come on as the machine works harder.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "warming up the engine" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Spray `#f1f2ea`, Camo `#233320`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Permanent Marker (Apache License 2.0, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
