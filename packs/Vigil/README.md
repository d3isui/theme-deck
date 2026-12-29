# Vigil, a Plasma 6 theme

A kitsch roadside shrine at night: gilded frames, a halo of gold rays with pink and cyan sparks, hot-pink hibiscus, green leaves and purple damask behind it all. **Midnight** is dark (black velvet) and **Candle** light (wax cream). No logos or names, just the vibe.

```sh
./install.sh             # Midnight
./install.sh candle      # Candle; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a gilded frame floating at the bottom centre with a hibiscus at each corner, holding the launcher, your apps, the tray and the day and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a gold double rule under the title and a halo burst around a hibiscus on the left. Buttons are gold-rimmed medallions that fill with pink, green or cyan and throw out rays when you point at them.
- **Panel and popups:** Bars and popups have a gold frame with a fainter gold line inside it, hibiscus in the corners and a faint damask lattice behind. The active app gets a gold tile with a pink bar.
- **Candle widget:** a votive candle in a painted glass. The flame grows and flickers faster with processor load, the wax is your free memory and the halo throws more rays the harder the graphics card works; underneath are the time and date, flame, wax left, halo (graphics load) and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "lighting the candles" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Midnight `#0e0a0e`, Candle `#f1e6d0`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rubik Dirt (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
