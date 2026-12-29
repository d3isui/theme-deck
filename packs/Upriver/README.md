# Upriver, a Plasma 6 theme

A late-70s war epic that turns into a fever dream, as a desktop: a patrol boat pushing up a jungle river into the dark, palm lines black against an orange-red sky, helicopters in silhouette and coloured smoke drifting through the trees. **Dusk** is dark (the default) and **Delta** light — hazy khaki-green river daylight.

```sh
./install.sh             # Dusk
./install.sh delta       # Delta; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a burnt-orange title band with a black jungle line along its foot and a palm leaning out every 24 px, the title in League Gothic. Buttons are low round suns crossed by a thin black line; the close sun burns red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A puff of coloured smoke drifts at the top-right of popups; the bar has an ember line along its top. The active app gets an ember wash and a sun-gold mark.
- **River widget:** a jungle river at dusk under a huge low sun, black palms on both banks, a small patrol boat nosing upstream, helicopters crossing in silhouette (one for each busy core) and coloured smoke rising; the time is stencilled large, and the boat's instrument plate gives processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "further in, past the last outpost" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dusk `#1e120c`, Delta `#dad4b8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** League Gothic (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
