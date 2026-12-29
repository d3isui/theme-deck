# Exfil, a Plasma 6 theme

A sci-fi extraction-shooter poster as a desktop: acid chartreuse and ultramarine, tall condensed type, registration brackets, barcodes, little crosshairs and dotted rules. **Ultramarine** is dark and **Acid** light (chartreuse stock). No logos or names, just the vibe.

```sh
./install.sh             # Ultramarine
./install.sh acid        # Acid; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the bottom: the launcher, a processor graph, your apps, the tray and an ISO date with a 24-hour clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a barcode and a crosshair by the title and a heavy rule under it. Buttons are bracketed squares that fill in when you point at them.
- **Panel and popups:** Bars and popups have hairline edges with heavy L-shaped registration marks in the corners, a dotted rule, and popups carry a barcode and a crosshair. The active app is bracketed.
- **Telemetry widget:** a runner's HUD with the host as a call sign, tall bracketed readouts for processor, memory, graphics load and video memory used / total, and a countdown to the next extraction window (the top of the hour).
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "dropping in" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Ultramarine `#2a36e0`, Acid `#dcff52`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Teko (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
