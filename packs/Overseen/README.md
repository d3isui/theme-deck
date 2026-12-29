# Overseen, a Plasma 6 theme

A 1949 dystopian novel, as a desktop: a grey city of crumbling flats and giant ministry pyramids, posters of a watching face on every landing, a screen in every room that cannot be switched off, ration coupons and one secret diary. **Ministry** is dark (the default) and **Ration** light — newsprint grey.

```sh
./install.sh             # Ministry
./install.sh ration      # Ration; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a concrete-grey title band with a hard red rule along its foot and a small open eye every 24 px, the title in Pathway Gothic One. Buttons are square speaker grilles bolted to the wall; the close grille is alarm red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small eye watches from the top-right of popups; the bar has a red rule along its top. The active app gets a grey wash and a red mark.
- **Wallscreen widget:** a screen in a concrete wall where a huge grey eye looks slowly about the room and blinks, a red banner with the time and date, and a bulletin of production figures for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), every one triumphantly ahead of target. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the screen is always on" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Ministry `#1e1f20`, Ration `#d4d2c8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Pathway Gothic One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
