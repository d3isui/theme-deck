# Stitched, a Plasma 6 theme

A cartoon zombie-girl comic: sickly mint skin, violet hair, a hot-pink clip, chunky ink outlines, sutures running along every seam and neck bolts for buttons. **Ward** is light (the clinic) and **Graveyard** dark (blue midnight). No logos or names, just the vibe.

```sh
./install.sh             # Graveyard
./install.sh ward        # Ward; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom with a sutured seam along its top: the launcher on the left, your apps centred, the tray and the day and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an ink-outlined title with a sutured seam under it and a neck bolt on the left. Buttons are hex bolts; the close bolt turns pink when you point at it.
- **Panel and popups:** Bars and popups have thick ink outlines and a line of slanted sutures along the top. The active app gets a pink sutured seam under it.
- **Vitals widget:** a patient chart for your machine: a heart monitor that beats faster with processor load, pulse, brains (memory), bolt charge (graphics load) and bolt memory (video memory used / total), body temperature and how long it has been reanimated.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "it's alive" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Graveyard `#223a6a`, Ward `#bcd8b6`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Creepster (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
