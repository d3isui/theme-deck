# Mirrorplate, a Plasma 6 theme

A giant robot's armour laid out flat as a perfectly symmetrical graphic, as a desktop: black with solid lilac and plum plates cut at 45 degrees, flashes of orange and lime circuit traces with round pads, everything mirrored left to right. **Plate** is dark and **Paper** light. Inspired by a classic giant-robot look, but no logos, organisation marks, names or characters, just the vibe.

```sh
./install.sh             # Plate
./install.sh paper       # Paper; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a symmetrical title bar: matching lilac and orange plates with lime traces at both ends of a centred title. Buttons are cut-corner plates that fill when you point at them.
- **Panel and popups:** Popups have mirrored lilac plates and lime traces in the top corners and orange plates in the bottom ones. The active app gets a lilac plate with a lime trace.
- **Mirror widget:** the time at the centre of mirrored lilac, plum and orange plates with lime circuit traces, and each reading (processor, memory, graphics load, video memory used / total) as a pair of lime bars growing outward from the middle.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "activation sequence" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Plate `#060608`, Paper `#8a2870`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bebas Neue (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
