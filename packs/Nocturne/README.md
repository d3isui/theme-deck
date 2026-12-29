# Nocturne, a Plasma 6 theme

An early-2000s drama of a concert pianist who survives a long war hidden in a ruined city, told through its music and its quiet, as a desktop: ivory and ebony keys, grey winter light, snow, a single candle and a piano found in an empty house. **Ivory** is light (the default) and **Moonlit** dark.

```sh
./install.sh             # Ivory
./install.sh moonlit     # Moonlit; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an ivory title band with a strip of keyboard along its foot under a red felt line, the title in Yrsa. Buttons are small upright keys; the close key has a red felt strip. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Two small notes sit at the top-right of popups; the bar has an ebony line with red felt under it. The active app gets a soft wash and a red mark.
- **Fallboard widget:** a piano keyboard in winter light with a sheet of music on the stand, one stave each for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) written as a short phrase that rises with the reading; keys go down one at a time for each busy core, snow drifts past a tall window and a candle burns beside the time and date. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "play it softly" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Ivory `#e8e2d4`, Moonlit `#12161e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Yrsa (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
