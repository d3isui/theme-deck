# Parry, a Plasma 6 theme

A late-90s 2D arcade fighter's HUD, as a desktop: steel-framed green lifebars with a yellow damage tail, a big yellow round timer in a boxed frame, orange combo call-outs with cyan points and blue super-art meters with orange stock wedges. **Arcade** is dark and **Cabinet** light. Inspired by classic fighting-game HUDs, but no logos, names, fighters or stages, just the HUD vibe.

```sh
./install.sh             # Arcade
./install.sh cabinet     # Cabinet; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a navy HUD title bar with a steel-rimmed green lifebar along its bottom edge and a little seven-segment timer box by the title. Buttons are steel-framed badges (red to close, green and blue for the rest).
- **Panel and popups:** Popups have a steel rim and a green lifebar across the top, a blue super meter along the bottom and an orange stock wedge in the corner. The active app gets a steel-framed slot with a green lifebar under it.
- **Round widget:** processor and memory face off in lifebars that fill out from the clock in a yellow timer box (with arcade scores above), the core count and temperature called out as a combo and a bonus, the uptime as the round time, and blue super meters for graphics load and video memory used / total with stock wedges counting the bars filled.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "round one" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Arcade `#1c2038`, Cabinet `#b8bfd6`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Changa One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
