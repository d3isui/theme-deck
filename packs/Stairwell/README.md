# Stairwell, a Plasma 6 theme

A film poster about a house on two levels as a desktop: a glass-and-concrete home on a clipped lawn, black censor bars, wide classical capitals and a staircase that only goes down. **Garden** is light and **Basement** dark (the half-buried flat below). No logos, names or faces, just the vibe.

```sh
./install.sh             # Garden
./install.sh basement    # Basement; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black censor bar by the centred title, a glass-tinted line and a little stair at the right. Buttons are flat stepping stones that get a black bar laid across when you point at them.
- **Panel and popups:** Bars and popups have concrete hairline edges, a glass line, a censor bar in the top-left corner and a stair stepping down at the bottom-right. The active app gets a black bar along its edge (a warm bulb in Basement).
- **Stairs widget:** the time up on the lawn in wide capitals with a black bar across its brow, then processor, memory, graphics load, video memory used / total and disk, each a concrete step lower, its tread filling with the load.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "mind the steps" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Garden `#5a8c44`, Basement `#1c211c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Marcellus (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
