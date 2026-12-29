# Concave, a Plasma 6 theme

The boxy sixteen-bit console, as a desktop: slate and ash greys, vent ribs, a deep purple slider and the dished lavender keys beside the round purple ones. **Slate** is dark (the default) and **Ash** light.

```sh
./install.sh             # Slate
./install.sh ash         # Ash; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, the desktops, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a slate title band with vent ribs along its upper edge and a purple foot, the title in heavy Exo 2. Minimise and maximise are tilted, dished lavender keys; close is a round purple key. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have vent ribs across the top and a purple slider mark in the corner; the bar has a purple line along its top edge. The active app gets a lavender wash with a mark under it.
- **Vents widget:** the console seen from above: the clock in heavy Exo 2 over a slate slab with four banks of vent ribs that fill purple from the bottom as far as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), a purple power slider and a lavender reset key. Now and then a soft lavender light sweeps the vents. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "slide to power" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Slate `#2b2a33`, Ash `#4b4b52`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Exo 2 (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
