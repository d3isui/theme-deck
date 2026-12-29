# Bonfire, a Plasma 6 theme

A dying age of fire in a kingdom of ruins, as a desktop: ash grey and cold stone, worn and faded gold, the soft orange of embers, and thin, plain bars at the edge of sight. **Cinder** is dark (the default) and **Pale** light, an ash-white sky.

```sh
./install.sh             # Cinder
./install.sh pale        # Pale; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an ash-dark title band over a worn gold hairline with embers rising from it, the title in Spectral SC. Buttons are rough stone tablets edged in faded gold; the close one holds an ember. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a worn gold hairline along their top, and so does the bar. The active app gets an ember wash and mark.
- **Rest widget:** a resting fire among ruined arches with an old sword driven into its ashes and embers drifting up; thin red and green bars for memory and processor headroom, a count of gathered fragments for the memory in use, and a faded list of graphics load, video memory used / total (disk and swap if there's no graphics card) and the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "rest a while" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Cinder `#161514`, Pale `#9e9a92`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Spectral SC (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
