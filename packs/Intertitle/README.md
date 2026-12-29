# Intertitle, a Plasma 6 theme

A silent picture from the late 1920s, as a desktop: black title cards in thin ornamental frames, silvery nitrate flicker, a moonlit marsh, a trolley ride into a dazzling city and a fairground at night. **Nitrate** is dark (the default) and **Daybreak** light — the amber tint of an early-morning reel.

```sh
./install.sh             # Nitrate
./install.sh daybreak    # Daybreak; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a title band edged like an intertitle card, a double hairline with a small diamond every 24 px, the title in Della Respira. Buttons are small framed cards with clipped corners; the close card is tinted deeper. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups get a thin inset frame line top and bottom; the bar has a double silver hairline. The active app gets a silver wash and mark.
- **Reel widget:** a black title card in a double frame with corner flourishes, the time lettered large and the date below like a caption; under it a strip of film runs sideways, each frame a meter — processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) — with gentle flicker, dust and a drifting scratch. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "and then, the morning" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Nitrate `#141312`, Daybreak `#ecdcbc`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Della Respira (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
