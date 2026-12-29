# Vortex, a Plasma 6 theme

An end-of-the-world blockbuster poster, as a desktop: an emerald storm wheeling round a blazing core, gunmetal armour plate and chain mail, crackling gold and blue lightning and whole worlds caught in the spin. **Emerald** is dark and **Steel** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Emerald
./install.sh steel       # Steel; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a swirling vortex and two lightning bolts by the title over chain mail and an emerald rule. Buttons are small ringed worlds that glow when you point at them.
- **Panel and popups:** Bars and popups have an emerald inner glow; popups have chain mail along the bottom and a swirling core in the corner. The active app is caught in an emerald glow with a gold spark.
- **Storm widget:** an emerald vortex that spins faster with the processor, with worlds orbiting the core for memory, graphics load, video memory used / total and disk that swell with their readings; lightning flickers when anything runs over 80%.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the end begins here" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Emerald `#08201a`, Steel `#5a6a66`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Forum (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
