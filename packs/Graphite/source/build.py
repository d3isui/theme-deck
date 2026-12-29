"""Graphite — monochrome tiles: thin rounded hairline frames, blocky digits, a bar visualizer.
Dark 'Carbon', light 'Chalk'."""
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
CARBON = dict(key='carbon', label='Carbon (dark)', id='GraphiteCarbon', name='Graphite Carbon',
    win=(28, 28, 28), view=(21, 21, 21), surf=(38, 38, 38), header=(28, 28, 28), text=(228, 228, 228), muted=(132, 132, 132),
    accent=(228, 228, 228), selbg=(212, 212, 212), seltext=(18, 18, 18), link=(196, 196, 196), visited=(164, 164, 164), pos=(176, 206, 176),
    neu=(222, 204, 146), neg=(232, 134, 124), hover=(228, 228, 228), comp_bg=(232, 232, 230), comp_text=(26, 26, 26), icons='breeze-dark',
    ink=(228, 228, 228))
CHALK = dict(key='chalk', label='Chalk (light)', id='GraphiteChalk', name='Graphite Chalk',
    win=(233, 233, 231), view=(243, 243, 241), surf=(221, 221, 219), header=(233, 233, 231), text=(26, 26, 26), muted=(110, 110, 110),
    accent=(30, 30, 30), selbg=(40, 40, 40), seltext=(242, 242, 240), link=(56, 56, 56), visited=(90, 90, 90), pos=(66, 116, 66),
    neu=(146, 116, 36), neg=(168, 58, 48), hover=(30, 30, 30), comp_bg=(28, 28, 28), comp_text=(228, 228, 228), icons='breeze',
    ink=(26, 26, 26))
VARIANTS = (CHALK, CARBON)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CARBON:
        ansi = [((40, 40, 40), (110, 110, 110)), ((200, 120, 112), (232, 160, 150)), ((156, 190, 156), (190, 220, 190)), ((206, 190, 136), (232, 220, 176)),
                ((150, 170, 196), (186, 202, 222)), ((184, 160, 196), (212, 194, 222)), ((150, 190, 190), (190, 220, 220)), ((200, 200, 200), (250, 250, 250))]
    else:
        ansi = [((26, 26, 26), (110, 110, 110)), ((160, 56, 46), (196, 90, 80)), ((60, 110, 60), (90, 140, 90)), ((130, 104, 30), (170, 140, 60)),
                ((50, 80, 120), (84, 114, 156)), ((106, 70, 120), (140, 104, 156)), ((50, 110, 110), (84, 146, 146)), ((190, 190, 188), (250, 250, 248))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: hairline tiles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
tile = lambda r, m, fill=0.94: dict(borders=(r + 2, r + 2, r + 2, r + 2), r=r, fill=cls('Background', fill), line=INK(0.78), lw=1.5, margins=m)
look = dict(
    dialog=tile(10, (14, 14, 14, 14), 0.97),
    header=dict(header=dict(borders=(12, 12, 12, 3), r=(10, 10, 0, 0), fill=cls('Background', 0.97), line=INK(0.78), lw=1.5, line_sides='ltr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, INK(0.25))] if n.startswith('bottom') else [],
                            margins=(14, 14, 14, 14)),
                footer=dict(borders=(12, 3, 12, 12), r=(0, 0, 10, 10), fill=cls('Background', 0.97), line=INK(0.78), lw=1.5, line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, INK(0.25))] if n.startswith('top') else [], margins=(14, 14, 14, 14))),
    panel=tile(10, (10, 3, 10, 3), 0.92),
    tooltip=tile(8, (10, 7, 10, 7), 0.98),
    widget=tile(12, (18, 16, 18, 16), 0.90),
    viewitem=dict(borders=(6, 6, 6, 6), margins=(9, 5, 9, 5),
                  hover=dict(r=5, fill=INK(0.07)), focus=dict(r=5, line=INK(0.5)),
                  selected=dict(r=5, fill=cls('Highlight', 0.22), line=INK(0.6)),
                  **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.30), line=INK(0.8))}),
    task_pad=(5, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 10, 8)),
        'focus': dict(borders=task_borders(side, 10, 8), r=8, fill=INK(0.12), line=INK(0.7), lw=1.5),
        'hover': dict(borders=task_borders(side, 10, 8), r=8, fill=INK(0.07)),
        'attention': dict(borders=task_borders(side, 10, 8), r=8, line=cls('NegativeText'), lw=1.5),
        'minimized': dict(borders=task_borders(side, 10, 8), extra=pill_extra(side, INK(0.3), 2, 2)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Graphite'
STYLE_SVGS = style_pack(DT, 'Graphite', 'Graphite', 'Hairline monochrome tiles. Follows your colour scheme.', stylemap(CARBON), look)

# ------------------------------------------------------------------ aurorae: a hairline tile; small square buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=14, PR=14, PT=10, PB=18, TT=30, BORD=2, TLW=14 + 12, TRW=14 + 12, BH=18 + 2 + 6, rtop=10,
             shadow=(16, 0.35 if P is CARBON else 0.16, 0.18, 4, (0, 0, 0)))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['ink'], 0.80 if a else 0.30), rtop=10)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def sq(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.3 if st.startswith('deactivated') else (0.45 if dim else 0.9)
        k = 4.5
        if kind == 'close': shape = f'M{cx-k},{cy-k} L{cx+k},{cy+k} M{cx+k},{cy-k} L{cx-k},{cy+k}'
        elif kind == 'minimize': shape = f'M{cx-k},{cy+k} L{cx+k},{cy+k}'
        elif kind in ('maximize', 'restore'): shape = f'M{cx-k},{cy-k} L{cx+k},{cy-k} L{cx+k},{cy+k} L{cx-k},{cy+k} Z'
        else: shape = f'M{cx-1},{cy} L{cx+1},{cy}'
        out = []
        if hov or prs: out.append(f'<rect x="{cx-9}" y="{cy-9}" width="18" height="18" rx="4" style="fill:{hx(P["ink"])};fill-opacity:{0.9 if prs else 0.16}"/>')
        col = P['win'] if prs else P['ink']
        out.append(f'<path d="{shape}" style="fill:none;stroke:{hx(col)};stroke-width:1.5;stroke-linecap:square;stroke-opacity:{1 if (hov or prs) else op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, sq, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['ink'], P['muted'], 'Left'),
               rc_layout(g, (4, 4), (12, 12), 22, 22, 22, 4, (12, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'A hairline tile with small square buttons')

# ------------------------------------------------------------------ wallpaper: faint shards and a dot grid
import cv2
def wall(P):
    dark = P is CARBON
    def make(W, H):
        s_ = H / 1440
        base = np.array(P['win'], np.float32) * (0.85 if dark else 1.0)
        img = np.zeros((H, W, 3), np.float32) + base
        sh = np.zeros((H, W), np.float32)
        for x0, wd, a in ((0.46, 0.16, 1.0), (0.66, 0.06, 0.6), (0.76, 0.10, 0.8), (0.94, 0.03, 0.5)):   # slanted slabs of light
            sk = int(0.30 * H)
            cv2.fillPoly(sh, [np.array([(int(x0 * W), 0), (int((x0 + wd) * W), 0), (int((x0 + wd) * W) - sk, H), (int(x0 * W) - sk, H)])], a, cv2.LINE_AA)
        sh = cv2.GaussianBlur(sh, (0, 0), 2 * s_)
        img += sh[..., None] * (14 if dark else -12)
        step = int(32 * s_)
        dots = np.zeros((H, W), np.float32); dots[step // 2::step, step // 2::step] = 1
        img += cv2.dilate(dots, np.ones((2, 2)))[..., None] * (22 if dark else -26)
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
        vig = (((X - W / 2) / W) ** 2 + ((Y - H / 2) / H) ** 2)
        img -= vig[..., None] * (40 if dark else 24)
        img += np.random.default_rng(8).normal(0, 1.5, (H, W, 1))
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.graphite.{P['key']}.desktop", P['name'], 'Monochrome hairline tiles.', P['id'], 'Graphite', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['ink']), hx(P['ink']), 'GRAPHITE', '', 'Silkscreen', 'blocks', letter=6, weight='Font.Normal', size=54))

install_widget(HERE, PKG, 'org.kde.graphite.pixelclock')
write_env(ROOT, 'Graphite', 'graphite', VARIANTS, 'carbon', 'light=chalk dark=carbon day=chalk night=carbon', lambda P: 'Graphite',
          widgets='org.kde.graphite.pixelclock@60,70,560,330')
print('built', ROOT)
