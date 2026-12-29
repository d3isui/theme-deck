# Gaslamp, a Plasma 6 theme

A cursed Victorian city on the night of the hunt, as a desktop: soot-black spires and wet cobblestones, wrought-iron railings, the amber of gas lamps in the fog, tarnished silver and old blood under a pale moon. **Hunt** is dark (the default) and **Dawn** light, grey-white morning fog.

```sh
./install.sh             # Hunt
./install.sh dawn        # Dawn; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a soot-dark title band over a spear-tipped wrought-iron railing, the title in Cormorant SC. Buttons are gas-lamp globes in iron cages that burn amber when you point at them; the close globe burns blood red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Fog drifts along the foot of popups; the bar has an iron line with an amber (blood) one under it. The active app gets an amber wash and mark.
- **Lamp widget:** a street corner on the night of the hunt: spires against a huge pale moon with the time set on it, a gas lamp that flickers and pools light on the cobbles, drifting fog, thin health and stamina bars (memory and processor headroom), and an engraved plaque for graphics load, video memory used / total (disk and swap if there's no graphics card) and the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "fog over the cobbles" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Hunt `#18181a`, Dawn `#8e8e88`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cormorant SC (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
