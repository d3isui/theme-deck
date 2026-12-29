# Blockfaded, a Plasma 6 theme

A 1994 Queens rap debut, as a desktop: a faded sepia photo printed over identical brick tower blocks, a bridge in the haze, cassette tapes and park benches. **Sepia** is light (the default) and **Courtyard lights** dark.

```sh
./install.sh             # Sepia
./install.sh courtyard   # Courtyard; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a faded-sepia title band with a row of identical brick tower blocks along its foot, the title in Schibsted Grotesk. Buttons are brass subway tokens; the close token is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A tiny tower block sits at the top-right of popups; the bar has brick and window light along its top. The active app gets a brick wash and a window-light mark.
- **Projects widget:** faded sepia tower blocks with a hazy bridge behind, four towers standing as tall as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) with windows lighting up as memory is used, a slow double-exposure fade, and a cassette with the time and date on its label and its reels turning. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "everything seen from the bench" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Sepia `#e8dcc6`, Courtyard `#1e1814`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Schibsted Grotesk (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
