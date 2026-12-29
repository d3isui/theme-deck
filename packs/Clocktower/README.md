# Clocktower, a Plasma 6 theme

A mid-80s time-travel comedy, as a desktop: a stainless sports car with glowing segment displays on the dash, twin trails of fire on the tarmac, a 1950s town square with a stopped courthouse clock, a bolt of lightning and plenty of neon. **Eightyfive** is dark (the default) and **Fiftyfive** light — a pastel 50s town square.

```sh
./install.sh             # Eightyfive
./install.sh fiftyfive   # Fiftyfive; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a night title band with twin trails of fire along its foot and a small lightning bolt flashing over every 24 px, the title in Kumar One. Buttons are little clock faces; the close clock has a red rim. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Three tiny segment displays in red, green and amber sit at the top-right of popups; the bar has fire orange and neon magenta along its top. The active app gets an amber wash and a fire mark.
- **Circuits widget:** a town-square clock tower at night with a real clock face under a neon sky, struck by lightning every so often; below, a stainless dash of three glowing segment rows in red, green and amber for the date, time, uptime and load, and bar meters for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "right on time, give or take thirty years" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Eightyfive `#140f1e`, Fiftyfive `#f2e6d0`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Kumar One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
