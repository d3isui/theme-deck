import sys, os, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapal import *
from mavec import *

ROOT = os.environ.get('MA_ROOT', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')))
PKG = f'{ROOT}/share'
AUTHOR = [{"Name": "Ma"}]
VERSION = '1.0'
VARIANTS = (SUMI, WASHI)

def w(p, text):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f: f.write(text)
def c(t): return '%d,%d,%d' % tuple(t)
def mix(a, b, t): return tuple(int(round(a[i]*(1-t) + b[i]*t)) for i in range(3))

# ------------------------------------------------------------------ colour schemes
def group(name, P, bg, alt, fg=None, inactive=None, active=None, **kw):
    fg = fg or P['text']; inactive = inactive or P['muted']; active = active or P['accent']
    return f"""[{name}]
BackgroundAlternate={c(alt)}
BackgroundNormal={c(bg)}
DecorationFocus={c(kw.get('focus', P['accent']))}
DecorationHover={c(kw.get('hover', P['accent']))}
ForegroundActive={c(active)}
ForegroundInactive={c(inactive)}
ForegroundLink={c(kw.get('link', P['link']))}
ForegroundNegative={c(kw.get('neg', P['neg']))}
ForegroundNeutral={c(kw.get('neu', P['neu']))}
ForegroundNormal={c(fg)}
ForegroundPositive={c(kw.get('pos', P['pos']))}
ForegroundVisited={c(kw.get('visited', P['visited']))}
"""

def scheme(P):
    alt = mix(P['view'], P['text'], 0.035)
    st = P['seltext']
    return '\n'.join([
        "[ColorEffects:Disabled]\nColor=56,56,56\nColorAmount=0\nColorEffect=0\nContrastAmount=0.65\nContrastEffect=1\nIntensityAmount=0.1\nIntensityEffect=2\n",
        "[ColorEffects:Inactive]\nChangeSelectionColor=true\nColor=112,111,110\nColorAmount=0.025\nColorEffect=2\nContrastAmount=0.1\nContrastEffect=2\nEnable=false\nIntensityAmount=0\nIntensityEffect=0\n",
        group('Colors:Button', P, P['surf'], mix(P['surf'], P['text'], 0.05)),
        group('Colors:Complementary', P, SUMI['bg0'], SUMI['surf'], fg=SUMI['text'], inactive=SUMI['muted']),
        group('Colors:Header', P, P['header'], P['win']),
        group('Colors:Header][Inactive', P, P['header'], P['win'], fg=P['muted']),
        group('Colors:Selection', P, P['selbg'], mix(P['selbg'], (0, 0, 0), 0.1), fg=st,
              inactive=mix(P['selbg'], st, 0.7), active=st, link=st, visited=mix(P['selbg'], st, 0.7),
              neg=st, neu=st, pos=st),
        group('Colors:Tooltip', P, P['win'], P['surf']),
        group('Colors:View', P, P['view'], alt),
        group('Colors:Window', P, P['win'], P['surf']),
        f"[General]\nColorScheme={P['id']}\nName=Ma {P['name']}\nshadeSortColumn=true\n",
        "[KDE]\ncontrast=4\n",
        f"[WM]\nactiveBackground={c(P['win'])}\nactiveBlend={c(P['accent'])}\nactiveForeground={c(P['text'])}\n"
        f"inactiveBackground={c(P['win'])}\ninactiveBlend={c(P['line'])}\ninactiveForeground={c(P['muted'])}\n",
    ])
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P))

# ------------------------------------------------------------------ plasma style "Ma" (follows the colour scheme)
DT = f'{PKG}/plasma/desktoptheme/Ma'
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']),
            'HighlightedText': hx(P['seltext']), 'ViewText': hx(P['text']), 'ViewBackground': hx(P['view']),
            'ViewHover': hx(P['accent']), 'ViewFocus': hx(P['accent']), 'ButtonText': hx(P['text']),
            'ButtonBackground': hx(P['surf']), 'ButtonHover': hx(P['accent']), 'ButtonFocus': hx(P['accent']),
            'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'NeutralText': hx(P['neu'])}
STYLE = stylemap(SUMI)
LINE = cls('Text', 0.12)
BG = cls('Background')
svgs = {}

s = Sheet(STYLE)
frame(s, '', 10, 10, 10, 10, fill=BG, line=LINE, radius=(10, 10, 10, 10)); s.margins('', 12, 12, 12, 12)
shadow_frame(s, 'shadow', 22, 10, 0.24, dy=3)
svgs['dialogs/background.svg'] = s

s = Sheet(STYLE)
frame(s, 'header', 10, 10, 10, 2, fill=BG, line=LINE, radius=(10, 10, 0, 0)); s.margins('header', 12, 12, 12, 12)
frame(s, 'footer', 10, 2, 10, 10, fill=BG, line=LINE, radius=(0, 0, 10, 10)); s.margins('footer', 12, 12, 12, 12)
svgs['widgets/plasmoidheading.svg'] = s

s = Sheet(STYLE)
for pre in ['', 'north', 'south', 'east', 'west']:
    frame(s, pre, 10, 10, 10, 10, fill=BG, line=LINE, radius=(10, 10, 10, 10)); s.margins(pre, 5, 5, 5, 5)
shadow_frame(s, 'shadow', 16, 10, 0.22, dy=2)
svgs['widgets/panel-background.svg'] = s

s = Sheet(STYLE)
frame(s, '', 8, 8, 8, 8, fill=BG, line=LINE, radius=(8, 8, 8, 8)); s.margins('', 10, 9, 10, 9)
shadow_frame(s, 'shadow', 14, 8, 0.22, dy=2)
svgs['widgets/tooltip.svg'] = s

s = Sheet(STYLE)
frame(s, '', 12, 12, 12, 12, fill=BG, line=LINE, radius=(12, 12, 12, 12)); s.margins('', 14, 14, 14, 14)
shadow_frame(s, 'shadow', 20, 12, 0.22, dy=3)
svgs['widgets/background.svg'] = s

# list highlights: quiet fill; selected gets a short vermilion bar (the "seal")
s = Sheet(STYLE)
def bar(n, x, y, w, h):
    return [rect(x, y, 3, h, cls('Highlight'))] if n == 'left' else []
R6 = (6, 6, 6, 6)
frame(s, 'normal', 6, 6, 6, 6, fill=None); s.margins('normal', 6, 6, 6, 6)
frame(s, 'hover', 6, 6, 6, 6, fill=cls('Text', 0.06), radius=R6); s.margins('hover', 6, 6, 6, 6)
frame(s, 'focus', 6, 6, 6, 6, fill=cls('Text', 0.06), radius=R6); s.margins('focus', 6, 6, 6, 6)
frame(s, 'selected', 6, 6, 6, 6, fill=cls('Text', 0.09), radius=R6, extra=bar); s.margins('selected', 6, 6, 6, 6)
frame(s, 'selected+hover', 6, 6, 6, 6, fill=cls('Text', 0.12), radius=R6, extra=bar); s.margins('selected+hover', 6, 6, 6, 6)
svgs['widgets/viewitem.svg'] = s

# task buttons: a short dash on the screen-edge side; the corners stay empty so the dash is centred
s = Sheet(STYLE)
TASK = {'normal': (None, cls('Text', 0.40)), 'focus': (None, cls('Highlight')),
        'hover': (cls('Text', 0.06), cls('Text', 0.40)), 'attention': (None, cls('NeutralText')),
        'minimized': (None, cls('Text', 0.20))}
for name, (bgfill, dash) in TASK.items():
    for loc in ['', 'south', 'north', 'east', 'west']:
        side = {'': 'b', 'south': 'b', 'north': 't', 'east': 'r', 'west': 'l'}[loc]
        if side in 'tb': L, T, R, B = 14, 6, 14, 6
        else: L, T, R, B = 6, 14, 6, 14
        def ex(n, x, y, w_, h_, side=side, dash=dash):
            if side == 'b' and n == 'bottom': return [rect(x, y + h_ - 3, w_, 2, dash)]
            if side == 't' and n == 'top': return [rect(x, y + 1, w_, 2, dash)]
            if side == 'r' and n == 'right': return [rect(x + w_ - 3, y, 2, h_, dash)]
            if side == 'l' and n == 'left': return [rect(x + 1, y, 2, h_, dash)]
            return []
        pre = f'{loc}-{name}' if loc else name
        frame(s, pre, L, T, R, B, fill=bgfill, radius=R6, extra=ex)
        s.margins(pre, 4, 4, 4, 4)
svgs['widgets/tasks.svg'] = s

for rel, sheet in svgs.items():
    w(f'{DT}/{rel}', sheet.svg())
w(f'{DT}/metadata.json', json.dumps({"KPlugin": {"Authors": AUTHOR,
    "Description": "Hairlines, soft shadows, one vermilion accent. Follows your colour scheme.",
    "Id": "Ma", "License": "CC-BY-SA-4.0", "Name": "Ma", "Version": VERSION},
    "X-Plasma-API-Minimum-Version": "6.0"}, indent=2) + '\n')
w(f'{DT}/plasmarc', "[ContrastEffect]\nenabled=false\n\n[BlurBehindEffect]\nenabled=false\n\n[AdaptiveTransparency]\nenabled=false\n")
STYLE_SVGS = {k: f'{DT}/{k}' for k in svgs}

# ------------------------------------------------------------------ aurorae (fixed colours per variant)
PL, PR, PT, PB = 18, 18, 14, 24
RAD, TT, BORDER = 10, 34, 2
SPREAD, DY = 18, 5
def deco_raster_shadow(P, active):
    L, T, R, B, C = PL + RAD, PT + TT, RAD + PR, BORDER + PB + 4, 8
    H, W = T + C + B, L + C + R
    sdf = rounded_rect_sdf(H, W, PL, PT + DY, W - PR, H - PB + DY, RAD, 2)
    a = shadow_alpha(sdf, SPREAD, P['shadow_a'] * (1.0 if active else 0.55))
    img = np.zeros((H, W, 4), np.uint8)
    img[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    return img, (L, T, R, B)

AUR = {}
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    s = Sheet()
    for pre, active in [('decoration', True), ('decoration-inactive', False)]:
        img, (L, T, R, B) = deco_raster_shadow(P, active)
        def body(n, x, y, w_, h_, L=L, T=T, R=R, B=B, active=active):
            # body rect inside the padded element; drawn per-element in element coords
            fill = hexp(P['win']); line = hexp(P['text'], 0.14 if active else 0.09)
            out = []
            if n == 'topleft':
                out += [corner_fill(x + PL, y + PT, w_ - PL, h_ - PT, RAD, 'tl', fill),
                        corner_line(x + PL, y + PT, w_ - PL, h_ - PT, RAD, 'tl', line)]
            elif n == 'topright':
                out += [corner_fill(x, y + PT, w_ - PR, h_ - PT, RAD, 'tr', fill),
                        corner_line(x, y + PT, w_ - PR, h_ - PT, RAD, 'tr', line)]
            elif n == 'top':
                out += [rect(x, y + PT, w_, h_ - PT, fill), rect(x, y + PT, w_, 1, line)]
            elif n == 'left':
                out += [rect(x + PL, y, w_ - PL, h_, fill), rect(x + PL, y, 1, h_, line)]
            elif n == 'right':
                out += [rect(x, y, w_ - PR, h_, fill), rect(x + w_ - PR - 1, y, 1, h_, line)]
            elif n == 'center':
                out += [rect(x, y, w_, h_, fill)]
            elif n == 'bottomleft':
                bh = h_ - PB
                out += [corner_fill(x + PL, y, w_ - PL, bh, 0, 'bl', fill), corner_line(x + PL, y, w_ - PL, bh, 0, 'bl', line)]
            elif n == 'bottomright':
                bh = h_ - PB
                out += [corner_fill(x, y, w_ - PR, bh, 0, 'br', fill), corner_line(x, y, w_ - PR, bh, 0, 'br', line)]
            elif n == 'bottom':
                bh = h_ - PB
                out += [rect(x, y, w_, bh, fill), rect(x, y + bh - 1, w_, 1, line)]
            return out
        frame(s, pre, L, T, R, B, fill=None, shadow_img=img, extra=body)
    for pre in ['decoration-maximized', 'decoration-maximized-inactive']:
        frame(s, pre, 2, TT, 2, 2, fill=hexp(P['win']))
    w(f'{AU}/decoration.svg', s.svg())

    # buttons
    G = {
        'close': '<path d="M7.5,7.5 L14.5,14.5 M14.5,7.5 L7.5,14.5" {s}/>',
        'minimize': '<path d="M7,11.5 L15,11.5" {s}/>',
        'maximize': '<rect x="7.5" y="7.5" width="7" height="7" rx="1.5" ry="1.5" {s}/>',
        'restore': '<rect x="7.5" y="9.5" width="5" height="5" rx="1" ry="1" {s}/><path d="M9.5,9.5 L9.5,8.5 Q9.5,7.5 10.5,7.5 L13.5,7.5 Q14.5,7.5 14.5,8.5 L14.5,11.5 Q14.5,12.5 13.5,12.5 L12.5,12.5" {s}/>',
        'keepabove': '<path d="M7.5,13 L11,9.5 L14.5,13" {s}/>',
        'keepbelow': '<path d="M7.5,9.5 L11,13 L14.5,9.5" {s}/>',
        'alldesktops': '<circle cx="11" cy="11" r="2.5" {f}/>',
        'shade': '<path d="M7.5,8.5 L14.5,8.5 M7.5,13 L11,10.5 L14.5,13" {s}/>',
        'help': '<path d="M8.8,9 C8.8,7.6 9.8,7 11,7 C12.3,7 13.2,7.8 13.2,8.9 C13.2,10.4 11,10.5 11,12.2" {s}/><circle cx="11" cy="14.6" r="0.9" {f}/>',
    }
    def glyph(kind, col, op):
        hx_ = hx(col)
        st = f'style="fill:none;stroke:{hx_};stroke-opacity:{op:.2f};stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round"'
        fl = f'style="fill:{hx_};fill-opacity:{op:.2f};stroke:none"'
        return G[kind].replace('{s}', st).replace('{f}', fl)
    def disc(col, op):
        return f'<circle cx="11" cy="11" r="10" style="fill:{hx(col)};fill-opacity:{op:.2f};stroke:none"/>'
    STATES = ['active', 'hover', 'pressed', 'inactive', 'hover-inactive', 'pressed-inactive', 'deactivated']
    AUR[P['id']] = {}
    for kind in G:
        parts = []
        for i, st in enumerate(STATES):
            ox = i * 26
            close = kind == 'close'
            if st == 'active': inner = glyph(kind, P['text'], 0.72)
            elif st == 'inactive': inner = glyph(kind, P['text'], 0.38)
            elif st == 'deactivated': inner = glyph(kind, P['text'], 0.18)
            elif st.startswith('hover'):
                inner = (disc(P['accent'], 1) + glyph(kind, (255, 255, 255), 1)) if close else (disc(P['text'], 0.10) + glyph(kind, P['text'], 1))
            else:
                inner = (disc(mix(P['accent'], (0, 0, 0), 0.15), 1) + glyph(kind, (255, 255, 255), 1)) if close else (disc(P['text'], 0.18) + glyph(kind, P['text'], 1))
            parts.append(f'<g id="{st}"><rect x="{ox}" y="0" width="22" height="22" style="fill:#000000;fill-opacity:0;stroke:none"/>'
                         f'<g transform="translate({ox},0)">{inner}</g></g>')
        w(f'{AU}/{kind}.svg', '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" '
          f'width="{26*len(STATES)}" height="22" viewBox="0 0 {26*len(STATES)} 22">\n' + '\n'.join(parts) + '\n</svg>\n')

    w(f"{AU}/{P['id']}rc", f"""[General]
ActiveTextColor={c(P['text'])}
InactiveTextColor={c(P['muted'])}
UseTextShadow=false
TitleAlignment=Center
TitleVerticalAlignment=Center
Animation=120
HaloActive=false
HaloInactive=false
DecorationPosition=0

[Layout]
BorderLeft={BORDER}
BorderRight={BORDER}
BorderBottom={BORDER}
TitleEdgeTop=6
TitleEdgeBottom=6
TitleEdgeLeft=8
TitleEdgeRight=8
TitleEdgeTopMaximized=6
TitleEdgeBottomMaximized=6
TitleEdgeLeftMaximized=8
TitleEdgeRightMaximized=8
TitleBorderLeft=10
TitleBorderRight=10
TitleHeight=22
ButtonWidth=22
ButtonHeight=22
ButtonSpacing=6
ButtonMarginTop=0
ButtonMarginTopMaximized=0
ExplicitButtonSpacer=10
PaddingTop={PT}
PaddingLeft={PL}
PaddingRight={PR}
PaddingBottom={PB}
""")
    meta_name = f"Ma {P['name']}"
    w(f'{AU}/metadata.desktop', f"""[Desktop Entry]
Name={meta_name}
Comment=Hairline frame, rounded top, soft shadow
X-KDE-PluginInfo-Author=Ma
X-KDE-PluginInfo-Name={P['id']}
X-KDE-PluginInfo-Version={VERSION}
X-KDE-PluginInfo-License=CC-BY-SA-4.0
X-KDE-PluginInfo-EnabledByDefault=true
""")
    w(f'{AU}/metadata.json', json.dumps({"KPlugin": {"Authors": AUTHOR, "Id": P['id'], "Name": meta_name,
        "Description": "Hairline frame, rounded top, soft shadow", "License": "CC-BY-SA-4.0", "Version": VERSION}}, indent=2) + '\n')

# ------------------------------------------------------------------ konsole
ANSI = {
    'MaSumi': [((40, 41, 46), (92, 92, 98)), ((224, 95, 72), (240, 132, 112)), ((143, 168, 106), (172, 196, 132)),
               ((212, 165, 74), (230, 192, 112)), ((112, 146, 190), (152, 182, 222)), ((170, 140, 190), (198, 172, 216)),
               ((100, 168, 170), (140, 198, 198)), ((200, 196, 188), (242, 238, 230))],
    'MaWashi': [((44, 45, 50), (118, 116, 110)), ((190, 60, 40), (214, 92, 72)), ((88, 122, 48), (112, 148, 70)),
                ((158, 108, 18), (186, 136, 40)), ((48, 88, 138), (76, 118, 170)), ((118, 78, 148), (146, 106, 176)),
                ((34, 118, 122), (60, 146, 150)), ((176, 172, 164), (214, 210, 202))],
}
KON = {}
for P in VARIANTS:
    bg = P['view'] if P is WASHI else P['win']
    K = {'Background': bg, 'BackgroundIntense': P['surf'], 'BackgroundFaint': bg,
         'Foreground': P['text'], 'ForegroundIntense': P['text'], 'ForegroundFaint': P['muted']}
    for i, (n, b) in enumerate(ANSI[P['id']]):
        K[f'Color{i}'] = n; K[f'Color{i}Intense'] = b; K[f'Color{i}Faint'] = mix(n, bg, 0.45)
    KON[P['id']] = K
    txt = ''.join(f'[{k}]\nColor={c(v)}\n\n' for k, v in K.items())
    txt += f"[General]\nAnchor=0.5,0.5\nBlur=false\nColorRandomization=false\nDescription=Ma {P['name']}\nFillStyle=Tile\nOpacity=1\nWallpaper=\nWallpaperFlipType=NoFlip\nWallpaperOpacity=1\n"
    w(f"{PKG}/konsole/{P['id']}.colorscheme", txt)

# ------------------------------------------------------------------ wallpapers
# images are no longer shipped (the installer sets a solid colour); WALLPAPERS=1 still draws them
if os.environ.get('WALLPAPERS') == '1':
    from mawall import make
    for P in VARIANTS:
        WP = f"{PKG}/wallpapers/{P['id']}"
        os.makedirs(f'{WP}/contents/images', exist_ok=True)
        big = make(P, 3440, 1440); big.save(f'{WP}/contents/images/3440x1440.png')
        make(P, 2560, 1080).save(f'{WP}/contents/images/2560x1080.png')
        big.resize((688, 288), Image.LANCZOS).save(f'{WP}/contents/screenshot.png')
        w(f'{WP}/metadata.json', json.dumps({"KPlugin": {"Authors": AUTHOR, "Id": P['id'],
            "Name": f"Ma {P['name']}", "License": "CC-BY-SA-4.0"}}, indent=2) + '\n')

# ------------------------------------------------------------------ global themes + splash
for P in VARIANTS:
    lid = f"org.kde.ma.{P['name'].lower()}.desktop"
    LNF = f'{PKG}/plasma/look-and-feel/{lid}'
    w(f'{LNF}/metadata.json', json.dumps({"KPackageStructure": "Plasma/LookAndFeel",
        "KPlugin": {"Authors": AUTHOR, "Description": f"Ma, {P['name'].lower()} variant: quiet neutrals, hairlines, one vermilion accent.",
                    "Id": lid, "License": "CC-BY-SA-4.0", "Name": f"Ma {P['name']}", "Version": VERSION},
        "X-Plasma-APIVersion": "2"}, indent=2) + '\n')
    icons = 'breeze-dark' if P is SUMI else 'breeze'
    w(f'{LNF}/contents/defaults', f"""[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme={P['id']}

[kdeglobals][Icons]
Theme={icons}

[plasmarc][Theme]
name=Ma

[kcminputrc][Mouse]
cursorTheme=breeze_cursors

[kwinrc][WindowSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][DesktopSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][org.kde.kdecoration2]
library=org.kde.kwin.aurorae
theme=__aurorae__svg__{P['id']}
""")
    w(f'{LNF}/contents/splash/Splash.qml', f"""import QtQuick

Rectangle {{
    id: root
    color: "{hx(P['wall_top'])}"

    property int stage

    Item {{
        id: content
        anchors.centerIn: parent
        width: 180
        height: 28 + 36 + 2
        opacity: 0

        Rectangle {{
            id: sun
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            width: 28
            height: 28
            radius: 14
            color: "{hx(P['sun'])}"
        }}

        Rectangle {{
            id: track
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            width: parent.width
            height: 2
            radius: 1
            color: "{hx(P['line'])}"

            Rectangle {{
                height: parent.height
                radius: 1
                color: "{hx(P['text'])}"
                opacity: 0.55
                width: parent.width * Math.min(root.stage, 6) / 6
                Behavior on width {{ NumberAnimation {{ duration: 400; easing.type: Easing.OutCubic }} }}
            }}
        }}

        NumberAnimation on opacity {{ from: 0; to: 1; duration: 600; easing.type: Easing.OutCubic; running: true }}
    }}
}}
""")
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import aurorae_fix; aurorae_fix.fix_all(PKG)   # KWin needs '<state>-center' button elements
print('built')
