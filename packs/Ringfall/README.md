# Ringfall, a Plasma 6 theme

A lone armoured soldier crash-landed on a vast ring-shaped world, as a desktop: an arc of land curving up into a blue-green sky, olive armour, a segmented blue energy shield and a cool visor HUD. **Skyline** is light (the default) and **Orbit** dark, deep space with the ring lit edge-on.

```sh
./install.sh             # Skyline
./install.sh orbit       # Orbit; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sky-pale title band over a segmented blue shield meter, the title in Rajdhani. Buttons are visor HUD tabs with clipped corners in shield blue; close warns red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** The far side of the ring arcs faintly across the top of popups; the bar has a shield-blue line along its top. The active app gets a blue wash and mark.
- **Tracker widget:** a visor HUD over a ring world: a twenty-cell shield bar that drains with memory, the time, a motion tracker that pulses and shows a red contact for each busy core, and an ammo counter of bullet ticks for graphics load with video memory used / total (disk and swap if there's no graphics card) and the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "shields recharging" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Skyline `#9cc4d0`, Orbit `#0e1620`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rajdhani (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
