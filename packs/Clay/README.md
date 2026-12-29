# Clay, a Plasma 6 theme

Warm ivory paper, a clay accent, serif headings and nothing shouting.
**Ivory** is light and **Slate** dark.

```sh
./install.sh            # Ivory
./install.sh slate      # Slate; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a soft, composer-like pill floating at the bottom left with your apps, the tray and the date. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** quiet cards with a hairline edge and a warm, soft shadow. The buttons are thin outline glyphs; close turns into a clay circle when you point at it.
- **Panel and popups:** rounded cards with hairlines. The focused app gets a small clay underline.
- **Greeting widget:** a serif "Good afternoon, <you>." and one plain sentence about how your computer is doing (processor, temperature, memory, how long it's been up), then three quiet bars.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a serif splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Ivory `#efede5`, Slate `#252523`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** Source Serif 4 (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
