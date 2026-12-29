import sys, os, json, shutil
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from palette import *
from frames import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PKG = f'{ROOT}/share'
ID = 'RisoDither'
LNF_ID = 'org.kde.risodither.desktop'
AUTHOR = [{"Name": "Riso Dither"}]
VERSION = '1.0'

def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(text)

def c(t): return '%d,%d,%d' % t

# ---------------------------------------------------------------- color scheme
VISITED = (186, 140, 255)
def group(name, bg, alt, fg, inactive, active, link=TEAL, visited=VISITED,
          neg=RED, neu=YELLOW, pos=MINT, focus=PINK, hover=TEAL):
    return f"""[{name}]
BackgroundAlternate={c(alt)}
BackgroundNormal={c(bg)}
DecorationFocus={c(focus)}
DecorationHover={c(hover)}
ForegroundActive={c(active)}
ForegroundInactive={c(inactive)}
ForegroundLink={c(link)}
ForegroundNegative={c(neg)}
ForegroundNeutral={c(neu)}
ForegroundNormal={c(fg)}
ForegroundPositive={c(pos)}
ForegroundVisited={c(visited)}
"""

VIEW = (14, 17, 35)
HEADER = (16, 20, 40)
colors = "\n".join([
"""[ColorEffects:Disabled]
Color=56,56,56
ColorAmount=0
ColorEffect=0
ContrastAmount=0.65
ContrastEffect=1
IntensityAmount=0.1
IntensityEffect=2
""",
"""[ColorEffects:Inactive]
ChangeSelectionColor=true
Color=112,111,110
ColorAmount=0.025
ColorEffect=2
ContrastAmount=0.1
ContrastEffect=2
Enable=false
IntensityAmount=0
IntensityEffect=0
""",
group('Colors:Button', INK2, INK3, PAPER, MUTED, PINK),
group('Colors:Complementary', INK0, INK, PAPER, MUTED, PINK),
group('Colors:Header', HEADER, INK, PAPER, MUTED, PINK),
group('Colors:Header][Inactive', HEADER, INK, MUTED, MUTED, PINK),
group('Colors:Selection', PINK, (222, 58, 152), INK0, (70, 20, 56), INK0,
      link=INK0, visited=(70, 20, 56), neg=(120, 0, 30), neu=(90, 60, 0), pos=(0, 70, 60)),
group('Colors:Tooltip', INK0, INK, PAPER, MUTED, PINK),
group('Colors:View', VIEW, INK, PAPER, MUTED, PINK),
group('Colors:Window', INK, INK2, PAPER, MUTED, PINK),
f"""[General]
ColorScheme={ID}
Name=Riso Dither
shadeSortColumn=true
""",
"""[KDE]
contrast=4
""",
f"""[WM]
activeBackground={c(INK)}
activeBlend={c(PINK)}
activeForeground={c(PAPER)}
inactiveBackground={c(INK)}
inactiveBlend={c(INK3)}
inactiveForeground={c(MUTED)}
"""])
w(f'{PKG}/color-schemes/{ID}.colors', colors)

# ---------------------------------------------------------------- plasma style
DT = f'{PKG}/plasma/desktoptheme/{ID}'
w(f'{DT}/colors', colors)
w(f'{DT}/metadata.json', json.dumps({
    "KPlugin": {"Authors": AUTHOR, "Description": "Flat ink panels, misregistered outlines and ordered dithering.",
                "Id": ID, "License": "CC-BY-SA-4.0", "Name": "Riso Dither", "Version": VERSION},
    "X-Plasma-API-Minimum-Version": "6.0"}, indent=2) + '\n')
w(f'{DT}/plasmarc', """[ContrastEffect]
enabled=false

[BlurBehindEffect]
enabled=false

[AdaptiveTransparency]
enabled=false
""")
svgs = {}

# dialogs/background (popups, launcher, calendar...) -- no inline shadow, so
# PlasmoidHeading (which extends into the margins) lines up with the outline
DLG_RINGS = (TEAL, INK0)
dlg = paint_frame(6, 6, 6, 6, fill=INK, rings=DLG_RINGS, glow=(INK2, 3, 1))
sh = SvgSheet(); sh.add_frame('', slice9(dlg, 6, 6, 6, 6)); sh.margins('', 8, 8, 8, 8)
svgs['dialogs/background.svg'] = sh

# widgets/plasmoidheading: header/footer matching dialog outline
hdr = paint_frame(6, 6, 6, 6, fill=INK2, rings=DLG_RINGS, corners='tl tr', open_sides='b')
y = np.arange(hdr.shape[0])[:, None]
hdr[-2:, :, :] = rgba(INK3)
# re-apply side rings on the separator rows so the outline stays continuous
hdr[-2:, 0] = rgba(DLG_RINGS[0]); hdr[-2:, -1] = rgba(DLG_RINGS[0])
hdr[-2:, 1] = rgba(DLG_RINGS[1]); hdr[-2:, -2] = rgba(DLG_RINGS[1])
ftr = hdr[::-1].copy()
sh = SvgSheet()
sh.add_frame('header', slice9(hdr, 6, 6, 6, 6)); sh.margins('header', 8, 8, 8, 8)
sh.add_frame('footer', slice9(ftr, 6, 6, 6, 6)); sh.margins('footer', 8, 8, 8, 8)
svgs['widgets/plasmoidheading.svg'] = sh

# widgets/panel-background: double misregistered line + dithered inner glow
pan = paint_frame(6, 6, 6, 6, fill=INK0, rings=(PINK, TEAL), glow=(INK2, 4, 1), chamfer=2)
sh = SvgSheet()
for pre in ['', 'north', 'south', 'east', 'west']:
    sh.add_frame(pre, slice9(pan, 6, 6, 6, 6)); sh.margins(pre, 4, 4, 4, 4)
svgs['widgets/panel-background.svg'] = sh

# widgets/tooltip: paper hairline + pink dither offset shadow
tip = paint_frame(5, 5, 8, 8, fill=INK0, rings=(PAPER,), shadow=(PINK, 3, 3, 1),
                  inset=(0, 0, 3, 3), chamfer=1)
sh = SvgSheet(); sh.add_frame('', slice9(tip, 5, 5, 8, 8)); sh.margins('', 9, 8, 12, 11)
svgs['widgets/tooltip.svg'] = sh

# widgets/background (desktop widgets): teal chunky-checker offset shadow, halftone center
wb = paint_frame(6, 6, 10, 10, fill=INK, rings=(INK3, INK3), shadow=(TEAL, 4, 4, 2),
                 inset=(0, 0, 4, 4), chamfer=2)
cy, cx = np.mgrid[0:8, 0:8]
cen = wb[6:14, 6:14]
cen[B4[cy % 4, cx % 4] < 1/16] = rgba(INK2)
sh = SvgSheet(); sh.add_frame('', slice9(wb, 6, 6, 10, 10)); sh.margins('', 12, 12, 16, 16)
sh.hint('hint-tile-center', 1, 1)
svgs['widgets/background.svg'] = sh

# widgets/viewitem: list highlights with dithered edges
def vi(fill, ring, glow):
    return paint_frame(4, 4, 4, 4, fill=fill, rings=(ring,), glow=glow, chamfer=2)
sh = SvgSheet()
empty = np.zeros((20, 20, 4), np.uint8)
items = {
    'normal': empty,
    'hover': vi(INK2, TEAL, (TEAL, 2, 1)),
    'focus': vi(INK2, TEAL, None),
    'selected': vi(INK3, PINK, (PINK, 3, 1)),
    'selected+hover': vi(INK3, PINK, (PINK, 3, 1)),
}
for pre, r in items.items():
    sh.add_frame(pre, slice9(r, 4, 4, 4, 4)); sh.margins(pre, 5, 5, 5, 5)
svgs['widgets/viewitem.svg'] = sh

# widgets/tasks: indicator on the screen-edge side; designed for south, rotated
def task(line, fade, fade_rows, line_density=1.0):
    L, T, R, B, C = 4, 4, 4, 8, 8
    H, W = T + C + B, L + C + R
    img = np.zeros((H, W, 4), np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    inside = (xx >= 2) & (xx < W - 2)
    ln = inside & (yy >= H - 2) & (line_density > bayer_at(xx, yy))
    img[ln] = rgba(line)
    if fade is not None:
        rr = (H - 3) - yy          # 0 just above the line
        dens = fade * np.clip(1 - rr / fade_rows, 0, 1)
        on = inside & (rr >= 0) & (rr < fade_rows) & (dens > bayer_at(xx, yy))
        img[on] = rgba(line)
    return img
tasks = {
    'normal': task(TEAL, None, 0, 0.5),
    'focus': task(PINK, 0.55, 7),
    'hover': task(TEAL, 0.45, 6),
    'attention': task(YELLOW, 0.6, 7),
    'minimized': task(MUTED, None, 0, 0.25),
}
sh = SvgSheet()
rot = {'south': 0, 'north': 2, 'east': 1, 'west': 3}
def perm(m, k):
    L, T, R, B = m
    for _ in range(k % 4):
        L, T, R, B = T, R, B, L
    return L, T, R, B
for name, img in tasks.items():
    for loc in ['', 'south', 'north', 'east', 'west']:
        k = rot.get(loc, 0)
        r = np.rot90(img, k).copy()
        L, T, R, B = perm((4, 4, 4, 8), k)
        pre = f'{loc}-{name}' if loc else name
        sh.add_frame(pre, slice9(r, L, T, R, B))
        sh.margins(pre, *perm((4, 4, 4, 6), k))
svgs['widgets/tasks.svg'] = sh

for rel, sheet in svgs.items():
    w(f'{DT}/{rel}', sheet.to_svg())

# ---------------------------------------------------------------- aurorae decoration
AU = f'{PKG}/aurorae/themes/{ID}'
BL = 4           # border
SH = 4           # shadow offset == border (tiling constraint)
TITLE = 32       # 5 + 22 + 5
def deco(active, maximized):
    if maximized:
        img = paint_frame(BL, TITLE, BL, BL, fill=INK, rings=(), chamfer=0,
                          band=(PINK, 0, 12, 2) if active else None)
        return slice9(img, BL, TITLE, BL, BL)
    rings = (TEAL, TEAL) if active else (INK3, INK3)
    shadow = (PINK, SH, SH, 2) if active else (INK3, SH, SH, 2)
    img = paint_frame(BL, TITLE, BL + SH, BL + SH, fill=INK, rings=rings, chamfer=2,
                      shadow=shadow, inset=(0, 0, SH, SH),
                      band=(PINK, 2, 12, 2) if active else None)
    return slice9(img, BL, TITLE, BL + SH, BL + SH)
sh = SvgSheet()
sh.add_frame('decoration', deco(True, False))
sh.add_frame('decoration-inactive', deco(False, False))
sh.add_frame('decoration-maximized', deco(True, True))
sh.add_frame('decoration-maximized-inactive', deco(False, True))
w(f'{AU}/decoration.svg', sh.to_svg())
AURORAE_DECO = {k: deco(*v) for k, v in {'active': (True, False), 'inactive': (False, False)}.items()}

# pixel-art buttons on an 11x11 grid of 2px cells
def glyph(rows):
    return np.array([[ch == '#' for ch in r] for r in rows], bool)
G = {
 'close': glyph(['#...#', '.#.#.', '..#..', '.#.#.', '#...#']),
 'minimize': glyph(['.....', '.....', '.....', '.....', '#####']),
 'maximize': glyph(['#####', '#...#', '#...#', '#...#', '#####']),
 'restore': glyph(['.####', '.#..#', '####.', '#..#.', '####.']),
 'alldesktops': glyph(['##.##', '##.##', '.....', '##.##', '##.##']),
 'keepabove': glyph(['..#..', '.###.', '#.#.#', '..#..', '..#..']),
 'keepbelow': glyph(['..#..', '..#..', '#.#.#', '.###.', '..#..']),
 'shade': glyph(['#####', '.....', '.###.', '.....', '..#..']),
 'help': glyph(['.###.', '#...#', '..##.', '.....', '..#..']),
}
def button(g, state, kind):
    cell = 2; n = 11
    img = np.zeros((22, 22, 4), np.uint8)
    def put(mask5, col, ox=0, oy=0):
        for j in range(5):
            for i in range(5):
                if mask5[j, i]:
                    y0 = (3 + j) * cell + oy; x0 = (3 + i) * cell + ox
                    img[max(y0, 0):y0 + cell, max(x0, 0):x0 + cell] = rgba(col)
    def pad(col):
        m = body_mask(22, 22, 2, 2, 20, 20, 3)
        img[m] = rgba(col)
    close = kind == 'close'
    if state == 'active':
        put(g, PINK, 1, 1); put(g, PAPER)              # misregistered ghost
    elif state in ('hover', 'hover-inactive'):
        pad(PINK if close else TEAL); put(g, INK0)
    elif state in ('pressed', 'pressed-inactive'):
        pad(YELLOW); put(g, INK0)
    elif state == 'inactive':
        put(g, MUTED)
    elif state == 'deactivated':
        put(g, INK3)
    return img
STATES = ['active', 'hover', 'pressed', 'inactive', 'hover-inactive', 'pressed-inactive', 'deactivated']
BUTTONS = {}
for kind, g in G.items():
    sh = SvgSheet()
    for st in STATES:
        b = button(g, st, kind)
        sh.add(st, b)
        BUTTONS[(kind, st)] = b
    w(f'{AU}/{kind}.svg', sh.to_svg())

w(f'{AU}/{ID}rc', f"""[General]
ActiveTextColor={c(PAPER)}
InactiveTextColor={c(MUTED)}
UseTextShadow=false
TitleAlignment=Center
TitleVerticalAlignment=Center
Animation=0
HaloActive=false
HaloInactive=false
DecorationPosition=0

[Layout]
BorderLeft={BL}
BorderRight={BL}
BorderBottom={BL}
TitleEdgeTop=5
TitleEdgeBottom=5
TitleEdgeLeft=6
TitleEdgeRight=6
TitleEdgeTopMaximized=5
TitleEdgeBottomMaximized=5
TitleEdgeLeftMaximized=6
TitleEdgeRightMaximized=6
TitleBorderLeft=8
TitleBorderRight=8
TitleHeight=22
ButtonWidth=22
ButtonHeight=22
ButtonSpacing=4
ButtonMarginTop=0
ButtonMarginTopMaximized=0
ExplicitButtonSpacer=8
PaddingTop=0
PaddingLeft=0
PaddingRight={SH}
PaddingBottom={SH}
""")
w(f'{AU}/metadata.desktop', f"""[Desktop Entry]
Name=Riso Dither
Comment=Misregistered outlines, dithered title band, pixel buttons
X-KDE-PluginInfo-Author=Riso Dither
X-KDE-PluginInfo-Name={ID}
X-KDE-PluginInfo-Version={VERSION}
X-KDE-PluginInfo-License=CC-BY-SA-4.0
X-KDE-PluginInfo-EnabledByDefault=true
""")
w(f'{AU}/metadata.json', json.dumps({"KPlugin": {"Authors": AUTHOR, "Id": ID, "Name": "Riso Dither",
    "Description": "Misregistered outlines, dithered title band, pixel buttons", "License": "CC-BY-SA-4.0",
    "Version": VERSION}}, indent=2) + '\n')

# ---------------------------------------------------------------- konsole
K = {
 'Background': INK, 'BackgroundIntense': INK2, 'BackgroundFaint': INK0,
 'Foreground': PAPER, 'ForegroundIntense': (255, 250, 238), 'ForegroundFaint': MUTED,
 'Color0': INK0, 'Color0Intense': INK3, 'Color0Faint': (8, 10, 20),
 'Color1': RED, 'Color1Intense': (255, 138, 146), 'Color1Faint': (150, 50, 60),
 'Color2': MINT, 'Color2Intense': (190, 236, 160), 'Color2Faint': (90, 130, 72),
 'Color3': YELLOW, 'Color3Intense': (255, 238, 150), 'Color3Faint': (150, 132, 46),
 'Color4': (92, 146, 255), 'Color4Intense': (150, 186, 255), 'Color4Faint': (50, 80, 140),
 'Color5': PINK, 'Color5Intense': (255, 140, 206), 'Color5Faint': (150, 42, 104),
 'Color6': TEAL, 'Color6Intense': (110, 222, 214), 'Color6Faint': (14, 106, 100),
 'Color7': (200, 194, 184), 'Color7Intense': PAPER, 'Color7Faint': (110, 106, 100),
}
kon = ''.join(f'[{k}]\nColor={c(v)}\n\n' for k, v in K.items())
kon += '[General]\nAnchor=0.5,0.5\nBlur=false\nColorRandomization=false\nDescription=Riso Dither\nFillStyle=Tile\nOpacity=1\nWallpaper=\nWallpaperFlipType=NoFlip\nWallpaperOpacity=1\n'
w(f'{PKG}/konsole/{ID}.colorscheme', kon)
KONSOLE = K

# ---------------------------------------------------------------- wallpaper
# images are no longer shipped (the installer sets a solid colour); WALLPAPERS=1 still draws them
from wallpaper import make, bayer, dither
if os.environ.get('WALLPAPERS') == '1':
    WP = f'{PKG}/wallpapers/{ID}'
    wall = make(3440, 1440)
    os.makedirs(f'{WP}/contents/images', exist_ok=True)
    wall.save(f'{WP}/contents/images/3440x1440.png')
    make(2560, 1080).save(f'{WP}/contents/images/2560x1080.png')
    wall.resize((688, 288), Image.NEAREST).save(f'{WP}/contents/screenshot.png')
    w(f'{WP}/metadata.json', json.dumps({"KPlugin": {"Authors": AUTHOR, "Id": ID, "Name": "Riso Dither",
        "License": "CC-BY-SA-4.0"}}, indent=2) + '\n')

# ---------------------------------------------------------------- global theme + splash
LNF = f'{PKG}/plasma/look-and-feel/{LNF_ID}'
w(f'{LNF}/metadata.json', json.dumps({
    "KPackageStructure": "Plasma/LookAndFeel",
    "KPlugin": {"Authors": AUTHOR, "Description": "Risograph inks and ordered dithering on deep navy.",
                "Id": LNF_ID, "License": "CC-BY-SA-4.0", "Name": "Riso Dither", "Version": VERSION},
    "X-Plasma-APIVersion": "2"}, indent=2) + '\n')
w(f'{LNF}/contents/defaults', f"""[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme={ID}

[kdeglobals][Icons]
Theme=breeze-dark

[plasmarc][Theme]
name={ID}

[kcminputrc][Mouse]
cursorTheme=breeze_cursors

[kwinrc][WindowSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][DesktopSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][org.kde.kdecoration2]
library=org.kde.kwin.aurorae
theme=__aurorae__svg__{ID}
""")

# splash sun: dithered disc, chunky 3px pixels
n = 64
yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
d = np.hypot(xx - n/2 + .5, yy - n/2 + .5); r = n * 0.42
t = np.clip((yy - (n/2 - r)) / (2*r), 0, 1)
Bm = bayer(8)
T8 = np.tile(Bm, (n//8, n//8))
Ym = (d < r) & (np.clip(1.15 - 1.25*t, 0, 1) > T8)
Pm = (d < r) & (np.clip(1.35*t - 0.05, 0, 1) > np.roll(np.roll(T8, 5, 0), 3, 1))
ring = (np.abs(d - r*1.22) < 1.0) & (T8 < 0.5)
sun = np.zeros((n, n, 4), np.uint8)
sun[Ym] = rgba(YELLOW); sun[Pm] = rgba(PINK); sun[Ym & Pm] = rgba(CORAL); sun[ring] = rgba(PINK)
os.makedirs(f'{LNF}/contents/splash/images', exist_ok=True)
Image.fromarray(sun).resize((n*3, n*3), Image.NEAREST).save(f'{LNF}/contents/splash/images/sun.png')
w(f'{LNF}/contents/splash/Splash.qml', f"""import QtQuick

Rectangle {{
    id: root
    color: "{hx(INK0)}"

    property int stage

    Item {{
        anchors.centerIn: parent
        width: 192
        height: 192 + 40 + 12

        Image {{
            id: sun
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            source: "images/sun.png"
            smooth: false
            width: 192
            height: 192
        }}

        Row {{
            id: blocks
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: sun.bottom
            anchors.topMargin: 40
            spacing: 6

            Repeater {{
                model: 6
                Rectangle {{
                    width: 18
                    height: 12
                    color: index < root.stage ? "{hx(PINK)}" : "{hx(INK3)}"
                    Rectangle {{
                        visible: index < root.stage
                        x: 3; y: 3
                        width: parent.width; height: parent.height
                        z: -1
                        color: "{hx(TEAL)}"
                    }}
                }}
            }}
        }}
    }}
}}
""")
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import aurorae_fix; aurorae_fix.fix_all(PKG)   # KWin needs '<state>-center' button elements
print('built')
