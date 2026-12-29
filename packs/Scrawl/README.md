# Scrawl, a Plasma 6 theme

A mid-90s rain-soaked detective thriller, as a desktop: a grimy city where it never stops raining, desk lamps in a squad room, notebooks filled in tiny handwriting and a title sequence of scratched film and jittering type. **Casefile** is dark (the default) and **Notebook** light — yellowed ruled paper and blue-black ink.

```sh
./install.sh             # Casefile
./install.sh notebook    # Notebook; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a grime-dark title band with a struck-through tally of four scratched along its foot every 24 px, the title in Caveat. Buttons are pushpins pressed into a board; the close pin is rust red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A couple of scratched strokes mark the top-right of popups; the bar has a thin scratched double line. The active app gets a faint wash and a lamp-gold mark.
- **Notebook widget:** rain running down a window over a dark city, a desk lamp's glow, and an open ruled notebook where everything is handwritten: the time, the date, and a line each for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with tally marks struck through in fives. The writing jitters faintly now and then. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "it is still raining" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Casefile `#1a1b16`, Notebook `#ece2c4`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Caveat (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
