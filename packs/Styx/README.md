# Styx, a Plasma 6 theme

Fighting your way out of the underworld, again and again, as a desktop: blood crimson and ink black, a gold Greek key running round everything, heavy ink outlines and blessings in the colours of the gods. **Tartarus** is dark (the default) and **Elysium** light, its gold-green fields.

```sh
./install.sh             # Tartarus
./install.sh elysium     # Elysium; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a crimson (gold) title band over a gold Greek key on ink, the title in wide, carved Julius Sans One. Buttons are gold-rimmed discs of ink with gold marks; the close one burns crimson. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have heavy ink outlines and the Greek key along their top and foot; the bar has a gold line along its top. The active app gets a crimson wash and a gold mark.
- **Boons widget:** a card of blessings framed in gold and the Greek key: the clock and four boons in the colours of the gods, each with an emblem, a level and a bar for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Embers drift up from the foot. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "once more" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Tartarus `#3a0a12`, Elysium `#5e7f3e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Julius Sans One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
