# Monolith, a Plasma 6 theme

The black slab of the early two-thousands, as a desktop: matte black plastic cut with fine grooves, a cold blue light along its edge and the deep blue of its start-up screen. **Matte** is dark (the default) and **Silver** light, after the slimmer model, on deep blue.

```sh
./install.sh             # Matte
./install.sh silver      # Silver; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps by name, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a matte black (silver) title band with fine grooves along its top edge and a blue light along its foot, the title in wide, airy Lexend Exa. Buttons are flat switches with a lit edge: blue for minimise and maximise, red to close. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have fine grooves across the top; the bar has a blue light along its top edge. Apps are listed by name, and the active one gets a blue wash with a thin blue mark.
- **Towers widget:** four translucent towers rise from a dark blue grid, each as tall as its reading: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with the clock in wide Lexend Exa above them. Motes of light drift slowly upwards. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a quiet, wide-lettered splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Matte `#05070f`, Silver `#0e1a46`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Lexend Exa (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
