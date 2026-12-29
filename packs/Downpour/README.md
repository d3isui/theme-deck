# Downpour, a Plasma 6 theme

A patient man, a prison of grey stone and twenty years of rain, and a quiet plan behind a poster on the cell wall that ends on a sunlit beach, as a desktop: slate stone and wet iron, storm blue, chalk, and the warm blue and sand of the shore. **Storm** is dark (the default) and **Pacific** light.

```sh
./install.sh             # Storm
./install.sh pacific     # Pacific; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a storm-dark title band over two courses of stone blocks, the title in Crimson Pro. Buttons are domed iron bolts; the close bolt is rusted. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Streaks of rain slant down the top-right of popups; the bar has a stone line with a thin sea-blue one under it. The active app gets a sea-blue wash and mark.
- **Cell widget:** a stone cell wall: a barred window with rain slanting past, a beach poster whose curled corner shows a tunnel that grows deeper through the day, chalked time and readings — processor, memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and load — and tally marks for each hour of uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one wall at a time" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Storm `#1c2228`, Pacific `#7ab8d8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Crimson Pro (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
