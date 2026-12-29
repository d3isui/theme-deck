# Redsauce, a Plasma 6 theme

A 1970s New York crime saga, as a desktop: red-checked tablecloths in a back-room trattoria, a straw-wrapped bottle with a candle in it, a long walk through a kitchen into a red-lit nightclub, gold chains and a sauce simmering all night. **Trattoria** is light (the default) and **Copa** dark.

```sh
./install.sh             # Trattoria
./install.sh copa        # Copa; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band hemmed with red gingham under a gold rule, the title in Yeseva One. Buttons are little white dinner plates with a gold rim; the close is a plate of red sauce. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A scrap of gingham sits at the top-right of popups; the bar has red and gold along its top. The active app gets a red wash and a gold mark.
- **Booth widget:** a corner booth from above: a checked tablecloth, a menu card with the time, date, load and uptime, a straw-wrapped bottle whose candle flickers, and four white plates filled with sauce to the processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a table by the stage" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Trattoria `#f4ead6`, Copa `#2a0c0e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Yeseva One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
