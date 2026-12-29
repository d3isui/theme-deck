# Vigilante, a Plasma 6 theme

A masked vigilante and an agent of chaos fighting over a rotten city, as a desktop: gunmetal skyscrapers at night, a building on fire, shattered glass, smoke and a searchlight scraping the clouds. **Midnight** is dark (the default) and **Steel** light, the same city by day.

```sh
./install.sh             # Midnight
./install.sh steel       # Steel; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a night-blue title band over a city skyline with lit windows and one tower burning, the title in tall Big Shoulders Display. Buttons are armour plates cut at sharp angles; the close one glows with fire. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A crack runs across the glass at the top-right of popups; the bar has a steel line with fire under it and a processor graph. The active app gets a fire wash and mark.
- **Skyline widget:** a night city from a rooftop: towers that light as many windows as memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and load, a burning building whose fire grows with the processor, and a searchlight sweeping the low clouds, under the time in tall capitals. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the city never sleeps" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Midnight `#0e141c`, Steel `#7a8694`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Big Shoulders Display (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
