# Rosewater, a Plasma 6 theme

A 1920s bathhouse, as a desktop: dusty-rose terrazzo, a trim of little mint tiles, brass hairlines and steam. **Bath** is light and **Night Swim** dark. Pink was one of the rarest colours across the deck, and almost no desktop was pink at all; this one is soft and grown-up.

```sh
./install.sh             # Bath
./install.sh nightswim   # Night Swim; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 2** (default), a floating menu bar along the top (the launcher, the app's menus, the tray and the clock) and a floating app dock at the bottom. **Style 1**: one all-in-one bar floating at the bottom, sized to fit and centred. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a blush title band with a centred title in Josefin Sans, a row of mint tiles and a brass hairline along its foot and terrazzo chips in the corner. Buttons are round glazed tiles ringed in brass (rose to close, mint and cream for the rest).
- **Panel and popups:** Popups have a brass double hairline across the top, terrazzo chips in two corners and a trim of mint tiles along the bottom. The bars keep to a brass hairline along the top and one mint tile in each end. The active app gets a blush tile with a brass rule under it.
- **Bathhouse widget:** a plaque reading THE BATHS ARE OPEN over the clock in wide-set Josefin Sans, a brass rule, and four rows of terrazzo tiles glazed rose as far as each reading goes: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). A little tub steams now and then, and the water temperature is your processor's. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the baths are open" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Bath `#bc8892`, Night Swim `#4a2a33`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Josefin Sans (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
