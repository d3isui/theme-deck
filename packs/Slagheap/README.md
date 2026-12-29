# Slagheap, a Plasma 6 theme

A 1971 hard-rock record built from an abandoned rock opera, as a desktop: a tall concrete pillar alone on a grey slag heap under a flat overcast sky, synth loops ticking under power chords. **Overcast** is light (the default) and **Coaldust** dark.

```sh
./install.sh             # Overcast
./install.sh coaldust    # Coaldust; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cloud-grey title band with low cinder heaps along its foot and a lone concrete post on each, the title in Hind. Buttons are cast-concrete blocks; the close mark is stencilled in rust. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A concrete post stands at the top-right of popups; the bar has slag and concrete along its top. The active app gets a grey wash and a rust mark.
- **Monolith widget:** a slag heap under drifting overcast cloud with rippling puddles, four concrete pillars rising as high as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), a loop of synth blips ticking along the bottom, and a concrete slab stencilled with the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a pillar on the hill and loops in the synth" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Overcast `#dcdede`, Coaldust `#18191b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Hind (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
