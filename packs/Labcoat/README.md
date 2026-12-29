# Labcoat, a Plasma 6 theme

A boy genius's secret laboratory, as a desktop: icy blues, a crisp white lab coat, purple rubber gloves, a yellow plaque with green trim, chunky round-bezel monitors, floor tiles and test tubes of bright red liquid. **Lab** is light and **Night Shift** dark. No logos, names or characters, just the vibe.

```sh
./install.sh             # Lab
./install.sh nightshift  # Night Shift; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top, sized to fit and centred: the launcher, your apps, the tray and a long date with the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a yellow plaque and two test tubes by the title over yellow and green rules. Buttons are chunky console buttons in round bezels.
- **Panel and popups:** Bars and popups have round monitor-bezel edges; popups are tiled like a lab floor with test tubes in the corner. The active app sits on a yellow plaque with a glove-purple bar.
- **Experiment widget:** the time glowing green on a round-bezel monitor with the experiment number (the day of the year), and a rack of bubbling test tubes for processor, memory, graphics load, video memory used / total and disk.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "experiment in progress" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Lab `#c4e0f4`, Night Shift `#122034`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Freckle Face (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
