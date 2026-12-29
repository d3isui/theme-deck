# Barrow, a Plasma 6 theme

A cold northern province of pine, snow and burial mounds, where dragons have come back, as a desktop: smoke-grey and silver, worn iron, a thin ornate compass line, and three vital colours: health red, magic blue and stamina green. **Tomb** is dark (the default) and **Smoke** light, the pale silver-grey of a winter sky.

```sh
./install.sh             # Tomb
./install.sh smoke       # Smoke; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a smoke-grey title band over a double compass line with a small lozenge every 24 pixels, the title in carved small capitals (Marcellus SC). Buttons are silver-edged lozenges; close glows health red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a single compass lozenge at the top centre; the bar has a double silver line along its top. The active app gets a silver wash and mark.
- **Stars widget:** a night sky over a northern ridge: a compass line over the time, four constellations whose stars brighten with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), a faint aurora, and stamina, health and magic bars for processor, memory and load headroom. The stars twinkle. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the mounds are waking" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Tomb `#1c1d1e`, Smoke `#8c9094`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Marcellus SC (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
