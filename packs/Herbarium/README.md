# Herbarium, a Plasma 6 theme

Pressed-specimen plates: sepia ink on aged paper by day, pale sage lines in a
moonlit greenhouse by night. **Pressed** is light and **Greenhouse** dark.

```sh
./install.sh              # Pressed
./install.sh greenhouse   # Greenhouse; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a specimen ribbon floating at the bottom centre, holding the launcher, your apps, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a specimen label with a ruled edge and a fern sprig in the corner of the title bar. The buttons are seed pods; close fills rust and the others fill leaf-green when you point at them.
- **Panel and popups:** ruled labels with translucent mounting tape across the top corners.
- **Specimen Label widget:** a museum label for your machine, with its host and system as a Latin name. It lists Vigour (CPU), Reserves (memory), Root system (disk), Habitat and time in growth. A pressed sprig beside it wilts and turns from green to rust as the processor works harder.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "specimens of the season" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Pressed `#e0d4b5`, Greenhouse `#2f4137`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** IM FELL English (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
