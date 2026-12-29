# Remembrance, a Plasma 6 theme

A businessman who spent his fortune saving the lives of the people on his list, as a quiet desktop: stark black and white, typewritten names on thin paper, one small red accent and memorial candles. Deliberately restrained. **Ash** is light (the default) and **Candle** dark.

```sh
./install.sh             # Ash
./install.sh candle      # Candle; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a grey title band over a single typewritten dashed rule, the title in Libre Caslon Text. Buttons are plain typewriter keys, and the close is the one red key. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups are left plain. The bar has a thin grey rule along its top, and the active app gets a grey wash and a small red mark.
- **Candles widget:** a sheet of thin typewriter paper with the date, the time and the readings typed in a column — processor, memory, graphics load, video memory used / total (disk and swap if there's no graphics card), load and uptime — a single short red thread across it, and a row of memorial candles burning softly below. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a quiet, wordless splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Ash `#9c9c98`, Candle `#121212`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Libre Caslon Text (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
