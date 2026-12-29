# Furlough, a Plasma 6 theme

A late-90s war picture told quietly, as a desktop: a desaturated grey-green summer of 1944, hedgerows and orchards, a squad walking a long road inland with a folded letter and one name to find. Nothing violent, just the colours and the long walk. **Overcast** is light (the default) and **Dusk** dark.

```sh
./install.sh             # Overcast
./install.sh dusk        # Dusk; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a bleached khaki title band with a dashed route line along its foot and a small waypoint every 24 px, the title in Barlow Condensed. Buttons are olive canvas patches with a stencilled mark; the close patch is a faded red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small compass mark sits at the top-right of popups; the bar has an olive line along its top. The active app gets an olive wash and mark.
- **Field widget:** a field desk: a folded map with a dashed route walking inland whose marker moves along it through the day, a brass compass whose needle settles slowly, a typed card with the time and date, and four canvas-strapped dial gauges for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the long road home" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Overcast `#d8d6c8`, Dusk `#22241c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Barlow Condensed (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
