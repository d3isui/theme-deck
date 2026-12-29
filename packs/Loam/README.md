# Loam, a Plasma 6 theme

A soil survey in the field, as a desktop: humus, umber and sand, a surveyor's ruler along the top of every popup, the soil horizons along the bottom, a red survey flag and a slab-serif field notebook. **Humus** is dark and **Sand** light. Brown was the least-used colour across the deck; this one is the real ground.

```sh
./install.sh             # Humus
./install.sh sand        # Sand; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with labelled app buttons: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a soil-dark title band with the title in Zilla Slab on the left, the horizons in three fine bands along its foot and a red survey flag in the corner. Buttons are pebbles (iron red to close, moss and sand for the rest).
- **Panel and popups:** Popups have a surveyor's ruler across the top, a survey flag in the top-right corner and the soil horizons along the bottom. The bar keeps the horizons in fine lines along its bottom edge, below the icons. The active app gets a sand wash with a moss-green line under it.
- **Core Sample widget:** a field notebook page with the site and the time in Zilla Slab, a soil core whose four horizons are tied by leader lines to field notes (processor, memory, graphics load and video memory used / total, or disk and swap if there's no graphics card), each with a ruled bar. A sprout grows from the core as the uptime grows, and sways in the breeze now and then. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "breaking ground" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Humus `#3b2c20`, Sand `#82644a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Zilla Slab (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
