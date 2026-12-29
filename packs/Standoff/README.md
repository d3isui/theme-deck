# Standoff, a Plasma 6 theme

Three gunslingers chasing buried gold through a war-torn frontier, ending in a three-way duel in a circular cemetery, as a desktop: an Italian-made poster of scorched yellow-orange, flat black silhouettes, cracked desert, cartridge belts and a chiming pocket watch. **Noon** is light (the default) and **Cemetery** dark.

```sh
./install.sh             # Noon
./install.sh cemetery    # Cemetery; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sun-scorched title band over a leather cartridge belt, the title in Smokum. Buttons are spiked brass spur rowels; the close rowel is stained red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A poncho stripe crosses the top of popups, and the bar has red and yellow along its top. The active app gets an orange wash and a red mark.
- **Circle widget:** the duel from above: a ring of stones in a cemetery, three black silhouettes each with a draw meter for processor, memory and graphics load, an open pocket watch with real hands, blowing dust, and a bill with video memory used / total (disk and swap if there's no graphics card), load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "three ways to split it" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Noon `#e89c3c`, Cemetery `#241c1a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Smokum (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
