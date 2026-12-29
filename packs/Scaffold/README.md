# Scaffold, a Plasma 6 theme

A famous director with nothing left to say, hiding from everyone and his own half-built spaceship set, until his whole life joins hands in a circus parade, as a desktop: crisp black and white, white linen in hard sunlight, the steel lattice of a launch tower and a ringmaster's drum. **Piazza** is light (the default) and **Circo** dark.

```sh
./install.sh             # Piazza
./install.sh circo       # Circo; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a white title band over the steel lattice of a launch tower, the title in DM Serif Display. Buttons are circus drums; the close drum is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups are left plain. The bar has two thin steel rails along its top, and the active app gets a grey wash and a red mark.
- **Ring widget:** a black-and-white finale: a launch-tower scaffold with five pennants hoisted on its guy-wires as high as processor, memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and load, and a circus ring where figures in white walk round hand in hand, the busy cores in black, led by a drummer. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "everyone, join hands" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Piazza `#d8d8d4`, Circo `#121212`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** DM Serif Display (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
