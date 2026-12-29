# Northlight, a Plasma 6 theme

A fantasy trilogy that begins among honey-coloured college spires and runs north into the Arctic, as a desktop: aurora curtains over the ice, a brass truth-telling instrument ringed with tiny symbols, and airships. **Aurora** is dark (the default) and **Scholars** light — honey stone, brass and oxblood leather.

```sh
./install.sh             # Aurora
./install.sh scholars    # Scholars; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a polar-night title band with a ribbon of northern light rippling along its foot, the title in Spectral. Buttons are small brass dials with a tick ring; the close dial has an oxblood face. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A short wave of aurora sits at the top-right of popups; the bar has green and violet lines along its top. The active app gets an aurora wash and a brass mark.
- **Instrument widget:** a brass instrument ringed with thirty-six small symbols under rippling aurora curtains, four needles swinging round to processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) and settling with a tremble, with the time, date, readings, load and uptime beside it. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "a city behind the lights" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Aurora `#0a1020`, Scholars `#eadcbe`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Spectral (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
