# Relay, a Plasma 6 theme

A space opera about assembling a crew for a mission nobody comes back from, as a desktop: deep space black and steel blue, the orange holographic glow of a wrist-mounted tool, cut corners, and a conversation wheel where blue is the kind answer and red the hard one. **Galaxy** is dark (the default) and **Station** light.

```sh
./install.sh             # Galaxy
./install.sh station     # Station; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a steel title band with cut corners over a thin orange holo line, the title in Electrolize. Buttons are holographic hexagons, orange outlines with red for close; pointing at one fills it. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have cut corners with bright holo ticks; the bar has an orange line along its top. The active app gets an orange wash and mark.
- **Wheel widget:** a conversation wheel of six options, each filling outward with processor, memory, graphics load, video memory used, disk and system load (with disk and swap, temperature and load in their place without a graphics card), around the clock in the hub. The highlight drifts from option to option as if someone were deciding what to say. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "assemble the crew" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Galaxy `#070b16`, Station `#1d3a6b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Electrolize (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
