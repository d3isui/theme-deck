# Orrery, a Plasma 6 theme

The Orrery score, carried over to the desktop. **Day** is the White Cube
(Bone `#F2EFE8`, Ink `#141312`) and **Night** is the Dark Room (`#0F0E0D`,
`#EDE9E1`). Both use vermilion, cobalt, ochre and verdigris.

```sh
./install.sh          # Day
./install.sh night    # Night; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```
Options: `--style 1|2 --no-widgets --no-fonts --no-konsole --no-background`.

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a thin score line across the top: the date on the left, apps centred, the tray and launcher on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Type:** the installer fetches Instrument Serif and Instrument Sans from Google Fonts into `~/.local/share/fonts/orrery` if you don't have them. It sets **Instrument Serif** as the window-title font; uninstall puts your old one back. If the download fails, install them from the AUR or google/fonts, or use `--no-fonts`.
- **Windows:** a square card with an ink rule under the title and a soft museum shadow. The buttons are the score's shapes:
  - Close is the vermilion play dot. On inactive windows it becomes a hollow "muted" dot.
  - Maximize is a square that turns into an Albers plate (cobalt with an ochre centre) on hover.
  - Minimize is the level rule, which gets its cobalt hairline on hover.
  - "On all desktops" is the Agnes Martin dot grid.
- **Taskbar:** a square card bar. Each open app gets the mixer's *level line*: a thick ink rule with a cobalt hairline under it for the focused app. Minimized apps get a dashed rule, like the empty scenes.
- **Widgets:** *Orrery Clock* is the painting: hour, minute and second planets on their orbits, with a museum label that tells the time in words. *Orrery Score* shows your machine as staves of cells (small-caps word, serif number, a rule for position), with vermilion for anything running hot.
- **Graphics card:** The Score's Graphics row shows load, heat and video memory used / total, and the Orrery Clock adds a small line under its label. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash with orbiting planets.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Day · the White Cube `#f2efe8`, Night · the Dark Room `#0e0d0c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** Instrument Serif (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
