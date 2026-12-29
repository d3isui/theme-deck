# Labelmaker, a Plasma 6 theme

The tidiest bedroom on the street, where everything has a label, as a desktop: strips of embossed label tape in black, orange and purple with raised white letters, ruler ticks, graph paper and a flash of red sock. **Tidy** is light and **Lightsout** dark. Inspired by a classic cartoon cul-de-sac, but no logos, names or characters, just the vibe.

```sh
./install.sh             # Tidy
./install.sh lightsout   # Lightsout; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black label-tape title bar with an orange strip of embossed tape and a red tab by the title, over an orange and purple rule. Buttons are little key caps (red to close, orange and lilac for the rest).
- **Panel and popups:** Popups have a strip of orange embossed tape across the top and ruler ticks along the bottom. The active app gets an orange tag with a purple strip under it.
- **Label Tape widget:** a sheet of graph paper with a red margin, the time punched into black label tape and the date into purple, and a strip of coloured tape for processor, memory, graphics load and video memory used / total that grows along a ruler as each reading climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "a place for everything" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Tidy `#eef0ea`, Lightsout `#2a1838`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rubik Mono One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
