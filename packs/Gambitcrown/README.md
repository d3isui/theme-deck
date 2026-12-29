# Gambitcrown, a Plasma 6 theme

A 2000s mecha rebellion, as a desktop: an exiled prince playing a nation like a chessboard, an empire in royal purple and gold, masked rebels, giant knightly machines and every plan three moves ahead. **Imperial** is dark (the default) and **Ivory** light.

```sh
./install.sh             # Imperial
./install.sh ivory       # Ivory; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a royal title band with two rows of chequerboard squares along its foot under a gold hairline, the title in Rozha One. Buttons are gold coins stamped with a little crown; the close coin is crimson. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A tiny chequer of purple and gold sits at the top-right of popups; the bar has gold and royal purple along its top. The active app gets a gold wash and a purple mark.
- **Board widget:** a purple-and-onyx chessboard edged in gold, four ivory pieces advancing up their files as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) rise toward a lone black king, a gold glint sweeping the board, and the time in a royal serif with the date, load and uptime on a gold plaque. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "three moves ahead, always" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Imperial `#1a1226`, Ivory `#f0e8da`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rozha One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
