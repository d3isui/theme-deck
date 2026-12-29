# Outrider, a Plasma 6 theme

A late-90s space western, as a desktop: a scrappy crew on a red freighter drifting between frontier moons, six-shooters loaded with strange glowing rounds, nebulae and rattling jazz. **Driftspace** is dark (the default) and **Dustport** light.

```sh
./install.sh             # Driftspace
./install.sh dustport    # Dustport; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a deep-space title band with a teal tracer line along its foot and a brass cartridge on it every 24 px, the title in Contrail One. Buttons are revolver cylinders seen end-on; the close cylinder is freighter red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A brass round and a tracer spark sit at the top-right of popups; the bar has freighter red and teal along its top. The active app gets a teal wash and a red mark.
- **Cylinder widget:** a six-chamber revolver cylinder turning slowly against a violet nebula and a dusty moon, each round glowing teal as brightly as processor, memory, graphics load, video memory used / total (disk and swap if there's no graphics card), load or disk, with the time in a leaning sci-fi face and uptime on a red bounty strip. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "six rounds and a long way to the next moon" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Driftspace `#10141f`, Dustport `#ece0c8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Contrail One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
