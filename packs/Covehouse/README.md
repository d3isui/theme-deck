# Covehouse, a Plasma 6 theme

A 1938 gothic romance on the Cornish coast, as a desktop: a great grey house above the sea, a long drive through banks of blood-red rhododendrons, sea mist, a boathouse in the cove and a red glow on the sky at the end. **Seamist** is light (the default) and **Nightdrive** dark.

```sh
./install.sh             # Seamist
./install.sh nightdrive  # Nightdrive; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a mist-grey title band with a slow sea swell along its foot and a crimson rhododendron bloom every 24 px, the title in Elsie. Buttons are clusters of rhododendron blossom in a ring of dark leaves; the close cluster is crimson. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small crimson bloom sits at the top-right of popups; the bar has sea blue and crimson along its top. The active app gets a sea wash and a crimson mark.
- **Drive widget:** a grey stone house above a misty cove seen from a winding drive, sea mist rolling in and out, four banks of rhododendron blooming crimson as far as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a black-edged card with the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the drive winds on through the trees" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Seamist `#dce2e4`, Nightdrive `#12161c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Elsie (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
