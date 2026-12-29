# Starshard, a Plasma 6 theme

A chrome sci-fi wordmark on clean white, as a desktop: bevelled brushed-silver rules and a crystal star burst glowing electric cyan on one side and hot pink on the other. **Chrome** is light and **Nightglass** dark. No logos, names or characters, just the vibe.

```sh
./install.sh             # Chrome
./install.sh nightglass  # Nightglass; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a brushed-chrome rule under the title and a crystal star on the right. Buttons are chrome studs that turn into glowing crystal stars when you point at them.
- **Panel and popups:** Bars and popups have a cyan inner glow and brushed-chrome rules; popups carry a crystal star in the corner. The active app glows cyan with a pink spark.
- **Crystal widget:** the time in bevelled chrome beside a crystal star whose long points grow and glow with processor, memory, graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "polishing the chrome" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Chrome `#eef2f6`, Nightglass `#141a26`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Michroma (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
