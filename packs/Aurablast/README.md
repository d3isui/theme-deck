# Aurablast, a Plasma 6 theme

A 90s martial-arts power-up series, as a desktop: rocky wastelands and craters, golden auras flaring, energy blasts across the sky and numbers that keep climbing. **Battlefield** is dark (the default) and **Afterimage** light.

```sh
./install.sh             # Battlefield
./install.sh afterimage  # Afterimage; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a scorched title band with a jagged rocky ridge along its foot and a spark rising off it every 24 px, the title in Iceland. Buttons are charged energy orbs; the close orb is blast orange. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** An energy spark sits at the top-right of popups; the bar has aura gold and blast orange along its top. The active app gets a gold wash and an orange mark.
- **Powerread widget:** a golden aura blazing out of a crater on a rocky battlefield, flaring taller as the processor works while rocks lift off the ground, under an amber heads-up display of its own: corner brackets, a turning reticle, a big POWER figure that rolls up with the load, and segment bars for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "power reading still climbing" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Battlefield `#1e1816`, Afterimage `#eee6d4`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Iceland (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
