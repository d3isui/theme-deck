# Wheatfield, a Plasma 6 theme

A 2000 sword-and-sandal epic, as a desktop: a hand brushing through a golden wheat field at dusk, a provincial arena of sand, then marble, purple and gold in a great amphitheatre and a dream of going home. **Harvest** is light (the default) and **Arena** dark — torchlight and imperial red.

```sh
./install.sh             # Harvest
./install.sh arena       # Arena; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a wheat-gold title band with ears of wheat standing along its foot, the title in Cardo. Buttons are bronze coins with laurel dots; the close coin is struck in imperial red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small laurel sprig sits at the top-right of popups; the bar has bronze and imperial red along its top. The active app gets a wheat wash and a red mark.
- **Field widget:** a wheat field at dusk swaying in slow waves with a gust passing through now and then, a distant arcade of stone arches, four marble columns gilded up to processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a stone tablet with the time, the hour in Roman numerals, the date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the long way back to the fields" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Harvest `#eee2c8`, Arena `#20140f`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cardo (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
