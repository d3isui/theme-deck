# Scythe, a Plasma 6 theme

A ghoulish cartoon about two kids who won a bet against death itself, as a desktop: a grungy sprayed lime backdrop, a tattered black robe with a red lining, bone white, a steel scythe blade and skulls. **Limbo** is light and **Underworld** dark. No logos, names or characters, just the vibe.

```sh
./install.sh             # Limbo
./install.sh underworld  # Underworld; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a scythe by the title over red and black rules. Buttons are little round dots that turn into skulls when you point at them (a red one for close).
- **Panel and popups:** Bars and popups are sprayed with lime speckles; popups have a red lining rule, a skull in the corner and the robe's tattered hem along the bottom. The active app gets the red lining.
- **Graveyard widget:** the time carved on a big headstone ("here lies…") on a lime hill, with a tombstone for processor, memory, graphics load, video memory used / total and disk that rises out of the ground as each climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "best two out of three?" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Limbo `#8cc63c`, Underworld `#121410`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Griffy (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
