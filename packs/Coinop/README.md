# Coinop, a Plasma 6 theme

A street-fighting cabinet in a smoky early-nineties arcade, as a desktop: black laminate, a backlit marquee with chasing bulbs, coin-door orange, convex push-buttons in red, blue and yellow and a hot yellow lifebar. **Cabinet** is dark (the default) and **Marquee** light.

```sh
./install.sh             # Cabinet
./install.sh marquee     # Marquee; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a marquee title band edged with a coin-door stripe and a row of chasing bulbs, the title in heavy Black Han Sans. Buttons are convex arcade push-buttons: yellow minimises, blue maximises and red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a coin-door stripe along their top; the bar has a yellow lifebar line with red under it. The active app gets a yellow wash and mark.
- **Round widget:** an attract screen between rounds: yellow lifebars for processor and memory facing off around a round-timer clock, each with a red drain that catches up a beat later, a world map where a plane flies a dashed route, a scoreboard for graphics load, video memory used / total (disk and swap if there's no graphics card) and the load, and a blinking INSERT COIN. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "insert coin" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Cabinet `#18141e`, Marquee `#d8402c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Black Han Sans (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
