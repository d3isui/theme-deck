# Attache, a Plasma 6 theme

A survival-horror trip to a rural village, seen through its travelling salesman's case, as a desktop: oiled black-brown leather with cream saddle stitching, brass latches and rivets, an inventory grid, oxblood and the sick orange of a village at dusk. **Village** is dark (the default) and **Dossier** light, a manila case file.

```sh
./install.sh             # Village
./install.sh dossier     # Dossier; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a leather (manila) title band with a row of saddle stitching over a darker welt, the title in Eczar. Buttons are domed brass rivet heads; close is an oxblood button in a brass ring. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups are stitched just inside their top and bottom edges with a brass rivet in each top corner; the bar has a row of stitching along its top. The active app gets a brass wash and mark.
- **Case widget:** an open salesman's case: the clock on a brass plaque and a condition monitor whose heartbeat trace reads FINE, CAUTION or DANGER as the machine gets busier, and an inventory grid where four items take up as many cells as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). The trace keeps running. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "latch the case" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Village `#2a1a10`, Dossier `#6e4a2a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Eczar (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
