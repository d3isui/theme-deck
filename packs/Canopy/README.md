# Canopy, a Plasma 6 theme

An old-fashioned fantasy adventure cover as a desktop: deep jungle greens around one enormous tree, fern fronds, red birds in flight and carved gold serif lettering. **Grove** is dark (deep shade) and **Glade** light (sunlight). No logos or names, just the vibe.

```sh
./install.sh             # Grove
./install.sh glade       # Glade; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top, sized to fit and centred: the launcher, your apps, the tray and a long date with the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a fern frond and a red bird by the centred title and a gold double rule under it. Buttons are gold rings with a coloured gem that grows when you point at them.
- **Panel and popups:** Bars and popups have gold double rules with fern fronds curling in from two corners. The active app is ringed in gold with a red mark.
- **Ring widget:** a ring of readings (processor, memory, graphics load, video memory used / total, disk, heat, uptime and the time) that turns by itself every few seconds; click it to turn it yourself. The one at the top is carved large in the middle.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the old tree wakes" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Grove `#13221a`, Glade `#b9d08a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cinzel (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
