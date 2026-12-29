# Governess, a Plasma 6 theme

An 1847 novel of a plain, fierce young woman, as a desktop: a cold charity school, a red room, a post as governess in a brooding hall on the moors, a laugh from the attic, a fire and a long walk across the heath. **Dove** is light (the default) and **Redroom** dark — deep crimson damask.

```sh
./install.sh             # Dove
./install.sh redroom     # Redroom; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a dove-grey title band with plain scalloped lace along its foot, the title in Lustria. Buttons are faceted black jet; the close is a garnet. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A needle and thread sit at the top-right of popups; the bar has a lace hairline over crimson. The active app gets a grey wash and a crimson mark.
- **Sampler widget:** a schoolroom sampler in red thread on linen with the time cross-stitched large, the date beneath, a border of tiny crosses, and four rows stitched as far as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), the needle and thread still hanging from the last stitch. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "a long walk across the heath" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dove `#e4e2da`, Redroom `#2a0a0e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Lustria (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
