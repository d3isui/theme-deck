# Nullhex, a Plasma 6 theme

An esports badge as a desktop: acid green and jet black, angular hexagons, slashed stencil cuts and hard offset blocks, all edges and no curves. **Jet** is dark and **Chalk** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Jet
./install.sh chalk       # Chalk; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a slashed hex badge by the title, slash cuts at the right and an acid rule. Buttons are hexagons that fill with a slash when you point at them.
- **Panel and popups:** Popups have an acid-green L bracket down the top-left, a slash cut at the top-right and a hex badge in the corner, with a hard offset shadow. The active app gets an acid slab.
- **Match HUD widget:** the clock as match time in an acid slab, then hex player badges and slanted stat bars for processor, memory, graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "match starting" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Jet `#141616`, Chalk `#cfd8cc`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Chakra Petch (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
