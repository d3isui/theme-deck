# Redstring, a Plasma 6 theme

A long-running detective mystery, as a desktop: a small agency above a café, a corkboard of clues joined with red string, a magnifying glass, train timetables and a reveal every episode. **Agency** is light (the default) and **Stakeout** dark.

```sh
./install.sh             # Agency
./install.sh stakeout    # Stakeout; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a case-paper title band with red string zig-zagging along its foot between push-pins, the title in Kode Mono. Buttons are big push-pin heads; the close pin is string red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A pin and a length of string sit at the top-right of popups; the bar has red and navy along its top. The active app gets a red wash and a navy mark.
- **Corkboard widget:** four evidence cards pinned round a case card on cork, each with a certainty bar filling to processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), red string pulling taut as readings rise, a magnifying glass drifting across the board, and the time, date, load and uptime typed on the case card. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "every alibi has a crack in it" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Agency `#f0ebdc`, Stakeout `#14182a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Kode Mono (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
