# Millpond, a Plasma 6 theme

A 1970 debut that more or less invented heavy metal, as a desktop: an old watermill by a still black pond in dead bracken, tinted sickly pink and green, rain and a tolling bell. **Eerie** is dark (the default) and **Bracken** light.

```sh
./install.sh             # Eerie
./install.sh bracken     # Bracken; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a bruised-dark title band with dead bracken fronds curling up along its foot, the title in Junge. Buttons are little wooden mill wheels; the close wheel is bruised red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A curled frond sits at the top-right of popups; the bar has pink and green hairlines along its top. The active app gets a pink wash and a green mark.
- **Watermill widget:** a stone watermill by a black pond at a pink-green dusk, its wheel turning faster as the processor works, rain falling and mist creeping, four mill windows glowing with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) and reflected in the pond, and a weathered gatepost with the time and date. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "rain, a bell, and the riff" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Eerie `#1c161a`, Bracken `#e6dccc`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Junge (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
