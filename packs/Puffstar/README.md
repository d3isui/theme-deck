# Puffstar, a Plasma 6 theme

A cartoon game-box cover as a desktop: pitch black dotted with fat, ink-outlined yellow stars, candy pink, gold and lavender ribbon banners. **Night** is dark (the black box) and **Pastel** light (pink and cream). No logos or names, just the vibe.

```sh
./install.sh             # Night
./install.sh pastel      # Pastel; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a lavender ribbon banner with a star by the title and a pink rule under it. Buttons are chubby cartoon stars that puff up when you point at them.
- **Panel and popups:** Bars and popups have thick round outlines, a little star in the corner and (in Night) small stars scattered across the black. The active app is ringed in pink with a yellow bar.
- **Star Menu widget:** a ribbon banner with the time over eight star badges (processor, memory, graphics load, video memory used / total, disk, heat, uptime and load), each puffing up as its reading climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "puffing up" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Night `#0e0a10`, Pastel `#ffc8de`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Lilita One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
