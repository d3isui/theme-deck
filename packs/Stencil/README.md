# Stencil, a Plasma 6 theme

A spray-painted hangar wall on aged sepia stock: stencil type, chunky [ brackets ], grain, and the feel of a numbered track list. **Night** is dark (khaki on near-black) and **Kraft** light (ink on sepia card). No logos or names, just the vibe.

```sh
./install.sh             # Night
./install.sh kraft       # Kraft; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, numbered desktops, your named windows, the tray and a 24-hour date and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, numbered desktops, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sepia title band with a bracket and tally marks on the left and a double khaki rule under it. Buttons are stencil-cut squares (with the little bridges a stencil needs); close turns red when you point at it.
- **Panel and popups:** Bars and popups sit between chunky [ brackets ] on grainy stock. The active window gets its own small brackets and a bar along the edge.
- **Tracklist widget:** your machine as the back of a sleeve: the time in brackets and the day, then twelve numbered "tracks" (time, date, processor, memory, swap, disk, uptime, load, tasks, host, kernel, temperature), with the busiest one marked.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "spraying" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Night `#16140f`, Kraft `#c8ad7c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Saira Stencil One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
