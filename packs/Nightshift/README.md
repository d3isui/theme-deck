# Nightshift, a Plasma 6 theme

A mid-70s New York night-driving drama, as a desktop: a yellow cab cruising wet streets, steam rising from the manholes, neon smeared across the windshield in red and magenta, late-show marquees and an all-night diner. **Neon** is dark (the default) and **Grit** light — sun-bleached concrete at 6 a.m.

```sh
./install.sh             # Neon
./install.sh grit        # Grit; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a wet black title band with neon streaks in magenta, teal, red and cab yellow rising from its foot, the title in Unica One. Buttons are cab roof lights; the close light glows red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A wisp of steam rises at the top-right of popups; the bar has cab yellow and magenta along its top. The active app gets a magenta wash and a yellow mark.
- **Meter widget:** a rainy windshield at night with neon signs blurred into smears, steam rising from a manhole and a wiper sweeping across every few seconds; on the dash a fare meter shows the time in red digits and fare-style rows for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), plus load and hours on shift. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "any hour, anywhere" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Neon `#121014`, Grit `#dcd8cc`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Unica One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
