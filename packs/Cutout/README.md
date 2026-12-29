# Cutout, a Plasma 6 theme

Shapes cut from painted paper with scissors (seaweed fronds, stars and blobs)
in cobalt, coral, lemon and green, pinned on white. **Gouache** is light and
**Lagoon** dark: white and coral shapes on ultramarine.

```sh
./install.sh            # Gouache
./install.sh lagoon     # Lagoon; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a paper strip floating at the bottom centre, with the launcher, your apps, the tray and the time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a paper card with a little cut frond reaching into the title. The buttons are cut-paper blobs (coral close, cobalt maximise, lemon minimise).
- **Panel and popups:** paper cards with soft shadows. Your apps sit on coloured paper tiles: cobalt for the focused one, lemon on hover, coral when one needs attention.
- **Jazz widget:** the time in big cut-paper numerals, and three cut shapes that grow with your processor (a frond), memory (a star) and disk (a blob).
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Gouache `#f7f4eb`, Lagoon `#13235f`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Fraunces (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
