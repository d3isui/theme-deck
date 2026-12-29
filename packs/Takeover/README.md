# Takeover, a Plasma 6 theme

A cartoon alien's secret base under a suburban house, as a desktop: black and violet gloom, hot magenta with a toxic-green outline glow, bolted lavender tech, antennas with glowing tips and tubes of fizzing purple goo. **Hive** is dark and **Disguise** light (the pastel cover story upstairs). No logos, names or characters, just the vibe.

```sh
./install.sh             # Hive
./install.sh disguise    # Disguise; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** two antennas with glowing magenta tips by the title over toxic-green and magenta rules. Buttons are glossy lenses in lavender sockets that glow when you point at them.
- **Panel and popups:** Bars and popups have thick lavender frames with a toxic-green inner glow and faint magenta circuit traces; popups are bolted at the corners. The active app glows magenta with a green rim.
- **Scanner widget:** the time in glitchy magenta over an alien lab monitor whose beam sweeps across readings for processor, memory, graphics load and video memory used / total, with a tube of fizzing goo that fills with memory.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the invasion is loading" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Hive `#120a18`, Disguise `#b8a6d8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rubik Glitch (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
