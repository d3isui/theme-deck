# Culdesac, a Plasma 6 theme

A scrappy cartoon summer at the end of the street, as a desktop: a flat bright-blue sky, wobbly hand-drawn ink lines, a cinder block, an old tyre, a rattling shopping cart and jawbreakers the size of your fist. **Summer** is light and **Streetlight** dark. No logos, names or characters, just the vibe.

```sh
./install.sh             # Summer
./install.sh streetlight # Streetlight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a little shopping cart full of jawbreakers by the title over a wobbly ink line. Buttons are jawbreakers (red to close, yellow and green for the rest).
- **Panel and popups:** Bars and popups are outlined in wobbly hand-drawn ink; popups have a jawbreaker in one corner and a cinder block in another. The active app gets a squiggly red underline.
- **Candy Stand widget:** drawn in ink that keeps wobbling like hand-drawn animation: the time on a hand-painted sign, and a jar of jawbreakers for processor, memory, graphics load and video memory used / total, one candy for every ten percent.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "a scheme is brewing" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Summer `#2896e6`, Streetlight `#16244a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Gochi Hand (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
