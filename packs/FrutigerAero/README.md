# Frutiger Aero, a Plasma 6 theme

Glass, gloss, sky and bubbles, after the XP and 7 era.
**Sky** is the light version and **Night** is the dark one.

```sh
./install.sh          # Sky (light)
./install.sh night    # Night (dark); run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh        # restores what you had
```
Options: `--style 1|2 --no-widgets --no-orb --no-konsole --no-background`.

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a full-width superbar along the bottom: the orb, your apps as icons, a two-line clock and a peek-at-desktop corner. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a glass frame with a glossy title, thick glass borders, a soft shadow, and grouped caption buttons. Close is red, and the buttons glow when you hover. Titles get a white halo in Sky and a dark shadow in Night. The theme marks the glass for blur. If your KWin doesn't blur it, the frame is opaque enough to stay readable.
- **Taskbar:** glass with a gloss split and Win7-style glass buttons. Hover glows blue and "needs attention" glows orange. Blur is on for this Plasma style.
- **Launcher orb:** a glossy blue-green sphere set as the app launcher icon (`--no-orb` skips it).
- **Gadgets:** *Aero Meter* (twin CPU and memory dials with LCD readouts) and *Aero Clock*. Both draw their own glass.
- **Graphics card:** The Aero Meter gains a third dial for graphics load with video memory used / total under it, and the Aero Clock shows them on its face in place of the wordmark. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes:** Sky has a white background and Night a deep blue one.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour taken from the old wallpaper (Sky `#57a5e6`, Night `#081c3a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Clock font:** Istok Web (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
