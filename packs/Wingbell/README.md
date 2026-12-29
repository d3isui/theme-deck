# Wingbell, a Plasma 6 theme

A 1940s small-town Christmas picture, as a desktop: snow falling on a main street of lit shop windows, a footbridge over a cold river, a little savings office with its ledgers and a tree hung with small bells. **Snowfall** is dark (the default) and **Evergreen** light — cream card, pine and holly.

```sh
./install.sh             # Snowfall
./install.sh evergreen   # Evergreen; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a night-blue title band with a pine garland swagged along its foot and a gold bell hanging in every swag, the title in Mountains of Christmas. Buttons are small gold bells that tip when you hover; the close bell wears a holly-red bow. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A cluster of holly berries sits at the top-right of popups; the bar has pine and gold along its top. The active app gets a gold wash and a holly mark.
- **Mainstreet widget:** a snowy main street at night under a town clock, shop windows lighting up as memory fills, a tree by the corner hung with one gold bell per processor core — now and then one rings and swings — and a ledger card of processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "every window lit tonight" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Snowfall `#141a2c`, Evergreen `#f4ecdc`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Mountains of Christmas (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
