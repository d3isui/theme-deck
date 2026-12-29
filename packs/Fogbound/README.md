# Fogbound, a Plasma 6 theme

A small country town on a foggy night, where the old TV comes on by itself: hazard yellow and black, test-card colour bars, houndstooth, CRT corners and knob buttons. **Daytime** is light (yellow haze) and **Static** dark. No logos or names, just the vibe.

```sh
./install.sh             # Daytime
./install.sh static      # Static; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with a colour-bar strip: the launcher on the left, your apps centred, the tray and the date and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a block of test-card colour bars by the title and a heavy rule under it. Buttons are TV knobs; the close knob has a red dot.
- **Panel and popups:** Bars and popups have CRT-rounded corners, a thick outline, a thin colour-bar strip along the top and faint houndstooth behind. The active app gets a yellow tile.
- **Late Show widget:** an old CRT set. The static thickens with processor load (test-card bars show through when it's quiet), the channel is the hour, and underneath runs tonight's forecast: fog (memory), static (processor), signal (graphics load) and tape (video memory used / total).
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "tuning in" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Daytime `#ffd800`, Static `#121110`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Archivo Black (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
