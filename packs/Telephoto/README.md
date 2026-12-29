# Telephoto, a Plasma 6 theme

A mid-50s suspense picture shot entirely from one apartment, as a desktop: a photographer laid up through a city heatwave, watching the courtyard windows across the way through a long lens, blinds half down, a fire escape, and an elegant visitor at dusk. **Heatwave** is light (the default) and **Courtyard** dark — lit windows at night.

```sh
./install.sh             # Heatwave
./install.sh courtyard   # Courtyard; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a warm title band over a strip of brick facade with a small window every 12 px, the title in Rufina. Buttons are round viewfinders with a fine crosshair; the close has a red focus ring. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small crosshair sits at the top-right of popups; the bar has brick and evening blue along its top. The active app gets a brick wash and a blue mark.
- **Facade widget:** the brick wall across the courtyard with twenty open windows, more lit as memory fills and blinds drifting up and down, and a telephoto viewfinder framing one window at a time for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card); a pinned note card lists all four with the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "every window tells a story" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Heatwave `#f0e2c8`, Courtyard `#18161a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rufina (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
