# Still Life, a Plasma 6 theme

Quiet bottles, boxes and jugs in dusty, chalky colours, grouped on a table.
**Morning** is light and **Umber** dark, the same table by lamplight.

```sh
./install.sh            # Morning
./install.sh umber      # Umber; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a deep ledge along the bottom, like the front edge of the table, with your apps on the left and the time over the full date on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a soft, rounded, chalky card with the title in italic serif. The buttons are little vessels standing on a shelf under the title (a rose jug for close, a slate bottle for maximise, a sage bowl for minimise), and they show their symbol on hover.
- **Panel and popups:** soft cards with warm shadows, and a lit front edge on the bar.
- **Natura Morta widget:** the time and date, and four vessels filled to the level of your processor, memory, disk and swap, with a gallery label.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Morning `#d6cec0`, Umber `#4b4138`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cormorant Garamond (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
