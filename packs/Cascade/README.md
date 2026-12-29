# Cascade, a Plasma 6 theme

A physicist's first day at a vast desert research complex, when an experiment goes very wrong, as a desktop: beige and blue-grey institutional walls, yellow-and-black hazard stripes, an orange hazard suit with an amber HUD, an underground tram and an alien green glow. **Facility** is light (the default) and **Borderworld** dark. Starts as style 2.

```sh
./install.sh             # Facility
./install.sh borderworld # Borderworld; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a beige title band over yellow-and-black hazard tape, the title in Sarpanch. Buttons are orange hazard-suit badges; the close badge is striped with hazard tape. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A length of hazard tape crosses the top-right corner of popups, and the bar has hazard yellow along its top. The active app gets an orange wash and mark.
- **Hev widget:** a beige facility monitor: a stencilled sector sign with the time, a tram map that lights a station per busy core, a sample chamber where a green beam brightens with the load, and an amber suit HUD with health (memory headroom), suit power (processor headroom) and graphics load with video memory (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the test chamber is ready" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Facility `#8c9aa8`, Borderworld `#1a1626`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sarpanch (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
