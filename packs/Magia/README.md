# Magia, a Plasma 6 theme

Magical-girl pastels with a darker labyrinth beneath. **Pastel** is light
and **Labyrinth** dark.

```sh
./install.sh             # Pastel
./install.sh labyrinth   # Labyrinth; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a floating lace ribbon along the bottom with your apps centred and the date and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Popups and panel:** scalloped lace edges with tiny eyelets.
- **Windows:** a ribbon bow in the corner, a frill of scallops under the title, and faceted gem buttons that sparkle when you hover.
- **Gem widget:** a brilliant-cut gem whose clarity is how much breathing room your system has. As CPU, memory or heat climb, dark swirls cloud it over. When the machine rests, it clears and sparkles.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a soft splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Pastel `#f6def1`, Labyrinth `#1d1312`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** Kiwi Maru (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
