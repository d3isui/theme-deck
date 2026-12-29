# Verdigris, a Plasma 6 theme

Old copper gone green, as a desktop: art-nouveau ironwork in teal patina, polished copper rules and whiplash curls ending in little leaves. **Patina** is dark and **Celadon** light. Teal was the rarest colour across the deck, so here it leads.

```sh
./install.sh             # Patina
./install.sh celadon     # Celadon; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a patina title band with a centred title in Federant, a copper rule along its foot and a whiplash curl with a copper leaf in the corner. Buttons are copper medallions with enamel centres (red to close, teal and cream for the rest).
- **Panel and popups:** Popups have a copper rule across the top with a whiplash curl and a leaf in both top corners, and a fine teal line along the bottom. The bar keeps to a copper rule along its top edge and a leaf in each end cap. The active app gets a patina wash with a copper bar under it.
- **Patina widget:** a copper arch with whiplash curls holding the clock and date in Federant, and four copper rings where teal patina creeps round from the bottom as the load rises: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Now and then a drop of water falls from the arch's keystone. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the copper turns" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Patina `#1f403c`, Celadon `#5e9a8f`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Federant (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
