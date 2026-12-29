# Hilltop, a Plasma 6 theme

A sunny sixteen-bit island of round green hills, dotted paths between levels, berry bushes and puffy clouds, as a desktop, with chunky outlined sprites on a sky-blue backdrop. **Island** is light (the default) and **Starlight** dark, the same island at night.

```sh
./install.sh             # Island
./install.sh starlight   # Starlight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sky-blue title band standing on a strip of grassy ground, the title in puffy DynaPuff. Buttons are berries with a leaf, outlined like sprites: blue minimises, pink maximises and red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A little puffy cloud floats at the top right of popups; the bar has grass and dirt along its top. The active app gets a sunny wash and a grass mark.
- **Map widget:** an island map: round hills and drifting clouds, a dotted path whose five level dots light up as the processor climbs, a little marker bouncing along it, a chunky clock, and sprite counters for memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a new island" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Island `#6ebefa`, Starlight `#182044`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** DynaPuff (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
