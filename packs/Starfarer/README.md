# Starfarer, a Plasma 6 theme

A space opera from the days of an ancient galactic republic, as a desktop: a battered freighter, a desert world under two suns, star charts on a holo table, brass console frames and soft cyan holograms. **Hyperspace** is dark (the default), navy with star streaks, and **Dunesea** light, sun-bleached sand and rust.

```sh
./install.sh             # Hyperspace
./install.sh dunesea     # Dunesea; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a navy title band over a brass rail with streaks of hyperspace light, the title in Turret Road. Buttons are brass-collared holo emitters glowing cyan; close glows sunset orange. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A brass corner bracket sits at the top left of popups; the bar has a brass line with cyan under it. The active app gets a cyan wash and a brass mark.
- **Holo widget:** a holo table aboard an old freighter: a cone of cyan light from a brass emitter up to a spinning planet with orbit rings, four moons that grow brighter with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), the time flickering in the projection, brass-framed readouts and hyperspace streaks behind. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "jumping to lightspeed" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Hyperspace `#101828`, Dunesea `#d8bc8c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Turret Road (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
