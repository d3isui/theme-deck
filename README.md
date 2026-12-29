# Theme Deck

261 themes for KDE Plasma 6, with a picker to browse and switch between them.

![The Theme Deck picker](docs/picker.jpg)

Each theme is a full look: window decorations and buttons, Plasma style, colours, panel layout, a desktop widget showing live system readings, launcher icon, fonts, Konsole schemes and splash screen. Most have a dark and a light version.

## Examples

The panel at the left of each picture is the theme's own desktop widget, showing live CPU, memory and GPU readings. Click a picture for the whole desktop.

<table>
<tr>
<td width="50%" valign="top"><a href="previews/Orrery_night_big.jpg"><img src="docs/examples/orrery.jpg" alt="The Orrery theme"></a><br><b>Orrery</b><br>A quiet planetarium. Planets orbit as your readings change.</td>
<td width="50%" valign="top"><a href="previews/Lakeshrine_hillside_big.jpg"><img src="docs/examples/lakeshrine.jpg" alt="The Lakeshrine theme"></a><br><b>Lakeshrine</b><br>A hilltop shrine, with carrot tops that grow with the load.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="previews/Redtrail_neocity_big.jpg"><img src="docs/examples/redtrail.jpg" alt="The Redtrail theme"></a><br><b>Redtrail</b><br>A neon highway, with tail-lights that stretch with each reading.</td>
<td width="50%" valign="top"><a href="previews/Hearthside_parlour_big.jpg"><img src="docs/examples/hearthside.jpg" alt="The Hearthside theme"></a><br><b>Hearthside</b><br>A warm parlour with a fire going and a workbasket of yarn.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="previews/Gambitcrown_imperial_big.jpg"><img src="docs/examples/gambitcrown.jpg" alt="The Gambitcrown theme"></a><br><b>Gambitcrown</b><br>A purple and gold chessboard whose pieces advance with the load.</td>
<td width="50%" valign="top"><a href="previews/Boardwalk_seaside_big.jpg"><img src="docs/examples/boardwalk.jpg" alt="The Boardwalk theme"></a><br><b>Boardwalk</b><br>A pastel pier with a turning big wheel.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="previews/Duskgate_moonlit_big.jpg"><img src="docs/examples/duskgate.jpg" alt="The Duskgate theme"></a><br><b>Duskgate</b><br>Lanterns over black rooftops under a huge moon.</td>
<td width="50%" valign="top"><a href="previews/Redclay_sunset_big.jpg"><img src="docs/examples/redclay.jpg" alt="The Redclay theme"></a><br><b>Redclay</b><br>Red earth and an old oak against a burning sky.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="previews/Northlight_aurora_big.jpg"><img src="docs/examples/northlight.jpg" alt="The Northlight theme"></a><br><b>Northlight</b><br>Brass instruments under the northern lights.</td>
<td width="50%" valign="top"><a href="previews/Nocturne_ivory_big.jpg"><img src="docs/examples/nocturne.jpg" alt="The Nocturne theme"></a><br><b>Nocturne</b><br>Sheet music and a piano on a rainy evening.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="previews/Outrider_driftspace_big.jpg"><img src="docs/examples/outrider.jpg" alt="The Outrider theme"></a><br><b>Outrider</b><br>A space western, with readings glowing in a revolver cylinder.</td>
<td width="50%" valign="top"><a href="previews/Riverbank_springtide_big.jpg"><img src="docs/examples/riverbank.jpg" alt="The Riverbank theme"></a><br><b>Riverbank</b><br>Fishing floats that dip in a calm river.</td>
</tr>
</table>

**[See all 261 in the gallery](docs/GALLERY.md)**

## Install

```sh
git clone --depth 1 https://github.com/d3isui/theme-deck.git
cd theme-deck
./install-deck.sh
```

Then open **Theme Deck** from your app menu, or run `themes` for the terminal version.

This adds the themes to a library and leaves your desktop alone until you apply one. Everything goes in your home folder, with no root needed. It also installs the deck's open-licence fonts (about 380 families) for all your apps; add `--no-font-library` to skip that.

**You need:** Plasma 6, bash, Python 3 and fontconfig. The picker uses Qt 6's `qml` runner. The themes were made on CachyOS with a 3440×1440 screen, so other distros and screen sizes are less tested.

## Use

```sh
themes                       # terminal menu
themes gui                   # the picker
themes restore               # back to your own desktop
```

Your panels, colours and settings are saved before the first theme goes on, and `themes restore` puts them back.

Some things to try:

```sh
themes apply orrery night              # a theme in its dark version
themes apply lakeshrine hillside       # or pick a version by name
themes style 2                         # menu bar and dock, for every theme
themes font clock "Gloock" 16 --bold   # a different clock font
themes font reset                      # back to the theme's own fonts
themes fav nocturne                    # bookmark one
```

![The large preview](docs/big-preview.jpg)

- **Filter** by mood, colour or what inspired the theme.
- **Preview** the whole desktop or the title bar close up before you apply.
- **Choose a bar style:** one all-in-one bar, or a menu bar with a dock.
- **Swap the fonts** for the titles, clock or widget, using about 380 included or your own.
- **Bookmark** favourites.

The [manual](docs/MANUAL.md) covers every option and command.

## One theme only

Each folder in `packs/` works by itself:

```sh
cd packs/Orrery
./install.sh
./uninstall.sh
```

## What's here

| Folder | Contents |
|---|---|
| `packs/` | The themes, each with its own README and installer |
| `gui/`, `themes` | The picker and the terminal command |
| `previews/` | Pictures used by the picker and the gallery |
| `fontlib/` | The font library |
| `kit/` | The Python that generates most of the themes. To rebuild one, run `python3 packs/<Name>/source/build.py` |

## About the inspirations

Many themes take their mood from games, films, books, albums, anime and consoles. They are original designs, not affiliated with or endorsed by anyone. If something looks too close to your work, please open an issue.

## Contributors

- [d3isui](https://github.com/d3isui): creator, ideas and direction
- Claude: design and code

## Licence

Themes are [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt), scripts are [MIT](LICENSES/MIT.txt), and each font keeps its own open licence. See [LICENSE](LICENSE) for which files are which.
