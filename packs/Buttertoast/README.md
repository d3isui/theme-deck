# Buttertoast, a Plasma 6 theme

A lovable lunk's Saturday, as a desktop: an olive-drab track jacket with twin white stripes, a red-and-white rugby shirt, faded periwinkle denim, a stack of buttered toast and a late-night monster-movie double feature. **Jacket** is dark and **Rugby** light. Inspired by a classic cartoon cul-de-sac, but no logos, names or characters, just the vibe.

```sh
./install.sh             # Jacket
./install.sh rugby       # Rugby; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an olive track-jacket title bar with twin white stripes along its bottom edge and a slice of buttered toast by the title. Buttons are round with an ink outline (rugby-hooped red to close, butter and periwinkle for the rest).
- **Panel and popups:** Popups have red-and-white rugby hoops across the top, olive track stripes along the bottom and a slice of buttered toast in the corner. The active app gets an olive patch with a red underline.
- **Toast Rack widget:** an olive jacket panel with white track stripes, the time in fat comic lettering over a rugby-hooped band, and a slice of toast for processor, memory, graphics load and video memory used / total that gets buttered further up as each reading climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "double feature at midnight" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Jacket `#56631a`, Rugby `#9ea0d8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bangers (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
