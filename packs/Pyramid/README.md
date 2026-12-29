# Pyramid, a Plasma 6 theme

An arena show at full tilt: a light-rig pyramid over a wireframe floor, cyan neon inside white outlines, hot red-orange accents and chamfered steel. **Stage** is dark (the lights in a black hall) and **Soundcheck** light (the rig at noon). No logos or names, just the vibe.

```sh
./install.sh             # Stage
./install.sh soundcheck  # Soundcheck; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar: a chamfered steel strip floating at the bottom centre with the launcher, your apps, the tray and a 24-hour clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** chamfered corners with a white edge, a small light-rig pyramid on the left and a cyan rule with an LED strip under the title. Buttons are outlined shapes (a square to close, triangles to maximise and minimise) that light up when you point at them.
- **Panel and popups:** Bars and popups have chamfered corners, a white outer edge and a cyan neon tube inside it; at Stage they glow cyan. The active app gets a cyan bar.
- **Light Rig widget:** a pyramid whose bands light up from the bottom with processor load, a wireframe stage floor that fills in with memory, and the time and date underneath like a scoreboard.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "lights up" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Stage `#05070c`, Soundcheck `#dde5ea`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Audiowide (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
