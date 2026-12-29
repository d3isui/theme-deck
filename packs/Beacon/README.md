# Beacon, a Plasma 6 theme

The last great war of an age, fought before a white city of seven tiers cut into a mountain, as a desktop: chains of signal fires leaping from peak to peak, white stone and silver, black banners and the red fire of a volcano on the horizon. **Whitestone** is light (the default) and **Siege** dark.

```sh
./install.sh             # Whitestone
./install.sh siege       # Siege; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a white-stone title band over a chain of mountain peaks with signal fires, the title in Castoro Titling. Buttons are white stone roundels rimmed in silver, and the close burns with a signal fire. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Tiers of a white city sit in the top-right corner of popups; the bar has silver and fire along its top. The active app gets a gold wash and a fire mark.
- **Peaks widget:** snowy peaks at dusk with a tiered white city and a red glow on the horizon; eight signal fires light one after another as the processor gets busier, and a carved stone band holds the time, memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the fires are lit" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Whitestone `#c8ccd0`, Siege `#1a1716`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Castoro Titling (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
