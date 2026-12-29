# Kickflip, a Plasma 6 theme

A late-nineties skate video come to life, as a desktop: poured concrete parks and empty pools, grip tape, sticker-bombed everything in hot punk colours, a combo counter that keeps climbing and a special meter that catches fire. **Concrete** is light (the default) and **Nightsession** dark.

```sh
./install.sh             # Concrete
./install.sh nightsession# Nightsession; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a concrete title band over a strip of sticker-bombed grip tape, the title in graffiti-style Sedgwick Ave Display. Buttons are tilted die-cut stickers: sky blue minimises, lime maximises, hot pink closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A peeling sticker clings to the top-right corner of popups; the bar has grip tape along its top. The active app gets a pink wash and mark.
- **Combo widget:** a concrete bowl where a skater carves and pops airs, a combo string that names a bigger trick the busier the processor, points for memory in use with a multiplier from the load, a special meter that catches fire when full, a balance meter for graphics load, and stickers on the coping for video memory (disk and swap if there's no graphics card) and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "drop in" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Concrete `#a8a8a2`, Nightsession `#1c1a18`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sedgwick Ave Display (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
