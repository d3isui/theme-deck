# Liquid, a Plasma 6 theme

Atmospheric liquid drum & bass: water light, rain on glass, rolling waves.
**Midnight** is the dark version and **Dawn** the light one.

```sh
./install.sh          # Midnight
./install.sh dawn     # Dawn; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```
Options: `--style 1|2 --no-widgets --no-konsole --no-background`.

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: one floating pill at the bottom centre holding the launcher, your apps, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a rounded frame with a soft accent edge and a long soft shadow. A thin ripple fades along the title bar of the active window. The buttons are glossy droplets (amber, aqua, rose) that show their symbol when you hover. On inactive windows they shrink to faint rings.
- **Panel:** a floating rounded glass pill with blur. Open apps get a glowing indicator pill: aqua for the focused app, amber when one needs attention.
- **Now Playing widget:** works with any MPRIS player (Spotify, Firefox, Elisa, mpv…) through `playerctl` if you have it, or plain D-Bus if not. Three layered waves roll while music plays and settle when it stops. It has a progress pill and previous / play-pause / next buttons.
- **Graphics card:** The Now Playing widget adds a quiet line under the music with graphics load and video memory used / total. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** (ocean and mist) and a ripple splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Dawn `#f3e7da`, Midnight `#0e3a4b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** Syncopate (Apache License 2.0, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
