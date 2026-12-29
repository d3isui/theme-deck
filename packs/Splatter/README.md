# Splatter, a Plasma 6 theme

A word sprayed through a typewriter stencil onto crumpled paper, and a splash of red paint that went everywhere. **Paper** is light (creased off-white, black overspray) and **Ink** dark (charcoal sheet, white overspray). No logos or names, just the vibe.

```sh
./install.sh             # Paper
./install.sh ink         # Ink; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with named windows: the launcher, your windows, the tray and the date and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a creased-paper title with a sprayed rule under it and a red splat on the left. Buttons are sprayed dots with soft overspray; close is red.
- **Panel and popups:** Bars and popups are creased paper with sprayed edges, and popups have a red splat in the corner. The active window gets a sprayed red underline.
- **Conditions widget:** your machine as typewritten if-statements (processor, memory, graphics load, video memory used / total, disk, temperature). Each prints its verdict, and the ones that come true get a red splat.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "shaking the can" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Paper `#dcd9d5`, Ink `#1d1c1b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Special Elite (Apache License 2.0, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
