# Doorframe, a Plasma 6 theme

A 1950s Technicolor western, as a desktop: the dark inside of a homestead cabin framing a blinding desert of flat-topped red buttes, wind across the sage and long years of riding. **Threshold** is dark (the default) and **Butte** light — a hard blue sky over rust-red rock.

```sh
./install.sh             # Threshold
./install.sh butte       # Butte; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a title band with a low skyline of flat-topped buttes along its foot, the title in Kameron. Buttons are small cabin windows in a log frame with a slice of sky in each; the close window glows sunset red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A low sun hangs at the top-right of popups; the bar has a log beam with a rust line under it. The active app gets a rust wash and mark.
- **Porch widget:** a dark cabin doorway opening onto red buttes, the sun crossing the doorway with the hour and dust drifting by, the time burned into the lintel, the date, load and uptime chalked on the wall, and notches cut in the frame for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the long ride home" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Threshold `#22170f`, Butte `#f2e4c8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Kameron (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
