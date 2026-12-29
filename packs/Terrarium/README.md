# Terrarium, a Plasma 6 theme

A sealed glass jar of moss and ferns, as a desktop: vivid chartreuse moss, fern greens, a glass rim with a highlight, beads of condensation in the corners and moss hugging the bottom of every popup. **Jar** is dark and **Mist** light. Chartreuse and green were both thin across the deck; this one is alive.

```sh
./install.sh             # Jar
./install.sh mist        # Mist; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a fern-green title band with a centred title in Bricolage Grotesque, a glass glint on the left, beads of condensation on the right and a cushion of moss along its foot. Buttons are glass beads (clay red to close, chartreuse and clear for the rest).
- **Panel and popups:** Popups have a glass rim with a glint in the top-left corner, condensation in the top-right and a cushion of chartreuse moss along the bottom. The bar keeps to the glass rim along its top edge. The active app gets a mossy wash with a cushion of moss under it.
- **Jar widget:** the clock in heavy Bricolage Grotesque over a sealed glass jar where four plants grow from a moss cushion, each as tall as its reading: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Now and then a drop slides down the inside of the glass. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "sealed and growing" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Jar `#1f3a22`, Mist `#7d9a4a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bricolage Grotesque (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
