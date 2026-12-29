# Cryptid, a Plasma 6 theme

A summer in a strange little logging town, as a desktop: towering redwoods and teal pines at dusk, a lit A-frame cabin, purple mushrooms, chunky slab lettering with an orange extruded edge and a field journal full of ciphers. **Campfire** is dark and **Journal** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Campfire
./install.sh journal     # Journal; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a lit A-frame cabin by the title with a treeline over orange rules. Buttons are ranger badges with a little pine tree that light up when you point at them.
- **Panel and popups:** Popups have a treeline of pines across the top, orange rules and a purple mushroom in the corner. The active app glows like the cabin window.
- **Field Journal widget:** a ruled journal page with today's entry number, the time in slab capitals with an orange extruded edge, today's weekday in a shift-by-three cipher to crack, and processor, memory, graphics load and video memory used / total logged as anomalies.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "trust no one in these woods" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Campfire `#16242a`, Journal `#2a5c58`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Holtwood One SC (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
