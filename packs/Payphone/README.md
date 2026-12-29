# Payphone, a Plasma 6 theme

A grimy 80s neon-noir cover as a desktop: screaming hot pink, brush-splotch palms in lime and cyan, chrome gradient lettering, sticking plasters and a phone that keeps ringing. **Neon** is dark (late night) and **Daze** light (pink haze). No logos, names or characters, just the vibe.

```sh
./install.sh             # Neon
./install.sh daze        # Daze; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a palm silhouette over lime and cyan brush splotches by the title, with cyan, white and pink chrome bands under it. Buttons are chrome keypad keys that light up (close is the hang-up key).
- **Panel and popups:** Popups have a cyan rule, a lime splotch in the corner and a sticking plaster at the bottom-right. The active app is lit pink with a glowing cyan underline.
- **Answering Machine widget:** the time in chrome brush lettering over an old answering machine whose tape reels spin faster with the processor and whose red light blinks when anything runs over 80%; processor, memory, graphics load and video memory used / total wait as messages.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "you have one new message" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Neon `#c4106e`, Daze `#ff6eb4`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Kaushan Script (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
