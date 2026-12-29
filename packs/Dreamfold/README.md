# Dreamfold, a Plasma 6 theme

A crew of thieves who break into a man's dreams three levels deep to plant one idea, as a desktop: steel-blue rain, a city that folds up over itself, impossible staircases, a hotel corridor turned on its side and a small spinning top. **Limbo** is dark (the default) and **Café** light.

```sh
./install.sh             # Limbo
./install.sh cafe        # Cafe; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a steel title band over an impossible staircase that climbs and drops every 24 pixels, the title in Manrope. Buttons are small brass spinning tops; the close top is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** The edge of a folding street tilts up at the top-right of popups; the bar has steel and brass along its top and a processor graph. The active app gets a rain-blue wash and a brass mark.
- **Layers widget:** four nested dream levels, each a frame with a bar for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) that moves slower the deeper it goes, a city street folding up overhead in the rain, and a brass top spinning and wobbling in the corner. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "going deeper" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Limbo `#161a20`, Cafe `#b8a88c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Manrope (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
