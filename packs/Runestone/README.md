# Runestone, a Plasma 6 theme

A father and son carrying ashes to the highest peak of a frozen Norse world, as a desktop: frost blue and slate, carved knotwork, runes that glow with a cold blue light and one hard streak of blood red. **Frost** is dark (the default) and **Snow** light.

```sh
./install.sh             # Frost
./install.sh snow        # Snow; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a slate title band over a plaited knotwork border and a blood-red line, the title in Germania One. Buttons are hexagonal rune-stones that glow frost blue; the close stone glows red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a knotwork band along their top; the bar has a frost line and a red line. The active app gets a frost wash and mark.
- **Stone widget:** a carved standing stone with the time cut into it and four runes that glow as brightly as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), above a blood-red load meter. Snow drifts past. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "to the highest peak" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Frost `#1a222c`, Snow `#5c6c7c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Germania One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
