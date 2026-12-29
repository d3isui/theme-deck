# Uplink, a Plasma 6 theme

A 2000s CG cartoon about kids who log into a virtual world, as a desktop: electric-blue data towers, white circuit schematics glowing on everything, a bright ring of light, translucent holograms and scan lines. **Virtual** is dark and **Whiteout** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Virtual
./install.sh whiteout    # Whiteout; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a ring of light by the title over a scanline rule. Buttons are glowing data blocks that light up white (pink to close).
- **Panel and popups:** Bars and popups carry faint circuit schematics with a cyan inner glow; popups have a ring of light in the corner. The active app is lit like a data tower.
- **Sync widget:** a translucent hologram console with the time inside a ring of light that fills with the processor, glowing data towers for memory, graphics load, video memory used / total and disk, and a scan line sweeping across.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "establishing uplink" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Virtual `#1446b4`, Whiteout `#bcd6fa`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Orbitron (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
