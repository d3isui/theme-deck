# Sortie, a Plasma 6 theme

A giant robot dropping into a city in flat pop-comic colour, as a desktop: bright sky blue, lilac armour plating with dark seams, lime and yellow trim, white water swirling round it and chunks of concrete in the air. **Daylight** is light and **Nightdrop** dark. Inspired by a classic giant-robot look, but no logos, organisation marks, names or characters, just the vibe.

```sh
./install.sh             # Daylight
./install.sh nightdrop   # Nightdrop; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** yellow chevrons and a white water swirl by the title over lilac plating and a lime trim. Buttons are octagonal armour studs (red to close, lime and yellow for the rest).
- **Panel and popups:** Popups wear a band of lilac armour plates with seams and a lime trim across the top, with concrete chunks and a water swirl in the corners. The active app gets a lilac plate with a lime trim.
- **City Drop widget:** a pop-art comic panel with the time in fat italic lime over a bright sky, a curl of water and flying concrete, and a city tower for processor, memory, graphics load and video memory used / total that rises with each reading.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "launch in three, two..." splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Daylight `#5892ec`, Nightdrop `#1c1836`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Kanit Black Italic (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
