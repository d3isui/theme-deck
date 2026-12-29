"""Bayside — a desktop in the spirit of the classic Mac: a top menu bar with the app's menus, a dock,
traffic-light buttons on the left, big soft shadows. Light and dark."""
import sys, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, YEL, GRN = ((255, 95, 87), (226, 70, 63)), ((254, 188, 46), (223, 160, 35)), ((40, 200, 64), (29, 173, 43))
LIGHT = dict(key='light', label='Light', id='BaysideLight', name='Bayside Light',
    win=(236, 236, 238), view=(255, 255, 255), surf=(226, 226, 230), header=(236, 236, 238), text=(29, 29, 31), muted=(110, 110, 115),
    accent=(0, 122, 255), selbg=(0, 99, 225), seltext=(255, 255, 255), link=(0, 102, 214), visited=(120, 80, 200), pos=(40, 167, 69),
    neu=(230, 150, 0), neg=(230, 55, 45), comp_bg=(30, 30, 32), comp_text=(245, 245, 247), icons='breeze',
    inact=((208, 208, 210), (192, 192, 196)), sha=0.26)
DARK = dict(key='dark', label='Dark', id='BaysideDark', name='Bayside Dark',
    win=(42, 42, 44), view=(30, 30, 30), surf=(54, 54, 56), header=(42, 42, 44), text=(245, 245, 247), muted=(152, 152, 157),
    accent=(10, 132, 255), selbg=(10, 96, 210), seltext=(255, 255, 255), link=(64, 156, 255), visited=(191, 90, 242), pos=(48, 209, 88),
    neu=(255, 179, 64), neg=(255, 69, 58), comp_bg=(236, 236, 238), comp_text=(29, 29, 31), icons='breeze-dark',
    inact=((78, 78, 80), (66, 66, 68)), sha=0.55)
VARIANTS = (LIGHT, DARK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is LIGHT:
        ansi = [((29, 29, 31), (110, 110, 115)), ((200, 40, 34), (240, 70, 60)), ((30, 150, 56), (40, 180, 70)), ((180, 130, 0), (220, 170, 0)),
                ((0, 90, 210), (0, 122, 255)), ((160, 60, 190), (190, 90, 230)), ((20, 140, 180), (60, 180, 220)), ((190, 190, 196), (246, 246, 248))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], (255, 255, 255), P['text'], ansi, bg_intense=(242, 242, 247), fg_faint=P['muted'])
    else:
        ansi = [((40, 40, 42), (110, 110, 115)), ((255, 69, 58), (255, 120, 110)), ((48, 209, 88), (110, 230, 140)), ((255, 214, 10), (255, 230, 110)),
                ((10, 132, 255), (100, 180, 255)), ((191, 90, 242), (218, 150, 250)), ((100, 210, 255), (160, 230, 255)), ((200, 200, 205), (255, 255, 255))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], (30, 30, 30), (235, 235, 240), ansi, bg_intense=(44, 44, 46), fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style (top bar + dock)
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos'])}
HAIR = cls('Text', 0.14)
dock = dict(borders=(18, 18, 18, 18), r=18, fill=cls('Background', 0.62), line=cls('Text', 0.16), margins=(8, 4, 8, 4),
            extra=lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, 18, 1, hexp((255, 255, 255), 0.10)),
            shadow=(24, 18, 0.30, 6))
menubar = dict(borders=(2, 2, 2, 2), r=0, fill=cls('Background', 0.70), line=cls('Text', 0.08), margins=(6, 1, 6, 1))
look = dict(
    dialog=dict(borders=(12, 12, 12, 12), r=12, fill=cls('Background', 0.90), line=cls('Text', 0.14), margins=(12, 12, 12, 12), shadow=(28, 12, 0.32, 8)),
    header=dict(header=dict(borders=(12, 12, 12, 2), r=(12, 12, 0, 0), fill=cls('Background', 0.5), line=cls('Text', 0.14), line_sides='ltr',
                            extra=lambda n, x, y, w_, h_: [rect(x + (1 if n == 'bottomleft' else 0), y + h_ - 1, w_ - (1 if n != 'bottom' else 0), 1, cls('Text', 0.10))] if n.startswith('bottom') else [],
                            margins=(12, 12, 12, 12)),
                footer=dict(borders=(12, 2, 12, 12), r=(0, 0, 12, 12), fill=cls('Background', 0.5), line=cls('Text', 0.14), line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, cls('Text', 0.10))] if n.startswith('top') else [], margins=(12, 12, 12, 12))),
    panel=dock, panel_by_loc={'north': menubar, '': dock, 'south': dock, 'east': dock, 'west': dock},
    tooltip=dict(borders=(8, 8, 8, 8), r=7, fill=cls('Background', 0.94), line=cls('Text', 0.14), margins=(10, 6, 10, 6), shadow=(14, 7, 0.28, 3)),
    widget=dict(borders=(20, 20, 20, 20), r=20, fill=cls('Background', 0.78), line=cls('Text', 0.10), margins=(18, 18, 18, 18), shadow=(24, 20, 0.22, 6)),
    viewitem=dict(borders=(6, 6, 6, 6), margins=(8, 5, 8, 5),
                  hover=dict(r=6, fill=cls('Text', 0.07)), focus=dict(r=6, line=cls('Highlight', 0.6)),
                  selected=dict(r=6, fill=cls('Highlight', 0.22)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.30))}),
    task_pad=(6, 3),
    tasks=lambda name, side: {
        # the dock's running dot: caps live in the corners, so the middle stays tiny on dock-sized buttons
        'normal': dict(borders=task_borders(side, 24, 8), extra=pill_extra(side, cls('Text', 0.55), 4, 1)),
        'focus': dict(borders=task_borders(side, 24, 8), extra=pill_extra(side, cls('Text', 0.85), 4, 1)),
        'hover': dict(borders=task_borders(side, 10, 8), r=10, fill=cls('Text', 0.08), extra=pill_extra(side, cls('Text', 0.55), 4, 1)),
        'attention': dict(borders=task_borders(side, 24, 8), extra=pill_extra(side, cls('NeutralText'), 4, 1)),
        'minimized': dict(borders=task_borders(side, 24, 8), extra=pill_extra(side, cls('Text', 0.30), 4, 1)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Bayside'
STYLE_SVGS = style_pack(DT, 'Bayside', 'Bayside', 'Translucent menu bar and dock, soft popovers. Follows your colour scheme.', stylemap(LIGHT), look, blur=True)

# ------------------------------------------------------------------ aurorae: traffic lights, centred title, big shadow
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=30, PR=30, PT=20, PB=42, TT=34, BORD=1, TLW=30 + 12, TRW=30 + 12, BH=42 + 1 + 6, rtop=11,
             shadow=(32, P['sha'], P['sha'] * 0.5, 12, (0, 0, 0)))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['text'], 0.18 if a else 0.12), rtop=11,
                       title_rule=lambda a, P=P: hexp(P['text'], 0.06))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def light(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        fill, edge = {'close': RED, 'minimize': YEL, 'maximize': GRN, 'restore': GRN}.get(kind, ((150, 150, 155), (130, 130, 135)))
        if st in ('inactive', 'deactivated'): fill, edge = P['inact']
        prs = st.startswith('pressed')
        if prs: fill = mix(fill, (0, 0, 0), 0.18)
        out = [f'<circle cx="{cx}" cy="{cy}" r="6" style="fill:{hx(fill)};stroke:{hx(edge)};stroke-width:0.8"/>']
        if st.startswith('hover') or prs:
            G = {'close': f'M{cx-2.4},{cy-2.4} L{cx+2.4},{cy+2.4} M{cx+2.4},{cy-2.4} L{cx-2.4},{cy+2.4}',
                 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}',
                 'maximize': f'M{cx-2.8},{cy-2.8} L{cx+0.6},{cy-2.8} L{cx-2.8},{cy+0.6} Z M{cx+2.8},{cy+2.8} L{cx-0.6},{cy+2.8} L{cx+2.8},{cy-0.6} Z',
                 'restore': f'M{cx-0.4},{cy-0.4} L{cx-3.6},{cy-0.4} L{cx-0.4},{cy-3.6} Z M{cx+0.4},{cy+0.4} L{cx+3.6},{cy+0.4} L{cx+0.4},{cy+3.6} Z'}.get(kind, f'M{cx-1},{cy} L{cx+1},{cy}')
            filled = kind in ('maximize', 'restore')
            st_ = 'fill:#4d0000;fill-opacity:0.6;stroke:none' if filled else 'fill:none;stroke:#4d0000;stroke-opacity:0.6;stroke-width:1.3;stroke-linecap:round'
            if kind == 'minimize': st_ = st_.replace('#4d0000', '#6b4600')
            if kind in ('maximize', 'restore'): st_ = st_.replace('#4d0000', '#0a4a12')
            out.append(f'<path d="{G}" style="{st_}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, light, size=(16, 16))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center', extra={'LeftButtons': 'XIA', 'RightButtons': ''}),
               rc_layout(g, (8, 8), (12, 12), 18, 16, 16, 8, (12, 12), extra={'ButtonMarginTop': 1}))
    aurorae_meta(AU, P['id'], P['name'], 'Traffic lights on the left, centred title, soft shadow')

# ------------------------------------------------------------------ menu-bar mark (symbolic, recoloured by Plasma)
w(f'{ROOT}/assets/bayside-symbolic.svg', '''<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">
<style type="text/css" id="current-color-scheme">.ColorScheme-Text { color:#232629; }</style>
<path class="ColorScheme-Text" style="fill:currentColor" d="M8 1.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zm0 1.3a5.2 5.2 0 0 1 5.1 4.2c-1.1-.8-2.2-.8-3.3-.1-1.2.8-2.4.8-3.6 0-1.1-.7-2.2-.7-3.3.1A5.2 5.2 0 0 1 8 2.8zm-5 6.4c1.1-.8 2.2-.8 3.3-.1 1.2.8 2.4.8 3.6 0 1.1-.7 2.2-.7 3.2 0A5.2 5.2 0 0 1 8 13.2a5.2 5.2 0 0 1-5-4z"/>
</svg>
''')

# ------------------------------------------------------------------ wallpapers: soft flowing colour
import cv2
def wall(P):
    light = P is LIGHT
    def make(W, H):
        w4, h4 = W // 4, H // 4
        Y, X = np.mgrid[0:h4, 0:w4].astype(np.float32)
        img = np.zeros((h4, w4, 3), np.float32) + (np.array((232, 238, 246)) if light else np.array((8, 10, 22)))
        bands = [((80, 170, 255), 0.30, 0.10, 1.6, 0.0), ((120, 220, 210), 0.48, 0.09, 1.2, 1.5), ((255, 180, 150), 0.66, 0.08, 2.0, 3.0),
                 ((150, 120, 255), 0.82, 0.10, 1.4, 4.2)]
        for col, y0, thick, freq, ph in bands:
            yc = (y0 + 0.08 * np.sin(X / w4 * np.pi * freq + ph)) * h4
            a = np.exp(-((Y - yc) / (thick * h4)) ** 2)
            c = np.array(col, np.float32) * (1.0 if light else 0.55)
            img = img * (1 - a[..., None] * 0.75) + c * a[..., None] * 0.75
        img = cv2.GaussianBlur(img, (0, 0), 12)
        img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
        img += np.random.default_rng(5).normal(0, 1.1, (H, W, 1))
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.bayside.{P['key']}.desktop", P['name'], 'Menu bar, dock and traffic lights.', P['id'], 'Bayside', P['id'], P['icons'],
        splash_qml('#000000' if P is DARK else '#f2f2f4', '#f5f5f7' if P is DARK else '#1d1d1f', hx(P['accent']), 'Bayside', '', 'sans-serif', 'bar', letter=1, weight='Font.Light', size=44))

# ------------------------------------------------------------------ hook: menu bar + dock + buttons on the left
install_widget(HERE, PKG, 'org.kde.bayside.rings')
write_env(ROOT, 'Bayside', 'bayside', VARIANTS, 'light', 'day=light night=dark', lambda P: 'Bayside',
          widgets='org.kde.bayside.rings@60,80,360,200', extra={'KICKOFF_ICON': 'assets/bayside-symbolic.svg'})
print('built', ROOT)
