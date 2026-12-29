# Polygon 94, a Plasma 6 theme

Inspired by the original grey 32-bit console. **BIOS** (dark) is the
memory-card screen, and **Grey** (light) is the plastic shell.

```sh
./install.sh          # BIOS
./install.sh grey     # Grey; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```
Options: `--style 1|2 --no-widgets --no-konsole --no-background`.

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a chunky full-width bar along the bottom with a **START** button and named window buttons. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** pixel bevels, a Bayer-dithered title bar (the console's dithering), and a hard dithered drop shadow. The Grey version adds ridge lines like the lid's. The buttons are pixel-art shapes: close ✕, maximize □, minimize △, keep-above ○. They become raised or sunken bevel buttons when you hover or press them.
- **Taskbar:** a bevelled bar. The focused app gets a sunken button with a green power LED in its corner, and an app that needs attention gets an orange LED.
- **Memory Card widget:** RAM and disk as two 15-block memory cards, with free blocks counted like save slots, uptime shown as PLAY TIME, and a CPU bar.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "checking memory card" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Grey `#c9cad2`, BIOS `#111339`). Pick any wallpaper you like afterwards; nothing depends on it.

Scaling: the pixel art is sharpest at 100 % or 200 %.

**Clock font:** Chakra Petch (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
