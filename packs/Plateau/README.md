# Plateau, a Plasma 6 theme

A wide open kingdom a hundred years after its fall, seen through an ancient handheld tablet, as a desktop: deep teal stone carved with glowing blue-cyan circuitry and a warm ancient orange, or watercolour meadows in sage and cream. **Slate** is dark (the default) and **Meadow** light.

```sh
./install.sh             # Slate
./install.sh meadow      # Meadow; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a teal-stone title band with a glowing circuit trace along its foot (a soft watercolour edge in Meadow), the title in Philosopher. Buttons are glowing rings, cyan for minimise and maximise and ancient orange to close. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have corner brackets in the tablet's glow; the bar has a cyan (sage) line along its top. The active app gets a cyan wash and mark.
- **Tablet widget:** an ancient tablet showing a compass strip, the time, a contour map with three glowing waypoints for memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a green stamina-style wheel that fills with the processor. A sensor ping ripples out across the map and the compass drifts. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a hundred years later" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Slate `#0f2a30`, Meadow `#7fa88a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Philosopher (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
