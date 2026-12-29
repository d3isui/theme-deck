# Highmoor, a Plasma 6 theme

A high-fantasy MMO interface: gold trim, gems, parchment and stone.
**Stonehold** is dark and **Parchment** light.

```sh
./install.sh             # Stonehold
./install.sh parchment   # Parchment; run either again to switch
./install.sh --style 1   # one all-in-one bar instead of menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar: an action bar of icon slots at the bottom centre with the launcher, your apps, the tray and the clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** gold-trimmed frames with corner jewels and a gilt rule under the title. The buttons are cut gems in gold settings: ruby close, emerald maximize, sapphire minimize.
- **Taskbar:** an action bar of square slots. The focused app's slot glows gold and an app that needs attention glows red.
- **Unit Frame widget:**
  - a crest portrait with your host's initial and a level badge (days of uptime);
  - **Health** (CPU headroom), **Mana** (free memory) and an **Experience** bar (disk);
  - buff icons for heat, GPU, load, network and play time.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** in earthy inks.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Parchment `#b0a07e`, Stonehold `#171411`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** Cinzel (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
