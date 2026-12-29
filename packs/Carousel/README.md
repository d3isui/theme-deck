# Carousel, a Plasma 6 theme

A 1951 novel of a restless teenager's three days loose in New York before Christmas, as a desktop: a red hunting cap worn backwards, cold hotel rooms, the ducks on the frozen pond in the park and a carousel turning in the rain. **Redcap** is light (the default) and **Rainpark** dark.

```sh
./install.sh             # Redcap
./install.sh rainpark    # Rainpark; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band with the scalloped red edge of a carousel canopy along its foot and a little bulb in every scallop, the title in Rokkitt. Buttons are striped canopy tops seen from above; the close one is all red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Three gold bulbs glow at the top-right of popups; the bar has canopy red and gold along its top. The active app gets a red wash and a gold mark.
- **Roundabout widget:** a carousel in a rainy park with a red-and-cream canopy and chaser bulbs, four painted horses going round and riding up their poles as high as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a ticket booth with a red hunting cap hung on its corner showing the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "round and round in the rain" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Redcap `#f0e8d6`, Rainpark `#16181e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rokkitt (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
