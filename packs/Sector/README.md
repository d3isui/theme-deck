# Sector, a Plasma 6 theme

A mercenary in a rain-dark industrial megacity that drinks a planet's glowing green lifeblood, as a desktop: riveted rust and gunmetal, pipes, a seam of glowing green and buttons like little orbs of crystallised power. **Glow** is dark (the default) and **Steel** light. Starts as style 2.

```sh
./install.sh             # Glow
./install.sh steel       # Steel; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a gunmetal title band over a riveted rust plate and a glowing green seam, the title in Quantico. Buttons are glowing orbs in steel sockets: blue minimises, green maximises and red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a green seam along their top; the bar has a rust line with green under it. The active app gets a green wash and mark.
- **Slots widget:** a gunmetal equipment panel: the time on a riveted plate and a steel bar of five linked slots holding glowing orbs, each as bright as its reading — processor, memory, graphics load, video memory used / total (disk and swap if there's no graphics card) and the load. An action gauge fills and flashes over and over, and a limit gauge fills with the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the reactor hums" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Glow `#161a1c`, Steel `#6c7478`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Quantico (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
