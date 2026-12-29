# Casket, a Plasma 6 theme

A neon coffin full of night sky: hot-pink double outlines with a soft white halo, long six-sided shapes and a starfield inside every panel. **Nebula** is dark (black velvet, pink and teal stars) and **Shroud** light (pale pink satin). No logos or names, just the vibe.

```sh
./install.sh             # Nebula
./install.sh shroud      # Shroud; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar: a coffin-cornered strip floating at the top centre with the launcher, your apps, the tray and the day and time. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** cut corners with a double pink rule under the title and a little star-filled coffin on the left. Buttons are small coffin outlines that fill in when you point at them.
- **Panel and popups:** Bars and popups have cut corners, a thick pink outline with a thin one inside it and tiny stars scattered across them; at Nebula they glow white.
- **Constellation widget:** a coffin-shaped window onto the night sky. More stars come out as the processor works, a nebula glows brighter with graphics load and a pink tide rises from the foot as memory fills; underneath are the time and date, processor, memory, graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "rising" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Nebula `#07050b`, Shroud `#f2dceb`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Tilt Neon (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
