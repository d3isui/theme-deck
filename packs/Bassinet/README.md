# Bassinet, a Plasma 6 theme

A 1994 Brooklyn rap debut with a stark white sleeve and a title in heavy black, as a desktop: the gap between a cradle and a crown, brownstone stoops, a gold chain and a story told from the crib to the corner. **Nursery** is light (the default) and **Brownstone** dark.

```sh
./install.sh             # Nursery
./install.sh brownstone  # Brownstone; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a stark white title band with the rail and slats of a crib along its foot, the title in Anybody. Buttons are heavy gold chain links; the close button is solid black. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A gold link sits at the top-right of popups; the bar has heavy black and gold along its top. The active app gets a faint wash and a gold mark.
- **Mobile widget:** a crib mobile against stark white, a gold crossbar with a star, a moon, a crown and a heart turning slowly, each hanging lower the higher processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) read, and the time in heavy black type with the date, load and uptime in small caps. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "from the crib to the corner" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Nursery `#f6f6f4`, Brownstone `#22180f`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Anybody (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
