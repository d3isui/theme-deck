# Newborn, a Plasma 6 theme

A quiet nursery: cream muslin, blush, mint and butter yellow, with everything rounded and soft. **Nursery** is light and **Night Feed** dark, dim plum by a warm nightlight.

```sh
./install.sh             # Nursery
./install.sh nightfeed   # Night Feed; run either again to switch
./install.sh --style 1   # one all-in-one bar instead of menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar: a soft blanket-stitched pill floating at the bottom centre with the launcher, your apps, the tray and the date. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a soft rounded card with a little cloud (Nursery) or a moon and star (Night Feed) and a running stitch under the title. The buttons are sewing buttons with two thread holes (blush close, mint maximise, butter minimise) that show their symbol on hover.
- **Panel and popups:** soft cards with no outlines and a blanket-stitched bar. The focused app sits on a soft mint (or amber) cushion.
- **Little One widget:** a baby who mirrors your machine: asleep when the processor is quiet, content, a bit fussy, or needing a cuddle when it's busy, and breathing slower when asleep. Awake time is your uptime, the bottle is free memory, and the nappy is your disk.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "shh, waking up gently" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Nursery `#faece2`, Night Feed `#1e1a24`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Nunito (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
