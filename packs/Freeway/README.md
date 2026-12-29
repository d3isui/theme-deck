# Freeway, a Plasma 6 theme

Three crooks in a sun-baked West Coast city, as a grid of comic panels in thick black borders with white gutters, sunset orange and smog pink, cash green and palm silhouettes. **Daylight** is light (the default) and **Afterdark** dark.

```sh
./install.sh             # Daylight
./install.sh afterdark   # Afterdark; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a title band edged like a comic panel, a thick black rule along its foot with a sunset stripe above it, the title in fat slab-serif Ultra. Buttons are chunky comic tags in thick black outline: cash green, armour blue and red to close. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups are comic panels, with a thick black frame just inside a white gutter. The active app gets a sunset wash and mark.
- **Panels widget:** a grid of comic panels: the time over a sunset with palms, a radar that sweeps a little city map with a green health line for the processor and a blue armour line for memory, and bold flat panels for graphics load, video memory used / total (disk and swap if there's no graphics card), the load and the uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "three jobs, one city" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Daylight `#e8885a`, Afterdark `#26203a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Ultra (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
