# Bayside, a Plasma 6 theme

A desktop in the spirit of the classic Mac: a menu bar on top showing the
active app's menus, a dock, traffic-light buttons and big soft shadows.
**Light** and **Dark**.

```sh
./install.sh          # Light
./install.sh dark     # Dark; run either again to switch
./install.sh --no-layout   # just the look, keep your panels
./install.sh --style 1   # one all-in-one bar instead of menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar: one floating bar along the bottom with your apps centred and the date and time on the right. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre that slides out of the way of windows. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Window buttons move to the left in close, minimize, maximize order. Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a seamless title bar with the title centred, rounded top corners and a soft drop shadow. Traffic lights show their symbols when you hover.
- **Menu bar and dock:** translucent with blur. Running apps get a small dot under their icon.
- **Rings widget:** the time and date, plus rings for CPU, memory and disk.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** for both variants.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Light `#e6edf5`, Dark `#0a0c1a`). Pick any wallpaper you like afterwards; nothing depends on it.

The global menu works with KDE and Qt apps out of the box. GTK apps need `appmenu-gtk-module` installed.

**Clock font:** Inter (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
