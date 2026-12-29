# Moorland, a Plasma 6 theme

An 1847 novel of wild, ruinous love on the Yorkshire moors, as a desktop: an old farmhouse battered by wind, thorn trees bent all one way, heather and bog cotton, and a lattice window with a branch tapping at it in a storm. **Heather** is light (the default) and **Tempest** dark.

```sh
./install.sh             # Heather
./install.sh tempest     # Tempest; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a grey-mauve title band with moor grass and heather bent hard by the wind along its foot, the title in Cormorant Unicase. Buttons are small casement windows with diamond leading; the close pane is storm red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A wind-bent stem leans across the top-right of popups; the bar has heather and moss lines along its top. The active app gets a heather wash and a moss mark.
- **Heath widget:** the open moor under racing clouds, heather and bog cotton tossing, a lone thorn tree swaying in the wind and a farmhouse with one lit window; four dry-stone cairns are piled as high as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and the time, date, load and uptime are cut into a gatepost. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the wind never drops up here" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Heather `#dedad8`, Tempest `#1c1e22`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cormorant Unicase (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
