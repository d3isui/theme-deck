# Twinsun, a Plasma 6 theme

The first chapter of a 70s space saga, as a desktop: a farm boy on a desert world of white domes and tall moisture towers watching two suns set, a rusty freighter and the jump into a sky of streaking stars. **Dunes** is light (the default) and **Lightspeed** dark.

```sh
./install.sh             # Dunes
./install.sh lightspeed  # Lightspeed; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sand-pale title band with low dunes along its foot and two small suns over each, the title in Khand. Buttons are white desert domes with a round doorway; the close door glows orange. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Two small suns sit at the top-right of popups; the bar has dune and sun-orange lines along its top. The active app gets a sun wash and an orange mark.
- **Binary widget:** a desert homestead with two suns sinking toward the dunes as the evening comes on, white domes, heat shimmer, and four tall moisture towers whose water gauges fill to processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card); a sun-bleached console holds the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "two suns going down over the dunes" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dunes `#eedcb8`, Lightspeed `#0a0c14`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Khand (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
