# Marshlight, a Plasma 6 theme

An 1861 coming-of-age novel, as a desktop: a blacksmith's boy on the cold Kent marshes, fog off the estuary, a convict among the gravestones and a decaying house where every clock was stopped and a wedding feast left under cobwebs. **Fogmarsh** is light (the default) and **Stoppedclocks** dark.

```sh
./install.sh             # Fogmarsh
./install.sh stoppedclocks# Stoppedclocks; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a fog-grey title band with cobweb threads sagging along its foot and a bead of dew in each, the title in Libre Caslon Display. Buttons are dull iron rivets; the close is a lump of red sealing wax. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A corner of cobweb hangs at the top-right of popups; the bar has a web-grey hairline over iron. The active app gets a grey wash and a candle mark.
- **Banquet widget:** a shuttered room of stopped clocks — all but one, which keeps the real time — a long table with a tiered cake under cobwebs, four candles burnt down as far as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), drifting dust and a yellowed card with the date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "fog coming in off the river" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Fogmarsh `#dce0da`, Stoppedclocks `#1e1b16`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Libre Caslon Display (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
