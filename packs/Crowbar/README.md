# Crowbar, a Plasma 6 theme

An occupied Eastern European city under an alien regime, as a desktop: blue-grey concrete and slate, the cold blue of the occupiers, and a scientist's suit HUD in warm amber on dark glass, its power draining a segment at a time. **Curfew** is dark (the default) and **Concrete** light.

```sh
./install.sh             # Curfew
./install.sh concrete    # Concrete; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, processor and memory graphs, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a concrete title band with a row of amber power segments on dark glass along its foot, the title in Tomorrow. Buttons are rounded HUD boxes of dark glass with amber marks; close turns red when you point at it. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have amber power segments along their foot, and so does the top of the bar, which also carries processor and memory graphs. The active app gets an amber wash and mark.
- **Suit widget:** a suit HUD in amber on dark glass: a box for the time, the date and the uptime, four boxes with big digits and segmented bars for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and an auxiliary power bar that drains a segment at a time and recharges. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "suit online" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Curfew `#1d2a33`, Concrete `#53626b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Tomorrow (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
