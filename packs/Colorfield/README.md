# Colorfield, a Plasma 6 theme

Big soft-edged rectangles of colour that seem to breathe. **Saffron** is light,
yellow and orange on a red ground. **Chapel** is dark, maroon and near-black.

```sh
./install.sh            # Saffron
./install.sh chapel     # Chapel; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: one soft rectangle floating low on the left, with a window list, the tray and the time; its edges glow like paint bleeding into the ground. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** the title sits on a feathered band of colour, and the buttons are soft squares that show their symbol on hover. There are no outlines.
- **Panel and popups:** cards with a coloured glow at their edges.
- **Number widget:** a small colour-field painting of your machine. Three soft bands (processor, memory, disk) grow and warm with load. The catalogue label underneath reads "No. 37" if your processor is at 37%.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Saffron `#e57c34`, Chapel `#41131b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bodoni Moda (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
