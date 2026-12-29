# Gelworks, a Plasma 6 theme

The forgotten fifties-and-seventies lower levels of a test facility, now overgrown, as a desktop: cream enamel, mustard and walnut, round sans signage, vines, and three experimental gels — bouncy blue, speedy orange and paintable white. **Vintage** is light (the default) and **Underground** dark. Starts as style 2.

```sh
./install.sh             # Vintage
./install.sh underground # Underground; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band over a mustard, orange and walnut stripe with curls of vine, the title in League Spartan. Buttons are glossy gel drops: blue minimises, orange maximises, white closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A vine trails in at the top-left of popups; the bar has the triple stripe along its top. The active app gets a mustard wash and an orange mark.
- **Vats widget:** a seventies lab panel: a sunburst sign with the time, and three rusty pipes dripping blue, orange and white gel into glass vats filled to the processor, memory and graphics load. A vine creeps in, and the walnut base lists video memory used / total (disk and swap if there's no graphics card), the load and the uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "science never stops" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Vintage `#d6a832`, Underground `#2a221c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** League Spartan (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
