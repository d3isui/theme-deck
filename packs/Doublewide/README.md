# Doublewide, a Plasma 6 theme

Three tough sisters from the trailer park, as a desktop: mustard-yellow siding, a patch of lawn green, red polka dots on white, a powder-blue crop top, brown belts with big square buckles, and hair in blonde, curly red and electric blue. **Siding** is light and **Porchlight** dark. Inspired by a classic cartoon cul-de-sac, but no logos, names or characters, just the vibe.

```sh
./install.sh             # Siding
./install.sh porchlight  # Porchlight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a mustard-siding title bar with a brown belt along its bottom edge, a square buckle and a cluster of polka dots. Buttons are hearts (red to close, blonde and electric blue for the rest).
- **Panel and popups:** Popups have three hair-colour stripes across the top, polka dots in one corner and a studded belt with a square buckle along the bottom. The active app gets a powder-blue patch with a red underline.
- **Belt Notches widget:** mustard siding over a strip of lawn, a white polka-dot card with the time in loopy script, and a studded belt for processor, memory, graphics load and video memory used / total, dyed in one of the three hair colours up to a square buckle that slides along as each reading climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "out back by the trailers" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Siding `#4f9a4a`, Porchlight `#2e2614`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Pacifico (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
