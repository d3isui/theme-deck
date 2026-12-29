# Pitlane, a Plasma 6 theme

A sixteen-bit go-kart grand prix, as a desktop: chunky karts on flat tracks, checkered flags, red-and-white kerbs, start lights, spinning item boxes, coins and big bold place numbers. **Raceday** is light (the default) and **Starway** dark, a rainbow track floating in the night.

```sh
./install.sh             # Raceday
./install.sh starway     # Starway; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a light title band over a red-and-white racing kerb (a six-colour rainbow strip in Starway), the title in Chango. Buttons are start lights: amber minimises, green maximises, red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small checkered flag flies in the top-right corner of popups; the bar has a red (rainbow) line along its top. The active app gets a coin-gold wash and a red mark.
- **Lap widget:** a race seen from above: one kart per processor core laps an oval, faster the busier its core; a race timer shows the time of day, a spinning item box graphics load, a coin counter memory and a place number from 1st to 8th the load, with video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "ready, set" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Raceday `#58b44a`, Starway `#141030`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Chango (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
