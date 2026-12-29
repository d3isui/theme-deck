# Guardrail, a Plasma 6 theme

The guardrail pragmatist: galvanized W-beam steel, hazard-striped end caps, yellow reflectors and road-sign type. Buttons always show what they do and nothing decorative gets in the way. **Galvanized** is light and **Night Shift** dark, the same road in headlights.

```sh
./install.sh             # Galvanized
./install.sh nightshift  # Night Shift; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a galvanized W-beam rail along the bottom with named windows, CPU and memory graphs, the tray and an ISO date. **Style 2**: a menu bar along the top (the launcher, the app's menus, live graphs, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a steel beam of a title bar with its ridges and a yellow reflector on a bolt plate. The buttons are plain squares with their symbol always showing (close is red), and they turn safety yellow on hover.
- **Panel and popups:** the bar is a corrugated W-beam with yellow-and-black hazard end caps (you'll see them on the dock in style 2). Popups and widgets are square cards with a safety-yellow band on top. The focused app gets a yellow bar, and selections are yellow with black text.
- **Tolerances widget:** processor, memory, disk, swap and temperature, each against a marked limit with one word for its state (OK, WATCH or OVER), and a plain summary underneath ("All readings within limits.").
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "checking clearances" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Galvanized `#565b5f`, Night Shift `#1a1c1f`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Barlow Semi Condensed (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
