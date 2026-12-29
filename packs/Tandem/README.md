# Tandem, a Plasma 6 theme

The two-screen console, as a desktop: a glossy black (or white) box, a chunky handheld pad with its own screen, the fine diagonal pinstripes of its menu and a bright, friendly cyan. **Pad** is dark (the default), on near-black, and **Basic** light, on cyan.

```sh
./install.sh             # Pad
./install.sh basic       # Basic; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a glossy title band with a band of fine diagonal pinstripes over a cyan line, the title in Dosis. Buttons are rounded-square keys that fill with cyan (red to close) when you point at them. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a cyan bar on top with pinstripes beneath it; the bar has a cyan line along its top edge. The active app gets a cyan wash and mark.
- **Screens widget:** two screens. On the television, four cyan bars for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) over the menu's pinstripes; on the chunky handheld pad below it, the clock and the date. Now and then a stylus taps the pad's screen. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "two screens, one sofa" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Pad `#0a0a0c`, Basic `#009ac7`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Dosis (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
