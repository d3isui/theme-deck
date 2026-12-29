# Ransom, a Plasma 6 theme

A stylish heist: red, black and white, jagged shards, gold glints and a note made of cut-out letters. **Crimson** is dark (black with red shards) and **Card** light (white stock, black ink, red slashes). No logos or names, just the vibe.

```sh
./install.sh             # Crimson
./install.sh card        # Card; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top with named windows and a row of red shards along its edge: the launcher, your windows, the tray and the date and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** two cut corners, a red burst with a white glint by the title and a red rule under it. Buttons are crooked shard outlines that turn red when you point at them.
- **Panel and popups:** Bars and popups have two cut corners, a row of red shards along the bottom and a gold glint in the corner. The active window gets a red tile.
- **Ransom Note widget:** the time, the day and your readings (processor, memory, graphics load and video memory used / total) spelled out in letters cut from different magazines, each on its own scrap and a little crooked. They reshuffle every minute.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "taking your heart" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Crimson `#0e0c0c`, Card `#d8001c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Anton (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
