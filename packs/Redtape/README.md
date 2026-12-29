# Redtape, a Plasma 6 theme

A 1961 satirical war novel set on a small Mediterranean island air base, as a desktop: endless forms, rules that loop back on themselves, a mess officer trading everything with everyone and bright sun on olive drab. **Dispatch** is light (the default) and **Briefing** dark.

```sh
./install.sh             # Dispatch
./install.sh briefing    # Briefing; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a manila title band with red tape running along its foot and looping back on itself every 24 px, the title in Wallpoet. Buttons are round rubber-stamp impressions in red ink; the close stamp is solid. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A stamp ring is pressed at the top-right of popups; the bar has red tape and olive along its top. The active app gets a red wash and mark.
- **Forms widget:** an in-tray of forms in triplicate for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), each stamped in turn APPROVED, DENIED, RESUBMIT or SEE OVER, a desk clock, a duty card with the time, date, load and uptime, and a wall sign that loops back on itself. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "please fill this in to request the form" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dispatch `#ecdcb4`, Briefing `#222218`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Wallpoet (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
