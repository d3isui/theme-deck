# Nemes, a Plasma 6 theme

A sulky little desert royal in a tomb full of carvings, as a desktop: a cobalt-and-gold striped headdress, crisp white linen, a beaded collar of turquoise, carnelian and gold, and maroon walls covered in picture-writing. **Tomb** is dark and **Linen** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Tomb
./install.sh linen       # Linen; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** the old protective eye and an ankh by the title over headdress stripes and a gold rule. Buttons are gold sun discs in cobalt rings (carnelian to close) that blaze when you point at them.
- **Panel and popups:** Bars and popups wear cobalt-and-gold headdress stripes; popups have a beaded collar along the bottom and an ankh in the corner. The active app wears a gold band.
- **Cartouche widget:** the time sealed in a gold royal cartouche, then processor, memory, graphics load and video memory used / total as striped cobalt-and-gold bands.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the tomb is opening" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Tomb `#2a120c`, Linen `#d8be86`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Federo (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
