# Americana, a Plasma 6 theme

Fourth-of-July bunting and a well-worn pair of jeans. **Independence** is light:
cream, navy, red ribbon stripes and star buttons. **Denim** is dark: indigo
twill, orange top-stitching, and copper rivets stamped with stars.

```sh
./install.sh            # Independence
./install.sh denim      # Denim; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a floating parade banner across the top: the launcher on the left, your apps centred, the tray and "Mon, Dec 14" with the time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** Independence has a red-cream-red ribbon under the title and star buttons (red close, navy for the rest) that become a round medallion with a symbol on hover. Denim has a stitched seam, twill texture and copper rivet buttons.
- **Panel and popups:** a navy top edge with ribbon stripes along the bottom, or denim with dashed orange stitching all round.
- **Highway widget:** a green highway guide sign for processor, memory and disk, with the time on the exit tab, a route shield counting the days you've been up, and an odometer of uptime "miles" (one mile per minute).
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Independence `#f4eee0`, Denim `#212d52`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Overpass (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
