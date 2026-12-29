# Soapbar, a Plasma 6 theme

An insomniac office worker, his flat-pack catalogue apartment, and the soap salesman who talks him into something much darker, as a desktop: a bar of pink soap, grimy basement greens, flickering fluorescent light, cut-along coupon lines and catalogue labels. **Basement** is dark (the default) and **Catalogue** light. Starts as style 2.

```sh
./install.sh             # Basement
./install.sh catalogue   # Catalogue; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a grimy title band over a cut-along coupon line with tiny barcodes, the title in Cutive Mono. Buttons are rounded bars of pink soap; the close bar is bruised red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A scissors cut mark sits at the top-left of popups; the bar has a soap-pink line along its top. The active app gets a pink wash and mark.
- **Soap widget:** a bar of pink soap with the time carved into it under a fluorescent tube that flickers more the busier the processor, surrounded by catalogue labels on leader lines for processor, memory, graphics load, video memory used / total (disk and swap if there's no graphics card), load and uptime — and now and then a single pink frame flashes by. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "can't sleep" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Basement `#1a1c18`, Catalogue `#e2ceaa`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cutive Mono (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
