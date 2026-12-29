# Brassband, a Plasma 6 theme

A 1967 concept record by a pop group dressed as an imaginary Edwardian brass band, as a desktop: satin jackets in acid yellow, pink, cyan and orange, gold braid, a painted bass drum and a flower bed. **Satin** is light (the default) and **Garden** dark.

```sh
./install.sh             # Satin
./install.sh garden      # Garden; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band with gold military braid looped along its foot, the title in Sail. Buttons are domed brass stars on bright satin; the close star is on pink. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A brass star sits at the top-right of popups; the bar has satin stripes along its top. The active app gets a satin wash and a gold mark.
- **Bandstand widget:** a painted bass drum with the time and date on its skin, the drumstick beating faster as the processor works, and a flower bed in four colours growing taller with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), each on a little painted plaque. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the band begins to play" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Satin `#f6eedc`, Garden `#161a20`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sail (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
