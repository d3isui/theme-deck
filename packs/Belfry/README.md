# Belfry, a Plasma 6 theme

A gothic castle that rises out of the dark every hundred years, as a desktop: candlelit stone, pointed arches, deep stained glass in violet, crimson and gold, ornate gilt frames, a blood moon and a rush of bats. **Crypt** is dark (the default) and **Chapel** light, pale limestone with sunlight through the glass.

```sh
./install.sh             # Crypt
./install.sh chapel      # Chapel; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a dark title band over a gothic arcade of stained-glass arches, the title in blackletter Grenze Gotisch. Buttons are small rose windows in gilt; close glows crimson. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Gilt trefoils sit in the top corners of popups; the bar has a gilt line over a violet one. The active app gets a violet wash and a gilt mark.
- **Rose widget:** a stained-glass rose window under a blood moon, its eight petals glowing with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with candlelight flickering behind the glass and bats crossing the moon; under it, a gilt frame with the time, HP and MP bars and the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the castle rises" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Crypt `#1a1220`, Chapel `#8c7aa0`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Grenze Gotisch (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
