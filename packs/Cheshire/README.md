# Cheshire, a Plasma 6 theme

An anime night sky that has grown a face, as a desktop: violet starfields torn by ink-brush clouds, two huge glowing red eyes and a crescent grin full of pale teeth over a jagged black city. **Void** is dark and **Dusk** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Void
./install.sh dusk        # Dusk; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** two glowing red eyes peering out of the title bar over a red rule. Buttons are little grins that open into glowing eyes when you point at them.
- **Panel and popups:** Bars and popups are dusted with stars, popups have a city skyline along the bottom and a grin in the corner. The active app glows like an eye.
- **Grin widget:** a face in the sky over the city: the left eye burns brighter with the processor, the right with the graphics card, and the grin widens as memory fills; the time and readings (including video memory used / total) sit underneath.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the sky is smiling" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Void `#1c142e`, Dusk `#b4a8d2`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Shojumaru (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
