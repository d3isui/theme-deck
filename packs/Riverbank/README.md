# Riverbank, a Plasma 6 theme

A 1908 children's book of friends who live along an English river, as a desktop: a little rowing boat, a picnic hamper stuffed with good things, willows trailing in the current, a cosy burrow and a dark snowbound wood to get lost in. **Springtide** is light (the default) and **Wildwood** dark.

```sh
./install.sh             # Springtide
./install.sh wildwood    # Wildwood; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a willow-pale title band with a gently rippling river along its foot and willow leaves floating on it, the title in Alice. Buttons are round lily pads; the close pad carries a red fishing float. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A red-and-white float bobs at the top-right of popups; the bar has willow green and river blue along its top. The active app gets a river wash and a red mark.
- **Floats widget:** a slow river with a willow trailing its fronds and a little rowing boat with a picnic hamper drifting across; four red-and-white fishing floats sink lower the higher processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) read, and a luggage label carries the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "a whole afternoon in a little boat" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Springtide `#e8ecda`, Wildwood `#14181c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Alice (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
