# Frontload, a Plasma 6 theme

The grey toaster of the eighties, as a desktop: two-tone grey plastic, a dark ribbed lower half, black stripes, square black pads with round red buttons, rubber pill keys and a red power light. **Grey** is light and **Blackbox** dark.

```sh
./install.sh             # Grey
./install.sh blackbox    # Blackbox; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps by name, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a grey title band over a dark ribbed strip with two stripes in it, the title in pixel-cut Jersey 10. To close, a round red button on a black square pad; minimise and maximise are black rubber pills. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have two black stripes along the top and a red light in the corner. The bar has a stripe along its top edge, and the launcher reads PLAY. The active app gets a dark wash with a red mark under it.
- **Bay widget:** the grey front-loader face on: the clock in red pixel figures on a black window, power and reset keys and a red power light that breathes, and below them four ribbed bars that fill red as far as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "push down to play" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Grey `#5a5a5a`, Blackbox `#141414`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Jersey 10 (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
