# Greenhill, a Plasma 6 theme

A small, comfortable people who live in round-doored homes dug into green hills, and the long walk east that begins with a plain gold ring, as a desktop: garden green, brass, warm wood, pipe smoke, a gold glint and the cold blue of elven silver underground. **Shire** is light (the default) and **Mines** dark.

```sh
./install.sh             # Shire
./install.sh mines       # Mines; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a warm title band over rolling green hills with round doors dug into them, the title in Amarante. Buttons are round green doors with a brass knob, and the close is a plain gold ring. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A curl of pipe smoke rises at the top-right of popups; the bar has a grass line with brass under it. The active app gets a green (elven blue) wash and a gold mark.
- **Hill widget:** a green hillside of round-doored homes whose round windows glow with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), chimney smoke curling up, a gold ring turning and glinting in the sky, a lane winding east and a signpost with the load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a long walk east" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Shire `#9cc070`, Mines `#16181c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Amarante (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
