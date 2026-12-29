# Bounty, a Plasma 6 theme

The closing years of the frontier, as a desktop: a bounty hunter riding through red-rock country at sundown, tacked-up wanted posters, twisted hemp rope, brass conchos, dust and a hard sundown orange. **Poster** is light, aged sepia paper (the default), and **Campfire** dark.

```sh
./install.sh             # Poster
./install.sh campfire    # Campfire; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps by name, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sepia title band over a twisted hemp rope with a binding every 24 pixels, the title in the woodtype Sancreek. Buttons are scalloped brass conchos; the close one has a bandana-red centre. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups are tacked up with a brass tack in each top corner; the bar has a rope line along its top. Apps are listed by name, and the active one gets a sundown wash and mark.
- **Wanted widget:** a wanted poster: a slab WANTED header over the time, a woodcut of mesas under a sundown, a reward for the memory in use, and handbill particulars for processor, graphics load, video memory used / total (disk and swap if there's no graphics card), load, uptime and date. A tumbleweed rolls past. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "ride out at sundown" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Poster `#c8a46c`, Campfire `#2a1e18`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sancreek (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
