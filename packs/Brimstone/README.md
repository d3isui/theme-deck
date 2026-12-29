# Brimstone, a Plasma 6 theme

A lone marine on a moon base that has opened a door to hell, as a desktop: a brown-grey stone status bar with fat red digits, hazard keycards in red, yellow and blue, molten lava and flickering firelight. **Inferno** is dark (the default) and **Base** light, the grey-tan tech base before it fell.

```sh
./install.sh             # Inferno
./install.sh base        # Base; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, processor and memory graphs, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a stone title band with tongues of fire licking up from its ledge, the title in Metal Mania. Buttons are hazard keycards: yellow minimises, blue maximises and red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a strip of lava along their top; the bar has a stone line with fire under it and carries processor and memory graphs. The active app gets a lava wash and mark.
- **Statusbar widget:** the old stone status bar under flickering firelight: fat red digits for processor, health (memory headroom) and graphics load, a grid that lights a number for each busy core, a burning brazier, and keycard slots for video memory used / total (disk and swap if there's no graphics card), the load and the uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the gate is open" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Inferno `#1c1210`, Base `#746858`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Metal Mania (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
