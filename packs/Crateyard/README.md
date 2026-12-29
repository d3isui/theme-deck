# Crateyard, a Plasma 6 theme

A round-based team shooter on a sun-baked desert map, as a desktop: sandstone walls and archways, stacked wooden crates, two bomb sites, a round timer, money and a plain HUD of numbers in the corner. **Dust** is light (the default) and **Nightops** dark.

```sh
./install.sh             # Dust
./install.sh nightops    # Nightops; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sand title band over a row of braced wooden crates, the title in Stardos Stencil. Buttons are small crates; the close one is stencilled red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A stencilled site letter sits in the top-right corner of popups; the bar has crate wood along its top and a processor graph. The active app gets a gold wash and an orange mark.
- **Round widget:** an overhead desert map with bomb sites A and B where a dot per core pushes toward a site when busy or holds back when idle, the round timer (the time), money (memory in use), health and armour (memory and processor headroom) and an ammo count for graphics load and video memory (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "round start" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dust `#d4b88a`, Nightops `#161c26`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Stardos Stencil (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
