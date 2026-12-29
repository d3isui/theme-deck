# Timeline, a Plasma 6 theme

The feel of a social feed: pure black or white, a single bright blue, hairline
dividers and round icon buttons. **Lights Out** is dark and **Paper** light. No
logos or brand names, just the vibe.

```sh
./install.sh            # Lights Out
./install.sh paper      # Paper; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a tab bar along the bottom, like a phone app: the launcher on the left, your apps centred, the tray and the time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a hairline card with rounded top corners. The buttons are round icon buttons that light up on hover, and close turns pink.
- **Panel and popups:** flat black or white with hairline dividers, and a blue edge marking the focused app.
- **Trends widget:** a "What's happening" list where each line is a trending topic about your machine (processor, RAM, disk, bandwidth, uptime), each with a detail line underneath. It refreshes every two seconds.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Paper `#ffffff`, Lights Out `#000000`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Figtree (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
