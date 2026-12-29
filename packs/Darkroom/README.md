# Darkroom, a Plasma 6 theme

An early-2000s Brazilian crime saga told by a young photographer, kept to its colour and its camera, as a desktop: a sun-blasted hillside of stacked, brightly painted houses, saturated 70s colour, football in a dusty street and photographs coming up in a red-lit darkroom. **Sunburnt** is light (the default) and **Safelight** dark.

```sh
./install.sh             # Sunburnt
./install.sh safelight   # Safelight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sun-yellow title band with a hillside of little painted houses along its foot, the title in Chivo. Buttons are camera lenses with a glass eye; the close lens glints red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A strip of film sprocket holes runs along the top-left of popups; the bar has terracotta and turquoise along its top. The active app gets a terracotta wash and a turquoise mark.
- **Contact widget:** a contact sheet drying under a red safelight: four frames of a sunny hillside of painted houses, each developed as far as its reading — processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) — with the time, date, load and uptime in grease pencil on the margin and a drip falling from the corner. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one more roll before dark" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Sunburnt `#f4e0b2`, Safelight `#1c0806`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Chivo (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
