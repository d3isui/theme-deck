# Honeypot, a Plasma 6 theme

A 1920s children's book of gentle stories in an English forest, drawn in soft pencil and pale watercolour, as a desktop: honey pots on a shelf, a little footbridge for racing sticks, a blustery day and a balloon. **Sketchbook** is light (the default) and **Starrywood** dark.

```sh
./install.sh             # Sketchbook
./install.sh starrywood  # Starrywood; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band with a pencil shelf along its foot and a little honey pot every 24 px, the title in Short Stack. Buttons are soft watercolour blots in leaf green and sky blue; the close blot is honey. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A tiny honey pot sits at the top-right of popups; the bar has a honey line with pencil under it. The active app gets a honey wash and a pencil mark.
- **Footbridge widget:** a pencil-and-watercolour wood with sticks drifting under a little footbridge (one for each busy core), a red balloon bobbing over the trees, a wooden sign with the time, date, load and uptime, and four honey pots filled to processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "nothing much to do today, which is nice" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Sketchbook `#f6eedc`, Starrywood `#1c201c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Short Stack (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
