# Hearthside, a Plasma 6 theme

An 1868 novel of four sisters growing up in a small New England town, as a desktop: a shabby, loving parlour by the fire, an attic where one of them writes, plays in the barn, a piano, skating on the river and Christmas mornings with very little money. **Parlour** is light (the default) and **Snowyeve** dark.

```sh
./install.sh             # Parlour
./install.sh snowyeve    # Snowyeve; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a warm cream title band with a row of knitted stitches along its foot, the title in Lora. Buttons are four-hole sewing buttons in rose and wool; the close button is plum. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A little ball of wool sits at the top-right of popups; the bar has rose and plum along its top. The active app gets a rose wash and a plum mark.
- **Workbasket widget:** a parlour hearth with a crackling fire, snow past the window, a mantel clock with the time and a manuscript page with the date, load and uptime; in a wicker basket on the rug, four balls of wool are wound bigger the higher processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) read. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "everyone home for the evening" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Parlour `#f0e6d8`, Snowyeve `#22161a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Lora (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
