# Squadron, a Plasma 6 theme

A 90s game-magazine cover about a space fighter squad as a desktop: deep purple space full of stars, italic yellow speed-stripe lettering with a red drop and jacket-white panels. **Hyperspace** is dark and **Hangar** light. No logos or names, just the vibe.

```sh
./install.sh             # Hyperspace
./install.sh hangar      # Hangar; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** yellow speed stripes by the title and a yellow-and-red rule under it. Buttons are italic outlined pills that fill in yellow (red for close) when you point at them.
- **Panel and popups:** Bars and popups are scattered with stars (in Hyperspace) with yellow edges and speed stripes in the corner. The active app gets an italic yellow bar with a red drop.
- **Squad Status widget:** the mission clock in speed-stripe type, then four wingmen each holding a part of the machine: lead is the processor, two is memory, three graphics load and four video memory used / total. Their shields drain as the load rises, and one running low calls for help.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "all wings report in" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Hyperspace `#2a1c66`, Hangar `#dcdff0`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Racing Sans One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
