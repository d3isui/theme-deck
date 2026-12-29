# Fortune, a Plasma 6 theme

A wisecracking treasure hunter chasing a lost city into the high mountains, as a desktop: sun-faded tan canvas and leather, an old explorer's map, strings of five-colour prayer flags and a glint of relic gold. **Expedition** is light (the default) and **Nightfall** dark, mountain night lit by a torch.

```sh
./install.sh             # Expedition
./install.sh nightfall   # Nightfall; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a canvas title band with a string of prayer flags along its foot, the title in Alegreya SC. Buttons are stitched leather tags; the close tag is stamped with a red seal. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small compass rose sits in the top-right corner of popups; the bar has a leather line along its top. The active app gets a gold wash and a torch-orange mark.
- **Map widget:** an explorer's map with snow peaks, a river and a lost city; a dashed red route marches from camp toward an X as far as the processor is busy, its dashes crawling forward, and a compass rose turns. A pinned note holds the time, and margin notes give memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "x marks the spot" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Expedition `#c8b088`, Nightfall `#1a2030`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Alegreya SC (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
