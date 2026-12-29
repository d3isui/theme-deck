"""Bokeh — a tiled-window desk at night: slate panels with thick grey borders over blurred city lights,
soft pastel accents and a polybar-style status line. Dark 'Slate', light 'Fog'."""
import sys, os, math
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
SLATE = dict(key='slate', label='Slate (dark)', id='BokehSlate', name='Bokeh Slate',
    win=(38, 50, 56), view=(31, 41, 46), surf=(50, 64, 70), header=(38, 50, 56), text=(200, 212, 216), muted=(122, 142, 150),
    accent=(128, 203, 196), selbg=(84, 112, 124), seltext=(236, 240, 242), link=(130, 170, 255), visited=(199, 146, 234), pos=(195, 232, 141),
    neu=(255, 203, 107), neg=(240, 113, 120), hover=(128, 203, 196), comp_bg=(226, 232, 234), comp_text=(38, 50, 56), icons='breeze-dark',
    frame=(172, 182, 188), teal=(128, 203, 196), sha=0.40)
FOG = dict(key='fog', label='Fog (light)', id='BokehFog', name='Bokeh Fog',
    win=(226, 232, 234), view=(240, 244, 245), surf=(210, 218, 221), header=(226, 232, 234), text=(36, 48, 54), muted=(96, 116, 124),
    accent=(0, 128, 118), selbg=(60, 110, 130), seltext=(255, 255, 255), link=(40, 92, 200), visited=(130, 70, 170), pos=(80, 140, 40),
    neu=(190, 130, 0), neg=(196, 60, 70), hover=(0, 128, 118), comp_bg=(38, 50, 56), comp_text=(200, 212, 216), icons='breeze',
    frame=(92, 106, 112), teal=(0, 128, 118), sha=0.20)
VARIANTS = (FOG, SLATE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is SLATE:
        ansi = [((50, 64, 70), (110, 130, 138)), ((240, 113, 120), (255, 150, 156)), ((195, 232, 141), (214, 242, 176)), ((255, 203, 107), (255, 222, 150)),
                ((130, 170, 255), (170, 196, 255)), ((199, 146, 234), (220, 184, 244)), ((128, 203, 196), (170, 224, 218)), ((200, 212, 216), (246, 250, 252))]
    else:
        ansi = [((36, 48, 54), (96, 116, 124)), ((196, 60, 70), (220, 96, 104)), ((80, 140, 40), (110, 170, 70)), ((180, 122, 0), (214, 160, 40)),
                ((40, 92, 200), (80, 130, 226)), ((130, 70, 170), (164, 110, 200)), ((0, 128, 118), (40, 164, 154)), ((196, 206, 210), (250, 252, 253))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: thick grey frames
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def thick(n, x, y, w_, h_):
    return inner_line(n, x, y, w_, h_, 0, 0, INK(0.62)) + inner_line(n, x, y, w_, h_, 0, 1, INK(0.62)) + inner_line(n, x, y, w_, h_, 0, 2, INK(0.62))
look = dict(
    dialog=dict(borders=(8, 8, 8, 8), r=0, fill=cls('Background', 0.97), extra=thick, margins=(14, 12, 14, 12)),
    header=dict(header=dict(borders=(8, 8, 8, 2), r=0, fill=cls('Background', 0.97),
                            extra=lambda n, x, y, w_, h_: (thick(n, x, y, w_, h_ + 8) if not n.startswith('bottom') else [rect(x, y + h_ - 1, w_, 1, INK(0.25))]),
                            margins=(14, 12, 14, 12)),
                footer=dict(borders=(8, 2, 8, 8), r=0, fill=cls('Background', 0.97),
                            extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 1, INK(0.25))] if n.startswith('top') else thick(n, x, y - 8, w_, h_ + 8)),
                            margins=(14, 12, 14, 12))),
    panel=dict(borders=(4, 4, 4, 4), r=0, fill=cls('Background', 0.94), line=INK(0.22), margins=(6, 3, 6, 3)),
    tooltip=dict(borders=(6, 6, 6, 6), r=0, fill=cls('Background'), extra=thick, margins=(10, 7, 10, 7)),
    widget=dict(borders=(8, 8, 8, 8), r=0, fill=cls('Background', 0.92), extra=thick, margins=(16, 14, 16, 14)),
    viewitem=dict(borders=(4, 4, 4, 4), margins=(8, 4, 8, 4),
                  hover=dict(r=0, fill=INK(0.07)), focus=dict(r=0, line=INK(0.5)),
                  selected=dict(r=0, fill=cls('Highlight', 0.85)), **{'selected+hover': dict(r=0, fill=cls('Highlight'))}),
    task_pad=(5, 2),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 10, 6)),
        'focus': dict(borders=task_borders(side, 10, 6), r=0, fill=INK(0.08), extra=pill_extra(side, cls('PositiveText'), 2, 0)),
        'hover': dict(borders=task_borders(side, 10, 6), r=0, fill=INK(0.06)),
        'attention': dict(borders=task_borders(side, 10, 6), r=0, fill=cls('NegativeText', 0.2), extra=pill_extra(side, cls('NegativeText'), 2, 0)),
        'minimized': dict(borders=task_borders(side, 10, 6), extra=pill_extra(side, INK(0.3), 1, 0)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Bokeh'
STYLE_SVGS = style_pack(DT, 'Bokeh', 'Bokeh', 'Thick grey frames on slate. Follows your colour scheme.', stylemap(SLATE), look)

# ------------------------------------------------------------------ aurorae: 3px grey frame, slim title, dot buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=12, PR=12, PT=8, PB=16, TT=26, BORD=3, TLW=12 + 10, TRW=12 + 10, BH=16 + 3 + 6, rtop=0,
             shadow=(14, P['sha'], P['sha'] * 0.5, 4, (0, 0, 0)))
    painter = std_body(P, g, fill=hexp(P['win']), line=None, rtop=0,
                       extras=lambda n, active, bx0, by0, bw, bh, P=P: (
                           ([rect(bx0, by0, bw, 3, hexp(P['frame'] if active else P['muted'], 1 if active else 0.6))] if n in ('topleft', 'top', 'topright') else []) +
                           ([rect(bx0, by0, 3, bh, hexp(P['frame'] if active else P['muted'], 1 if active else 0.6))] if n in ('topleft', 'left', 'bottomleft') else []) +
                           ([rect(bx0 + bw - 3, by0, 3, bh, hexp(P['frame'] if active else P['muted'], 1 if active else 0.6))] if n in ('topright', 'right', 'bottomright') else []) +
                           ([rect(bx0, by0 + bh - 3, bw, 3, hexp(P['frame'] if active else P['muted'], 1 if active else 0.6))] if n.startswith('bottom') else []) +
                           ([rect(bx0, by0 + 26 - 1, bw, 1, hexp(P['text'], 0.12))] if n.replace('max-', '') in ('topleft', 'top', 'topright') else [])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def dot(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        col = {'close': P['neg'], 'minimize': P['neu'], 'maximize': P['pos'], 'restore': P['pos']}.get(kind, P['muted'])
        if dim: col = P['muted']
        op = 0.35 if st.startswith('deactivated') else 1
        r = 6 if (hov or prs) else 4.5
        out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{op * (0.8 if prs else 1)}"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, dot, size=(16, 16))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (5, 5), (10, 10), 16, 16, 16, 6, (10, 10)))
    aurorae_meta(AU, P['id'], P['name'], 'A 3px grey frame, slim title and coloured dot buttons')

# ------------------------------------------------------------------ wallpaper: city lights out of focus
import cv2
def wall(P):
    dark = P is SLATE
    def make(W, H):
        w4, h4 = W // 4, H // 4
        rng = np.random.default_rng(31)
        Y = np.linspace(0, 1, h4, dtype=np.float32)[:, None, None]
        top, bot = (np.array((14, 20, 26.)), np.array((40, 50, 56.))) if dark else (np.array((214, 222, 228.)), np.array((236, 232, 226.)))
        img = (top + (bot - top) * Y) * np.ones((1, w4, 1), np.float32)
        warm = [(255, 170, 80), (255, 200, 120), (255, 230, 190), (250, 140, 90), (140, 220, 210), (255, 255, 240)]
        lights = np.zeros((h4, w4, 3), np.float32)
        for _ in range(190):   # additive discs, like real out-of-focus lights
            x = rng.uniform(0, w4); y = h4 * (0.40 + 0.60 * rng.beta(2.4, 1.5))
            r = rng.uniform(2, 11) * (0.5 + y / h4)
            c = np.array(warm[rng.integers(len(warm))], np.float32) * rng.uniform(0.18, 0.55)
            layer = np.zeros((h4, w4, 3), np.float32)
            cv2.circle(layer, (int(x), int(y)), int(r), c.tolist(), -1, cv2.LINE_AA)
            lights += layer
        lights = cv2.GaussianBlur(lights, (0, 0), 1.6)
        img = img + lights if dark else img * (1 - 0.0012 * lights.mean(axis=2, keepdims=True)) + lights * 0.55
        img = cv2.GaussianBlur(img, (0, 0), 1.2)
        img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
        img += np.random.default_rng(6).normal(0, 1.8, (H, W, 1))
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.bokeh.{P['key']}.desktop", P['name'], 'Slate panels with thick grey frames over city lights.', P['id'], 'Bokeh', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(P['teal']), 'bokeh', 'starting services', 'Fira Mono', 'bar', letter=6, weight='Font.Medium', size=44))

install_widget(HERE, PKG, 'org.kde.bokeh.units')
write_env(ROOT, 'Bokeh', 'bokeh', VARIANTS, 'slate', 'light=fog dark=slate day=fog night=slate', lambda P: 'Bokeh',
          widgets='org.kde.bokeh.units@60,60,380,560',
          extra={'WM_FONT': 'Fira Mono,10,-1,5,500,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
