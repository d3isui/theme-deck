# Sorbet, a Plasma 6 theme

Soft neo-brutalism: cream cards with thick outlines and hard, unblurred
offset shadows, pastel chips and a blue-to-peach sky. **Cream** is light and
**Cocoa** dark; Cocoa's shadows are peach.

```sh
./install.sh            # Cream
./install.sh cocoa      # Cocoa; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: one floating bar across the top: the launcher and your apps on the left; music controls, desktops, the tray and a 24-hour clock on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, desktops, music controls, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** outlined cards with a solid offset shadow and a tinted title band. The buttons are soft grey circles that fill pink, blue or peach when you point at them.
- **Popups and notifications:** the same outlined cards and solid shadows. The focused app gets a filled pastel-blue tile.
- **Fetch Card widget:** a system fetch as a card. It shows two chips (your system and session) and a row per fact (user, OS, kernel, shell, packages, uptime, memory), then the palette as pills.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a mono splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Cream `#c5bfc9`, Cocoa `#3c3354`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** JetBrains Mono (SIL Open Font License, included in `fonts/`) for the clock and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
