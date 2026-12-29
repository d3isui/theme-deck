# Rainbanner, a Plasma 6 theme

A 1950s black-and-white epic of a farming village that hires wandering swordsmen to defend its harvest, as a desktop: mud, thatch, rice paddies, tall cloth banners snapping on poles and a last battle in pouring rain. **Monsoon** is dark (the default) and **Harvest** light — rice-paper white, ink and one red seal.

```sh
./install.sh             # Monsoon
./install.sh harvest     # Harvest; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a charcoal title band with hard slanting rain brushed along its foot in dry ink, the title in Grenze. Buttons are square ink seals; the close seal is stamped red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small red seal is stamped at the top-right of popups; the bar has an ink line with red under it. The active app gets an ink wash and a red mark.
- **Village widget:** a black-and-white village of thatched roofs behind a palisade in lashing rain, and four tall cloth banners on poles — processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) — each inked down to its reading and rippling in the wind; the time is brushed large beside a red seal with the date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "hold the village till the rain stops" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Monsoon `#1c1c1b`, Harvest `#ebe6d8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Grenze (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
