# Doomscroll, a Plasma 6 theme

A battered 80s sci-fi VHS cover about someone who never logs off, as a desktop: a deep purple void cracked by lightning and light-speed streaks, a chrome helmet visor reflecting a glowing beige computer, mint-green brush script, spaced magenta capitals and an orange price sticker. **Rewind** is dark and **Faded** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Rewind
./install.sh faded       # Faded; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with your apps centred: the launcher, a media player, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a helmet visor reflecting a computer and a lightning bolt by the title, over magenta and mint rules. Buttons are VCR keys: stop to close, fast-forward to maximise, rewind to minimise.
- **Panel and popups:** Bars and popups carry faint light-speed streaks and a magenta rule; popups have an orange price sticker in one corner and a lightning bolt in another. The active app is lit magenta with a mint line.
- **Feed widget:** a VHS cover with lightning that cracks harder as the processor works, a helmet visor reflecting a computer that shows processor, memory, graphics load and video memory used / total, an orange "posting speed" sticker, and the time in mint script with the day in spaced magenta capitals.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "just one more refresh" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Rewind `#1a0e2c`, Faded `#5a3a7a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Yellowtail (Apache License 2.0, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
