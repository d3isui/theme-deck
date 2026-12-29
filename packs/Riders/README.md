# Riders, a Plasma 6 theme

A kingdom of horse-lords in a golden hall on a green hill, and a long rain-soaked night defending a fortress in a gorge, as a desktop: thatch gold and grass green, carved wood with horse-head gables, green banners with a running white horse, palisade stakes and rain. **Goldenhall** is light (the default) and **Stormnight** dark.

```sh
./install.sh             # Goldenhall
./install.sh stormnight  # Stormnight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a golden title band over a pointed wooden palisade, the title in Eagle Lake. Buttons are round wooden shields with a gold boss; the close shield is painted green. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A green pennant flies from the top-left of popups; the bar has green and gold along its top. The active app gets a gold wash and a green mark.
- **Banners widget:** a golden hall on a green hill with carved horse heads on its gable; four green banners with a white horse are hoisted as high as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), riders' spears crest the ridge for each busy core, and the time is carved on a wooden board. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "hold the wall" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Goldenhall `#c8b070`, Stormnight `#161a1c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Eagle Lake (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
