# Wormhole, a Plasma 6 theme

A near-future voyage, as a desktop: dust storms over failing cornfields, a ring-shaped ship spinning in the dark, a black hole wearing a bright lensed ring of fire and a water world of mountain-high waves. **Endurance** is dark (the default) and **Dustbowl** light.

```sh
./install.sh             # Endurance
./install.sh dustbowl    # Dustbowl; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a near-black title band with a hairline along its foot and a tiny ringed dark world sitting on it every 24 px, the title in Sora. Buttons are dark spheres in a thin glowing ring; the close ring glows hotter. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small ringed dark world sits at the top-right of popups; the bar has a single amber hairline. The active app gets an amber wash and mark.
- **Horizon widget:** a black hole in a starfield with its accretion disk in front and a bright lensed arc over the top, its streaks turning faster as the processor works, a ring-shaped ship in orbit, and a crew readout with the time, the date and thin orbit arcs for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the long way home" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Endurance `#0c0c0d`, Dustbowl `#e4d6bc`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sora (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
