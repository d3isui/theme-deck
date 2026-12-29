# Tatami, a Plasma 6 theme

An elderly couple visit their grown children in the big city, who are too busy for them, and go home to their quiet harbour town, as a desktop: seen from the height of someone kneeling on tatami — paper screens, laundry lines, chimneys, a slow ship across the bay, and one small red kettle. **Summer** is light (the default) and **Evening** dark.

```sh
./install.sh             # Summer
./install.sh evening     # Evening; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a paper-pale title band over the lattice of a sliding screen, the title in Questrial. Buttons are round paper fans; the close fan is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups are left plain and quiet. The bar has a dark tatami-edge line, and the active app gets a straw wash and a red mark.
- **Room widget:** a quiet room seen from low down: tatami mats, paper screens open on a harbour town with chimneys and laundry and a small ship crossing slowly, and a red kettle whose steam rises with the processor; the readings — memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and load — sit on a low shelf. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a quiet afternoon" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Summer `#d6caa0`, Evening `#1c1e2a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Questrial (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
