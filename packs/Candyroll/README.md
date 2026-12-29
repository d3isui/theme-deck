# Candyroll, a Plasma 6 theme

Chalky pastel candy tablets wrapped in crimped cellophane. **Cellophane** is
light and **Grape** dark. No brand names, just the vibe.

```sh
./install.sh            # Cellophane
./install.sh grape      # Grape; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a short floating candy roll lying at the bottom centre, with crimped zig-zag wrapper ends, holding the launcher, your apps, the tray and the time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a soft rounded card with a little stack of tablets in the corner. The buttons are embossed pastel tablets (pink close, yellow minimise, mint maximise) that show their symbol on hover.
- **Panel and popups:** rounded cards with a pastel edge, and rounded highlights on the bar.
- **Candy Count widget:** a clock and three candy rolls of ten tablets each, for processor, memory and disk. The tablets still in the roll are the headroom you have left.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "unwrapping" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Cellophane `#faf6fa`, Grape `#342046`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Fredoka (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
