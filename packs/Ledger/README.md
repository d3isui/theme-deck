# Ledger, a Plasma 6 theme

An outlaw gang's last years, told through one rider's leather-bound journal, as a desktop: cream laid paper, pencil and ink sketches, a red title card, saddle leather, and three cores kept beside the map. **Journal** is light (the default) and **Lantern** dark, the same pages read by lamplight in camp.

```sh
./install.sh             # Journal
./install.sh lantern     # Lantern; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps by name, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a paper title band over a hand-ruled pencil line with margin hatching, the title in old-style Linden Hill. Buttons are pencil-drawn circles round inked marks; the close one is circled twice in red ink. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a red title-card stripe at their top left; the bar has a leather (lamplight) line along its top. Apps are listed by name, and the active one gets a red wash and mark.
- **Journal widget:** an open journal page: the date as a heading and the time under it, a pencil sketch of mountains and pines that draws itself stroke by stroke, three cores that fill with processor, memory and graphics load, and a handwritten tally of video memory used / total (disk and swap if there's no graphics card), load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "another day on the trail" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Journal `#a8202a`, Lantern `#241c16`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Linden Hill (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
