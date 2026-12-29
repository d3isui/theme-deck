# Dimenovel, a Plasma 6 theme

Tangled crime stories told out of order, styled like a cheap pulp paperback, as a desktop: a worn, creased yellow cover, a fat red title box, halftone dots, chrome diner booths and a briefcase that glows gold when it opens. **Paperback** is light (the default) and **Diner** dark.

```sh
./install.sh             # Paperback
./install.sh diner       # Diner; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a yellowed title band over a red printed rule with halftone dots, the title in Bevan. Buttons are red price stickers, and the close is black with a gold glint. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A creased, worn corner folds at the top-right of popups; the bar has a red rule along its top. The active app gets a red wash and mark.
- **Cover widget:** a worn pulp paperback on a diner counter: the time in a fat red title box, a cover painting of an open briefcase glowing gold with the processor, a round price sticker for the load, and a blurb of memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "out of order" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Paperback `#e6c46a`, Diner `#1e1212`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bevan (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
