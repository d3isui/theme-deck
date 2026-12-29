# Tidepool, a Plasma 6 theme

Warm retro colours with teal and dusty pink (in the spirit of the gruvbox
palette), soft round-cornered windows and a calm desktop-style layout.
**Hard** is dark and **Soft** light.

```sh
./install.sh            # Hard
./install.sh soft       # Soft; run either again to switch
./install.sh --style 1   # one all-in-one bar instead of menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar: a top bar with the launcher, desktops and your apps on the left, the date and time in the middle, and CPU, memory and network graphs with the tray on the right. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, desktops, live graphs, the tray and the clock in the middle) and an app dock floating at the bottom centre that hides until you reach for it. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** soft rounded windows with a tinted title band, a centred bold title, and round grey buttons.
- **Panel and popups:** soft cards with gentle shadows. Open apps get a dot under them, teal for the focused one.
- **Pulse widget:** a terminal-monitor panel. Boxes drawn with hairlines carry their titles set into the top border. The cpu box has a bar per core and the temperature, the mem box memory, swap and disk, and the net box download, upload and uptime.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a soft splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Soft `#fbf1c7`, Hard `#1d2021`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cantarell (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
