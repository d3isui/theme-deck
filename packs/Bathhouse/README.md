# Bathhouse, a Plasma 6 theme

An early-2000s hand-drawn fantasy, as a desktop: a spirit town of red lanterns and painted gates, a towering bathhouse glowing at night across a red bridge, steam, wooden bath tokens and a little train gliding over a flooded sea. **Lantern** is dark (the default) and **Seaside** light.

```sh
./install.sh             # Lantern
./install.sh seaside     # Seaside; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a deep-teal title band with a cord strung along it and a little red paper lantern hanging every 24 px, the title in Itim. Buttons are round paper lanterns; the close lantern burns brighter red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small red lantern hangs at the top-right of popups; the bar has lantern red and gold along its top. The active app gets a red wash and a gold mark.
- **Railway widget:** a flooded sea at dusk with a little train gliding over rails just under the water, a towering bathhouse on the far shore with more windows lit as memory fills and steam curling from its chimney, and a wooden token board — processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) — under a cloth sign with the time and date. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the last train runs over the water" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Lantern `#0e1c22`, Seaside `#dceae8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Itim (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
