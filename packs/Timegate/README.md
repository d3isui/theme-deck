# Timegate, a Plasma 6 theme

A sixteen-bit adventure that hops between eras through swirling blue gates, as a desktop: a great clock face, brass gears and pendulums, a glowing pendant, festival colours and the cold blue of a ruined future. **Fair** is light (the default), parchment and brass, and **Gate** dark, the deep blue time-stream. Starts as style 2.

```sh
./install.sh             # Fair
./install.sh gate        # Gate; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a parchment title band over a rack of brass gear teeth, the title in Fondamento. Buttons are teardrop pendants in brass settings; close glows festival red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small brass gear sits in the top-right corner of popups; the bar has a brass line with a blue one under it. The active app gets a blue wash and mark.
- **Clock widget:** a great clock face with real hands and Roman numerals in front of a slowly swirling time gate, a swinging pendulum, and four lamps along a timeline that glow with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the bell is ringing" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Fair `#d8b878`, Gate `#141a3c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Fondamento (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
