# Bauhaus, a Plasma 6 theme

Primary red, yellow and blue, heavy black rules, and a geometric poster for a
desktop. **Paper** is light and **Charcoal** dark.

```sh
./install.sh            # Paper
./install.sh charcoal   # Charcoal; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: one bold strip floating at the top centre with the launcher, your apps, the tray and the time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a 3px black frame with a heavy rule under the title. A red circle, a yellow square and a blue triangle sit at the left of the title bar. The buttons are shapes too: a yellow triangle minimises, a blue square maximises and a red circle closes.
- **Panel and popups:** heavy rules with a red square in one corner and a blue triangle in the other. The focused app gets a red bar.
- **Composition widget:** the time set large in a geometric face, plus a circle, a square and a triangle standing on a baseline. They grow with processor, memory and disk use.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a lower-case splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Paper `#f0ebde`, Charcoal `#1e1d1c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Jost (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
