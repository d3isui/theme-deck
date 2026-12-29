# Sanctum, a Plasma 6 theme

A dark action role-player at the end of the millennium, hunting a demon lord from a ruined monastery through the desert and into hell, as a desktop: carved stone panels, a gold serif, a red life orb and a blue mana orb, a belt of potions and torchlight. **Hellforge** is dark (the default) and **Sandstone** light.

```sh
./install.sh             # Hellforge
./install.sh sandstone   # Sandstone; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a dark title band over a carved stone border with gold-studded diamonds, the title in MedievalSharp. Buttons are potion flasks: blue minimises, purple maximises, red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Gold studs sit in the top corners of popups; the bar has a carved stone line along its top. The active app gets a torchlight wash and a gold mark.
- **Orbs widget:** the carved stone panel: a red life orb for memory headroom and a blue mana orb for processor headroom, their liquid rippling, the time in a gold serif over torchlight, an experience bar for the load and a belt of potion slots for graphics load, video memory (disk and swap if there's no graphics card), uptime and process count. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the torches are lit" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Hellforge `#141210`, Sandstone `#c4a676`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** MedievalSharp (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
