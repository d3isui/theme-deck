# Duskgate, a Plasma 6 theme

A 2000s supernatural sword-action series, as a desktop: a huge pale moon over city rooftops, paper lanterns on wires, the white walls of an afterlife city and fights that end in one clean stroke. **Moonlit** is dark (the default) and **Whiteout** light.

```sh
./install.sh             # Moonlit
./install.sh whiteout    # Whiteout; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an ink-black title band with single clean brush slashes along its foot, every fourth tipped in crimson, the title in Six Caps. Buttons are round iron sword guards; the close guard is rimmed crimson. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A crimson stroke sits at the top-right of popups; the bar has bone white and crimson along its top. The active app gets a faint wash and a crimson mark.
- **Rooftops widget:** a huge pale moon over black tiled rooftops and telegraph poles, four paper lanterns on a sagging wire glowing as brightly as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), ash drifting up, and the time in tall thin white figures. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one clean stroke under the moon" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Moonlit `#101012`, Whiteout `#f0eee8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Six Caps (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
