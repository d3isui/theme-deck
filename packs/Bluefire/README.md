# Bluefire, a Plasma 6 theme

The fourth year at a school of witchcraft, as a desktop: a rough stone goblet burning with blue-white flame that spits out names on scraps of parchment, a dragon's nest, a cold black lake and a hedge maze that shifts in the dark. **Goblet** is dark (the default) and **Hedgemaze** light.

```sh
./install.sh             # Goblet
./install.sh hedgemaze   # Hedgemaze; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a night-stone title band with tongues of blue-white flame licking up from a stone ledge along its foot, the title in Kalnia. Buttons are rough stone roundels; the close roundel burns brighter. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small blue flame burns at the top-right of popups; the bar has a stone line with a blue one under it. The active app gets a blue wash and mark.
- **Goblet widget:** a great stone goblet of blue-white fire that dances and flares higher as the processor works, now and then flashing red, with singed parchment slips for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) and a larger slip for the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "three names drawn from the flame" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Goblet `#12141c`, Hedgemaze `#e8e0c8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Kalnia (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
