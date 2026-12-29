# Knothole, a Plasma 6 theme

A 1960 novel of a 1930s Alabama childhood, as a desktop: a sleepy town in heavy summer heat, front porches and picket fences, a shuttered house nobody visits and small gifts left in the knothole of an old oak. **Summer** is light (the default) and **Porchnight** dark.

```sh
./install.sh             # Summer
./install.sh porchnight  # Porchnight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a dusty-gold title band with a whitewashed picket fence along its foot, the title in Goudy Bookletter 1911. Buttons are oak knots ringed with grain; the close knot has a red twine tie. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A loop of twine hangs at the top-right of popups; the bar has a fence rail along its top. The active app gets a wood wash and an oak mark.
- **Oak widget:** an old oak whose knothole holds a broken pocket watch still telling the time, twine and two carved figures, leaves drifting down, the date, load and uptime scratched in the bark, and four fence pickets whitewashed up to processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "somebody left something in the oak" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Summer `#efe2c4`, Porchnight `#1c1a16`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Goudy Bookletter 1911 (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
