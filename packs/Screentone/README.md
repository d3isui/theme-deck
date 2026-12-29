# Screentone, a Plasma 6 theme

A manga-ink cover as a desktop: hard black and white with one cold ice-blue, halftone dot shading fading in from the edges, a horned mask and sharp slash marks. **Ink** is dark and **Paper** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Ink
./install.sh paper       # Paper; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** two horns by the title over a band of halftone dots and a hard ink rule. Buttons are slashed parallelograms that ink in solid when you point at them.
- **Panel and popups:** Popups have hard square ink edges, halftone dots fading in along the bottom and three slash marks in the top-right corner. The active app is inked in solid.
- **Tone widget:** the time in heavy ink beside slash marks, then processor, memory, graphics load and video memory used / total as strips shaded with screentone dots that swell from nothing to solid as far as each reading reaches.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "inking the page" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Ink `#0a0a0c`, Paper `#b8cce2`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Dela Gothic One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
