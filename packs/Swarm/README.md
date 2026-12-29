# Swarm, a Plasma 6 theme

A three-way war at the edge of the galaxy between rugged colonists, a ravenous insectoid swarm and an ancient psionic race, as a desktop: gunmetal command consoles with green readouts, purple organic creep, and gold and blue crystal. **Console** is dark (the default) and **Psionic** light.

```sh
./install.sh             # Console
./install.sh psionic     # Psionic; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a gunmetal title band over a bevelled console strip with status LEDs every 24 pixels, the title in Jura. Buttons are bevelled command-card keys; close is lit swarm purple. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A tendril of creep curls in at the bottom-left of popups; the bar carries processor and memory graphs. The active app gets a green (blue) wash and mark.
- **Console widget:** a command console: a green screen with the time, crystal, gas and supply counters (memory in use, graphics load or disk, and load over cores), a minimap where purple creep spreads with the processor and a ping sweeps, a static-filled portrait screen, and command keys that light for each busy core. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the hive stirs" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Console `#161c1e`, Psionic `#c8b278`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Jura (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
