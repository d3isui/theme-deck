# Breakcore, a Plasma 6 theme

A high-octane soundtrack sleeve as a desktop: plum and bone white, red warning stickers, sharp blackletter, crosshair marks, barcodes and tick strips. **Plum** is dark and **Static** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Plum
./install.sh static      # Static; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with labelled apps: the launcher, a media player, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a red warning sticker with a barcode by the blackletter title, over a tick strip and a red rule. Buttons are crosshairs that turn red when you point at them.
- **Panel and popups:** Popups carry a tick strip along the top, a warning sticker in the corner and a crosshair at the bottom-right. The active app gets a red sticker strip.
- **Tracklist widget:** the back of the sleeve: the time in blackletter beside a warning sticker, a tempo (BPM) that climbs with the processor, and side A's tracks (processor, memory, graphics load, video memory used / total and disk), each with a waveform as loud as its value.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "high octane, turn it up" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Plum `#1e0f1e`, Static `#8a4a8a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Pirata One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
