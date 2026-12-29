# Kotatsu, a Plasma 6 theme

The family console under the heated table, as a desktop: cream-white plastic, deep maroon trim, a gold faceplate and round maroon buttons, the warmth of a winter living room. **Cream** is light, on a maroon desktop, and **Lacquer** dark, with maroon title bars under a gold hairline.

```sh
./install.sh             # Cream
./install.sh lacquer     # Lacquer; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band (maroon in Lacquer) sitting on a maroon lip with a gold hairline, the title centred in Mochiy Pop One. Buttons are round controller buttons: gold to minimise and maximise, maroon (cream in Lacquer) to close. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups carry the faceplate along their top: a maroon lip under a gold hairline. The bar keeps a gold hairline along its top edge. The active app gets a gold wash with a maroon (gold in Lacquer) mark under it.
- **Slots widget:** the clock in Mochiy Pop One over a cream console with a gold faceplate, and four cartridges standing in its slot, each pulled up as far as its reading: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). The power light breathes. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "pull up a cushion" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Cream `#8e1b24`, Lacquer `#3a1216`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Mochiy Pop One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
