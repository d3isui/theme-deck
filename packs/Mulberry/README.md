# Mulberry, a Plasma 6 theme

A silk dye-works, as a desktop: skeins dipped in mulberry, plum and lilac, a twisted two-ply thread along the edges and the tide-line a dye bath leaves behind. **Vat** is dark and **Skein** light. Purple was one of the least-used colours across the deck; this one is dusty, not neon.

```sh
./install.sh             # Vat
./install.sh skein       # Skein; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the full date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a damson title band with a centred title in Alegreya italic, a twisted lilac thread along its foot and a hanging skein in the corner. Buttons are dye drops (madder to close, mordant gold and lilac for the rest).
- **Panel and popups:** Popups have a twisted thread across the top with a knot on the left and a skein hanging on the right, and a wavy dye tide-line along the bottom. The bar keeps to a fine thread along its top edge. The active app gets a lilac wash with a dye line under it.
- **Dye Vats widget:** the clock in Alegreya italic, the date and today's dye lot, a twisted thread with four skeins hanging from it, and four vats where the dye stands at processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Now and then one skein dips into its vat and comes back up. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the dye takes" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Vat `#3a2340`, Skein `#9a7fa3`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Alegreya (and Alegreya Italic) (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
