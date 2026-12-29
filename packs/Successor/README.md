# Successor, a Plasma 6 theme

Two stories of one family half a century apart, as a desktop: a boy arriving by steamship into a sepia harbour and growing up on a tenement street hung with festival lanterns, and his son ruling alone from a cold lakeside house. **Sepia** is light (the default) and **Lakeside** dark.

```sh
./install.sh             # Sepia
./install.sh lakeside    # Lakeside; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sepia title band with a string of red, white and green festival lanterns, the title in EB Garamond. Buttons are oval cameo frames in old gold; the close cameo is framed in red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Photo-album corners hold the top of popups; the bar has red, white and green along its top. The active app gets a sepia wash and a red mark.
- **Album widget:** an old family album page: three sepia photographs in paper corners — a steamship arrival, a festival street whose lanterns glow with the processor, and a frozen lake — captioned with memory, processor and graphics load, plus video memory used / total (disk and swap if there's no graphics card), load and uptime in ink. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a new world" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Sepia `#c4a478`, Lakeside `#1a2028`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** EB Garamond (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
