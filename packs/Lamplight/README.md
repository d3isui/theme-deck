# Lamplight, a Plasma 6 theme

An old horror poster as a desktop: a black night street, one lamp pouring a cone of light through fog onto a house, wrought-iron railings and heavy lilac capitals. **Midnight** is dark and **Fog** light. No logos, names or faces, just the vibe.

```sh
./install.sh             # Midnight
./install.sh fog         # Fog; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top with your apps centred: the launcher, your apps, the tray and a long date with the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a streetlamp by the title pouring a cone of light, with a lilac rule under it. Buttons are house windows that light up when you point at them (close glows red).
- **Panel and popups:** Popups stand behind wrought-iron railings with spear-tipped pickets, with a lamp glowing in the corner and lilac rules. The active app stands in a pool of lamplight.
- **Night Street widget:** the time in heavy lilac capitals over a foggy street; the lamp brightens with the processor and the house has a window for each reading (memory, graphics load, video memory used / total) that lights as it climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "someone is at the door" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Midnight `#0c0f0e`, Fog `#c8cec2`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Abril Fatface (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
