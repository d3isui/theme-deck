# Pawprint, a Plasma 6 theme

A little black-and-tan dog on the couch, as a desktop: glossy black fur, warm tan eyebrows and muzzle, huge radar ears, a cream chest, soft grey blankets, paw prints everywhere and a bone for good behaviour. **Couch** is light and **Nap** dark.

```sh
./install.sh             # Couch
./install.sh nap         # Nap; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a pair of big black-and-tan ears peeking over the title, with a tan collar rule under it. Buttons are paw prints (red to close) that press down when you point at them.
- **Panel and popups:** Bars and popups carry a faint trail of paw prints; popups have a tan collar along the top, a bone in one corner and a paw in another. The active app gets a collar.
- **Pup Status widget:** a little black-and-tan dog whose ears perk straight up as the processor gets busy and flop when it's quiet (it blinks, too), with everything reported in dog: zoomies (processor), belly (memory), squeaky toy (graphics load), toy box (video memory used / total) and how long it's been awake.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "getting off the couch…" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Couch `#9a9a9e`, Nap `#1e1a18`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Mali (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
