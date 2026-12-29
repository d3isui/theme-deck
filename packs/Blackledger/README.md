# Blackledger, a Plasma 6 theme

A 2000s psychological thriller, as a desktop: a battle of wits at midnight, a quiet desk, rain on the window, a candle, an old ledger in a careful gothic hand and a choir swelling. **Midnight** is dark (the default) and **Vellum** light.

```sh
./install.sh             # Midnight
./install.sh vellum      # Vellum; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title band with a ruled ink line along its foot and an ink drip falling every 24 px, the title in UnifrakturMaguntia. Buttons are wax seals; the close seal is oxblood. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small oxblood seal sits at the top-right of popups; the bar has oxblood and ink along its top. The active app gets an oxblood wash and a candle-gold mark.
- **Ledger widget:** a desk at midnight with rain running down the window and a flickering candle, an open ledger with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) written in a gothic hand and an oxblood tally under each, the date, load and uptime as the day's entry, and a brass desk clock with a sweeping red second hand. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "every move written down in advance" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Midnight `#121012`, Vellum `#eae0c8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** UnifrakturMaguntia (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
