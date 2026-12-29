# Lonestone, a Plasma 6 theme

A lone rider in a forbidden land of fog and ruins, hunting giants made of stone and moss, as a desktop: bleached grey mist, worn granite, moss, a shaft of sword-light and a pale pink grip that fades as your strength runs out. **Mist** is light (the default) and **Dusk** dark.

```sh
./install.sh             # Mist
./install.sh dusk        # Dusk; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a mist-grey title band over a worn granite lintel with moss gathering on it, the title in quiet, wide Tenor Sans. Buttons are smooth river stones; the close stone is marked in the pale pink of the grip. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A shaft of sword-light falls across the top-right corner of popups; the bar has a moss line along its top. The active app gets a pale wash and a pink mark.
- **Grip widget:** a plain of fog and ruins where a stone giant stands among broken pillars and a shaft of light slowly swings across the sky to find it. The processor is a pale pink grip ring, memory a thin health line, and two small rings carry graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "hold on" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Mist `#a8a294`, Dusk `#2e2b28`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Tenor Sans (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
