# Ensemble, a Plasma 6 theme

A blockbuster team-up poster as a desktop: a whole cast stacked in a pyramid against violet cosmic dust, blue and magenta light beams slicing in, chrome italic lettering with a gold edge. **Cosmic** is dark and **Daybreak** light (lavender haze). No logos, names or faces, just the vibe.

```sh
./install.sh             # Cosmic
./install.sh daybreak    # Daybreak; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a slash of blue and magenta light by the title over a gold edge. Buttons are hexagons that fill and glow when you point at them.
- **Panel and popups:** Bars and popups are dusted with specks of light, with a beam glow inside the edge and light beams slicing across a corner. The active app is lit by a beam with a gold bar.
- **Roster widget:** the time headlines in italic chrome, then the cast in a pyramid of lit portrait rings (processor and memory, then graphics load, video memory used / total and disk), each rim filling with its reading.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "everyone assembling" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Cosmic `#1a1238`, Daybreak `#c8bcf0`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Russo One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
