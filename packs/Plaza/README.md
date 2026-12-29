# Plaza, a Plasma 6 theme

The slim white console of the motion-control years and its waiting-room menu, as a desktop: glossy white, soft greys, rounded channel tiles and a calm, clear light blue that glows when you point at things. **Plaza** is light (the default), on light blue, and **Shadow** dark, after the black model.

```sh
./install.sh             # Plaza
./install.sh shadow      # Shadow; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a clean white (charcoal) title band with a soft grey edge, the title in Quicksand. Buttons are round white keys with a grey mark that ring in glowing blue when you point at them. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups and the bar are softly rounded, like the channel tiles. The active app gets a tile's glowing blue edge.
- **Channels widget:** four rounded channel tiles, processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), each with its reading and a soft bar, over a calm thin clock with the day and date. A glowing blue highlight drifts from tile to tile. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "press A to continue" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Plaza `#5cc6ec`, Shadow `#16181b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Quicksand (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
