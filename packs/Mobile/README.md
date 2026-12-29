# Mobile, a Plasma 6 theme

A kinetic sculpture in a white gallery: steel wire, and discs and petals of sheet
metal in red, black, yellow and blue, balancing. **Gallery** is light and
**Nocturne** dark, the same piece under a spotlight after hours.

```sh
./install.sh            # Gallery
./install.sh nocturne   # Nocturne; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: one short bar hanging from the middle of the top edge, with the launcher, your apps, the tray and the date and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a square gallery card with a hairline frame. The buttons hang from little wires (a red disc for close, a black petal for maximise, a yellow half-disc for minimise) and swing on hover.
- **Panel and popups:** hairline cards. The focused app gets a balanced arm: a wire with a red weight at one end and a counterweight at the other.
- **Balance widget:** a mobile weighed by your machine. The red disc is the processor; the arm on the right carries memory (the petal) and disk (the yellow disc). The shapes grow with load, the arms tip toward the heavier side, and the whole thing sways slowly. It has a museum label underneath.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Gallery `#f3f1ec`, Nocturne `#2d2c2c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Syne (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
