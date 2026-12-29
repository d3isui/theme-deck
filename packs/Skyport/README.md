# Skyport, a Plasma 6 theme

A retro-futurist airship terminal a thousand years on: a mustard sky, sepia hulls, copper rings on a crosshair, art-deco rules and rivets. **Amber** is light (noon haze over the docks) and **Dusk** dark (the hull lights at night). No logos or names, just the vibe.

```sh
./install.sh             # Amber
./install.sh dusk        # Dusk; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a sepia hull floating along the top with a copper seam: the launcher and your apps on the left, the tray and the full date and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a mustard title band (sepia at Dusk) with two copper rings on a crosshair on the left, and a copper rule under the title. Buttons are thin rings that fill in copper when you point at them.
- **Panel and popups:** Bars are hull-shaped with a copper seam along the top; popups and cards have a copper inner rule and rivets in their top corners.
- **Horizon widget:** two copper rings on a crosshair (the outer one fills with processor load, the inner with memory), the time in the middle, the date a thousand years on, and the next airship out (every twenty minutes, to somewhere far away).
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "now boarding" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Amber `#d9b24a`, Dusk `#3a2c18`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Limelight (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
