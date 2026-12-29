# Tendril, a Plasma 6 theme

A cartoon femme fatale in a flat 60s style, as a desktop: crimson and jet black, fishnet crosshatch, wild curling tendrils edged in red and sharp lime-green glints. **Crimson** is dark and **Ivory** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Crimson
./install.sh ivory       # Ivory; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a tangle of red-edged tendrils by the title over a crimson rule. Buttons are little diamonds that turn into glaring lime-green eyes when you point at them.
- **Panel and popups:** Bars and popups carry a fishnet crosshatch, a red inner rule and curling tendrils in two corners. The active app wears crimson with a lime glint.
- **Curls widget:** over a fishnet backdrop, the time in bold display type and a red-edged tendril for processor, memory, graphics load and video memory used / total that winds more turns as each climbs, with a lime glint for anything over 80%.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "slipping in quietly" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Crimson `#16100f`, Ivory `#b00e22`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Fascinate (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
