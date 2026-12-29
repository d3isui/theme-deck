# Scenecore, a Plasma 6 theme

Two scene kids behind a DJ controller: hot pink and electric blue, fishnet, star stickers, glossy arcade pads and a purple deck. **Rave** is dark (black light, neon pads) and **Bubblegum** light (lavender paper). No logos or names, just the vibe.

```sh
./install.sh             # Rave
./install.sh bubblegum   # Bubblegum; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom centre with a pink and blue double outline: the launcher, music controls, your apps, the tray and the day and time. **Style 2**: a menu bar along the top (the launcher, the app's menus, music controls, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a pink and blue double rule under the title, with headphones and a gold star sticker on the left. Buttons are glossy arcade buttons in pink, blue and purple.
- **Panel and popups:** Bars and popups have a pink outline with a blue one inside it, a faint fishnet mesh, and star stickers in the corners. Open apps sit on glossy arcade pads: pink when active, blue on hover.
- **Decks widget:** a purple DJ controller. The left platter spins with the processor and the right one with the graphics card, sixteen pads light up with memory, the crossfader sits at video memory used / total, and the BPM follows the processor.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "dropping the needle" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Rave `#140f1e`, Bubblegum `#e8e2f6`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Chewy (Apache License 2.0, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
