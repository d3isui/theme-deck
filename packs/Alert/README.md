# Alert, a Plasma 6 theme

A lone infiltrator slipping into an island weapons base through the snow, as a desktop: the ink-wash brushwork in cool greys, a cyan radar with vision cones, cold steel, and one red exclamation when you're seen. **Stealth** is dark (the default) and **Ink** light, rice paper and sumi brushwork.

```sh
./install.sh             # Stealth
./install.sh ink         # Ink; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cool title band over a dry ink-brush stroke, the title in B612 Mono. Buttons are brushed enso rings; close turns alert red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small red exclamation sits in the top-right corner of popups; the bar has a brushed line along its top and a processor graph. The active app gets a cyan (steel) wash and mark.
- **Radar widget:** an infiltration radar: a cyan grid of corridors where a patrol walks for each busy core, sweeping a vision cone; a phase that reads CLEAR, then CAUTION over half processor load, then a flashing red ALERT over 85%; a LIFE bar for memory headroom; and readouts for graphics load, video memory used / total (disk and swap if there's no graphics card) and the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "keep out of sight" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Stealth `#141c26`, Ink `#9a9c9e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** B612 Mono (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
