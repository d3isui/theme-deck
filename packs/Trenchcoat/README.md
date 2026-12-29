# Trenchcoat, a Plasma 6 theme

A 60s cartoon spy caper, as a desktop: a purple fedora with a black band, a crisp white trench coat, a red fez with a swinging yellow tassel, flat sunny colours and files stamped for your eyes only. **Fedora** is dark and **Trench** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Fedora
./install.sh trench      # Trench; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a fedora and a fez by the title over a hatband. Buttons are round spy lenses that flash a glint when you point at them.
- **Panel and popups:** Popups wear a hatband across the top and a red classified stamp in the corner. The active app wears the hatband with a tassel-yellow bar.
- **Dossier widget:** a manila agent file with the time, a crooked top-secret stamp, and readings for processor, memory, graphics load, video memory used / total and disk that are blacked out and revealed one line at a time.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "this message will self-assemble" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Fedora `#2a1428`, Trench `#e6963a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Boogaloo (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
