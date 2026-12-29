# Mandolin, a Plasma 6 theme

A 1994 novel of a Greek island in the Second World War, kept to its warmth, as a desktop: whitewashed houses and blue shutters above a dazzling sea, olive groves, a festival and an officer who plays the mandolin and sings. **Aegean** is light (the default) and **Taverna** dark — a warm night under strings of lights.

```sh
./install.sh             # Aegean
./install.sh taverna     # Taverna; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a whitewash title band with a Greek key meander running along its foot, the title in Caudex. Buttons are mandolin rosettes with a dark sound hole; the close rosette has red inlay. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A few string lights glow at the top-right of popups; the bar has sea blue and olive along its top. The active app gets a blue wash and an olive mark.
- **Strings widget:** a round-backed mandolin on a whitewashed sill above a glittering blue bay with a little boat crossing, its four string pairs vibrating harder the higher processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) read, and a blue shutter with the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "someone is playing down by the harbour" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Aegean `#f2f2ec`, Taverna `#121a26`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Caudex (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
