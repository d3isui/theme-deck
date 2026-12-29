# Promqueen, a Plasma 6 theme

A 1994 alt-rock record of fury and grief behind a pageant sleeve, as a desktop: a rhinestone tiara, red roses, a satin sash, flashbulbs and loud-quiet-loud guitars. **Corsage** is light (the default) and **Afterparty** dark.

```sh
./install.sh             # Corsage
./install.sh afterparty  # Afterparty; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a blush-pink title band with a gold tiara line along its foot and a rhinestone at every point, the title in Courgette. Buttons are rhinestones; the close stone is ruby. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A rhinestone glints at the top-right of popups; the bar has rose and gold along its top. The active app gets a pink wash and a gold mark.
- **Tiara widget:** a rhinestone tiara on pink satin beside red roses, flashbulbs popping and glitter drifting, four big stones sparkling brighter and redder with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a satin sash with the time and date. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "flashbulbs, then the guitars" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Corsage `#f8eaee`, Afterparty `#1a1218`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Courgette (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
