# Samovar, a Plasma 6 theme

An 1869 epic of Russian families through the Napoleonic wars, as a desktop: candlelit ballrooms, a first waltz, country estates among birch woods, a long frozen retreat — and tea from the samovar through all of it. **Ballroom** is light (the default) and **Twelve** dark — the winter of 1812.

```sh
./install.sh             # Ballroom
./install.sh twelve      # Twelve; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a white-and-gold title band with slender birch trunks along its foot, the title in Oranienbaum. Buttons are red-lacquer roundels with gold rims; the close roundel is black lacquer. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Three small birch trunks stand at the top-right of popups; the bar has gilt and ice blue along its top. The active app gets a gilt wash and a lacquer-red mark.
- **Teaglass widget:** a polished brass samovar steaming by a frosted window onto a birch wood, the time on its medallion, four glasses of tea in silver holders poured as full as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a calling card with the date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the tea is still hot" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Ballroom `#eef0ee`, Twelve `#141820`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Oranienbaum (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
