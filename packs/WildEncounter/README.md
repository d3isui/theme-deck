# Wild Encounter, a Plasma 6 theme

Handheld monster-catching RPG vibes: white double-border text boxes, round
buttons, pixel tall grass and a battle screen for your system. **Route** is light,
and **Field Guide** is dark, with a red handheld-encyclopedia header, a blue lens
and three little lights. No characters, logos or names, just the vibe.

```sh
./install.sh            # Route
./install.sh guide      # Field Guide; run either again to switch
./install.sh --style 1   # one all-in-one bar instead of menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar: a floating battle text box along the bottom: the launcher and your apps on the left, the tray and the time on the right. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a thin coloured frame with round dark buttons. Field Guide adds a tall red title band with the lens and lights.
- **Panel and popups:** battle text boxes with a thick outer line and a thin inner line.
- **Battle widget:** a wild "LOAD" appears, with an HP bar for processor headroom. Your machine's plate shows memory as HP and disk as an EXP bar, and below them a "What will you do?" box with FIGHT, ITEMS, PARTY and RUN.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Route `#60b858`, Field Guide `#183646`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Press Start 2P (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
