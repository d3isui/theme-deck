# Wintergate, a Plasma 6 theme

A 1950 children's fantasy, as a desktop: four children step through a heavy wardrobe of fur coats in an old country house and come out into a snowbound wood held in an endless winter, a lone iron lamp burning among the trees. **Frost** is light (the default) and **Nightwood** dark.

```sh
./install.sh             # Frost
./install.sh nightwood   # Nightwood; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a snow-white title band with small snow-laden firs along its foot on a drift, the title in Prata. Buttons are round brass wardrobe knobs set in walnut; the close knob has a red berry centre. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small lamp glows at the top-right of popups; the bar has pine green and lamp gold along its top. The active app gets a pine wash and a berry mark.
- **Wardrobe widget:** an open walnut wardrobe looking through the coats onto a snowbound wood at dusk with a lone lamp and falling snow; the four coats are frosted up from the hem to processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and the time, date, load and uptime are carved into its crest. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "mind the coats on the way through" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Frost `#e8eef2`, Nightwood `#10162a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Prata (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
