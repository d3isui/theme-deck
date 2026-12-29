"""Wild Encounter — handheld monster-catching RPG vibes: battle text boxes with double borders, HP plates,
pixel tall grass. Light 'Route' (white text boxes over a grass field), dark 'Field Guide' (a red handheld
device with a blue lens and three status lights)."""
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
ROUTE = dict(key='route', label='Route (light)', id='WildEncounterRoute', name='Wild Encounter Route',
    win=(248, 248, 240), view=(255, 255, 250), surf=(232, 240, 224), header=(248, 248, 240), text=(40, 48, 56), muted=(112, 120, 128),
    accent=(56, 168, 72), selbg=(72, 152, 88), seltext=(255, 255, 255), link=(48, 104, 200), visited=(150, 80, 170), pos=(72, 192, 80),
    neu=(240, 184, 24), neg=(232, 72, 56), hover=(56, 168, 72), comp_bg=(32, 34, 42), comp_text=(236, 238, 240), icons='breeze',
    frame=(64, 80, 96), trim=(104, 184, 120), red=(214, 40, 52), lens=(64, 168, 255))
GUIDE = dict(key='fieldguide', label='Field Guide (dark)', id='WildEncounterFieldGuide', name='Wild Encounter Field Guide',
    win=(32, 34, 42), view=(22, 24, 30), surf=(46, 48, 58), header=(204, 32, 48), text=(236, 238, 240), muted=(150, 156, 166),
    accent=(64, 170, 255), selbg=(210, 40, 58), seltext=(255, 255, 255), link=(110, 182, 255), visited=(200, 150, 255), pos=(90, 214, 110),
    neu=(250, 206, 60), neg=(255, 90, 80), hover=(64, 170, 255), comp_bg=(248, 248, 240), comp_text=(40, 48, 56), icons='breeze-dark',
    frame=(16, 16, 20), trim=(204, 32, 48), red=(204, 32, 48), lens=(64, 170, 255))
VARIANTS = (ROUTE, GUIDE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is GUIDE:
        ansi = [((46, 48, 58), (120, 126, 140)), ((255, 90, 80), (255, 140, 130)), ((90, 214, 110), (150, 236, 160)), ((250, 206, 60), (255, 226, 130)),
                ((64, 170, 255), (140, 200, 255)), ((210, 130, 230), (230, 180, 245)), ((80, 210, 210), (150, 232, 232)), ((210, 214, 220), (255, 255, 255))]
    else:
        ansi = [((40, 48, 56), (112, 120, 128)), ((214, 40, 52), (232, 72, 56)), ((56, 150, 64), (72, 192, 80)), ((200, 150, 10), (240, 184, 24)),
                ((48, 104, 200), (80, 140, 230)), ((150, 80, 170), (180, 120, 200)), ((30, 140, 150), (60, 180, 186)), ((200, 204, 196), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: battle text boxes (double border)
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def boxline(r):
    def ex(n, x, y, w_, h_):
        return (inner_line(n, x, y, w_, h_, r, 0, INK(0.9)) + inner_line(n, x, y, w_, h_, r, 1, INK(0.9)) + inner_line(n, x, y, w_, h_, r, 2, INK(0.9)) +
                inner_line(n, x, y, w_, h_, max(r - 4, 0), 4, cls('Highlight', 0.9)) + inner_line(n, x, y, w_, h_, max(r - 4, 0), 5, cls('Highlight', 0.9)))
    return ex
tb = lambda r, m, fill=0.99: dict(borders=(r + 6, r + 6, r + 6, r + 6), r=r, fill=cls('Background', fill), extra=boxline(r), margins=m)
look = dict(
    dialog=tb(8, (16, 16, 16, 16)),
    header=dict(header=dict(borders=(14, 14, 14, 3), r=(8, 8, 0, 0), fill=cls('Background', 0.99),
                            extra=lambda n, x, y, w_, h_: (boxline(8)(n, x, y, w_, h_ + 10) if not n.startswith('bottom') else [rect(x, y + h_ - 2, w_, 2, INK(0.3))]),
                            margins=(16, 16, 16, 16)),
                footer=dict(borders=(14, 3, 14, 14), r=(0, 0, 8, 8), fill=cls('Background', 0.99),
                            extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, INK(0.3))] if n.startswith('top') else boxline(8)(n, x, y - 10, w_, h_ + 10)),
                            margins=(16, 16, 16, 16))),
    panel=tb(10, (10, 4, 10, 4), 0.97),
    tooltip=tb(6, (12, 9, 12, 9)),
    widget=tb(10, (20, 18, 20, 18), 0.96),
    viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                  hover=dict(r=4, fill=INK(0.07)), focus=dict(r=4, line=cls('Highlight')),
                  selected=dict(r=4, fill=cls('Highlight', 0.25), line=cls('Highlight')), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.35), line=cls('Highlight'))}),
    task_pad=(5, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 10, 8)),
        'focus': dict(borders=task_borders(side, 10, 8), r=8, fill=cls('Highlight', 0.22), line=INK(0.8), lw=2),
        'hover': dict(borders=task_borders(side, 10, 8), r=8, fill=INK(0.08)),
        'attention': dict(borders=task_borders(side, 10, 8), r=8, fill=cls('NeutralText', 0.35), line=INK(0.8), lw=2),
        'minimized': dict(borders=task_borders(side, 10, 8), extra=pill_extra(side, INK(0.3), 3, 2)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/WildEncounter'
STYLE_SVGS = style_pack(DT, 'WildEncounter', 'Wild Encounter', 'Battle text boxes with double borders. Follows your colour scheme.', stylemap(ROUTE), look)

# ------------------------------------------------------------------ aurorae: text box (route) / red handheld with lens (field guide)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    guide = P is GUIDE
    TT = 46 if guide else 36
    g = dict(PL=14, PR=14, PT=10, PB=20, TT=TT, BORD=4, TLW=14 + (96 if guide else 16), TRW=14 + 16, BH=20 + 4 + 6, rtop=10,
             shadow=(16, 0.40 if guide else 0.22, 0.2, 5, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, guide=guide, TT=TT):
        out = []
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.5
        top = nn in ('topleft', 'top', 'topright')
        if not n.startswith('max-'):   # 4px frame: dark outer 2 + coloured 2
            for k, col in ((0, P['frame']), (1, P['frame']), (2, P['trim']), (3, P['trim'])):
                if top: out.append(rect(bx0, by0 + k, bw, 1, hexp(col, a)))
                if nn in ('topleft', 'left', 'bottomleft'): out.append(rect(bx0 + k, by0, 1, bh, hexp(col, a)))
                if nn in ('topright', 'right', 'bottomright'): out.append(rect(bx0 + bw - 1 - k, by0, 1, bh, hexp(col, a)))
                if nn.startswith('bottom'): out.append(rect(bx0, by0 + bh - 1 - k, bw, 1, hexp(col, a)))
        if top: out.append(rect(bx0, by0 + TT - 2, bw, 2, hexp(P['frame'], 0.8 * a)))
        if guide and nn == 'topleft':   # the lens and three status lights
            cx, cy = bx0 + 30, by0 + TT / 2 + 1
            out.append(f'<circle cx="{cx}" cy="{cy}" r="15" style="fill:#f4f4f4;fill-opacity:{a}"/>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="12" style="fill:{hx(P["lens"])};fill-opacity:{a}"/>')
            out.append(f'<circle cx="{cx-4}" cy="{cy-4}" r="4" style="fill:#ffffff;fill-opacity:{0.75*a}"/>')
            for i, c in enumerate(((255, 60, 60), (255, 214, 40), (60, 210, 90))):
                out.append(f'<circle cx="{cx+26+i*13}" cy="{by0+13}" r="4.5" style="fill:{hx(c)};fill-opacity:{a};stroke:{hx(P["frame"])};stroke-width:1"/>')
        return out
    title_band = (lambda active, by0, TT, P=P: ([], hexp(P['red'] if active else mix(P['red'], P['win'], 0.5)))) if guide else None
    painter = std_body(P, g, fill=hexp(P['win']), line=None, title_fill=title_band, rtop=10, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def gb(kind, st, bw, bh, P=P, guide=guide):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.6 if dim else 1)
        body = (60, 62, 74) if guide else P['frame']
        if hov or prs: body = P['neg'] if kind == 'close' else (P['lens'] if guide else P['accent'])
        out = [f'<circle cx="{cx}" cy="{cy+1}" r="10" style="fill:#000000;fill-opacity:{0.3*op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:{hx(body)};fill-opacity:{op}"/>',
               f'<circle cx="{cx-3}" cy="{cy-3}" r="3.5" style="fill:#ffffff;fill-opacity:{0.25*op}"/>']
        G = {'close': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy+3.5} M{cx+3.5},{cy-3.5} L{cx-3.5},{cy+3.5}', 'minimize': f'M{cx-4},{cy} L{cx+4},{cy}',
             'maximize': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+3.5} L{cx-3.5},{cy+3.5} Z', 'restore': f'M{cx-3.5},{cy+2} L{cx},{cy-2} L{cx+3.5},{cy+2}'}.get(kind, f'M{cx-1},{cy} L{cx+1},{cy}')
        out.append(f'<path d="{G}" style="fill:none;stroke:#ffffff;stroke-width:2;stroke-linecap:square;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, gb, size=(24, 24))
    ted = ((TT - 24) // 2, TT - 24 - (TT - 24) // 2)
    aurorae_rc(AU, P['id'], rc_general(P['text'] if not guide else (255, 255, 255), P['muted'] if not guide else (255, 200, 200), 'Left'),
               rc_layout(g, ted, (14, 14), 24, 24, 24, 6, (110 if guide else 16, 14)))
    aurorae_meta(AU, P['id'], P['name'], 'A red handheld with a lens and status lights' if guide else 'A battle text box with a double border')

# ------------------------------------------------------------------ wallpaper: pixel tall grass (drawn at 1/8 size, scaled up crisp)
def wall(P):
    night = P is GUIDE
    def make(W, H):
        s = 8 if H >= 1080 else 4
        w, h = W // s + 1, H // s + 1
        rng = np.random.default_rng(5)
        base = np.array((96, 184, 88) if not night else (24, 54, 70), np.uint8)
        dark = np.array((56, 136, 64) if not night else (14, 34, 50), np.uint8)
        lite = np.array((152, 216, 120) if not night else (40, 84, 96), np.uint8)
        img = np.zeros((h, w, 3), np.uint8) + base
        # tall-grass tiles: 8x8 blocks with a blade pattern
        tile = np.array([[0, 0, 1, 0, 0, 0, 1, 0], [0, 1, 1, 0, 0, 1, 1, 0], [0, 1, 2, 1, 0, 1, 2, 1], [1, 1, 2, 1, 1, 1, 2, 1],
                         [1, 2, 2, 1, 1, 2, 2, 1], [1, 2, 2, 2, 1, 2, 2, 2], [1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0]])
        yy, xx = np.mgrid[0:h, 0:w]
        field = np.sin(xx / 23.0) + np.cos(yy / 17.0) + rng.normal(0, 0.15, (h, w)) > 0.1
        t = tile[yy % 8, xx % 8]
        img[field & (t == 1)] = dark
        img[field & (t == 2)] = lite
        # a winding sandy path
        px = (w * 0.30 + np.sin(yy / (h / 3.0)) * w * 0.08).astype(int)
        path = np.abs(xx - px) < 6
        img[path] = (216, 196, 136) if not night else (60, 66, 84)
        img[path & ((xx + yy) % 5 == 0)] = (196, 172, 112) if not night else (50, 54, 70)
        # flowers / fireflies
        for _ in range(140 if not night else 90):
            x, y = int(rng.integers(0, w)), int(rng.integers(0, h))
            if night:
                img[max(0, y - 1):y + 2, x] = (120, 110, 40); img[y, max(0, x - 1):x + 2] = (120, 110, 40); img[y, x] = (255, 240, 120)
            elif not field[y, x]:
                c = [(240, 96, 96), (255, 255, 255), (250, 216, 64)][int(rng.integers(3))]
                img[y, x] = c; img[max(0, y - 1), x] = c; img[min(h - 1, y + 1), x] = c; img[y, max(0, x - 1)] = c; img[y, min(w - 1, x + 1)] = c
        big = Image.fromarray(img).resize((w * s, h * s), Image.NEAREST).crop((0, 0, W, H))
        return big
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.wildencounter.{P['key']}.desktop", P['name'], 'Battle text boxes, HP plates and tall grass.', P['id'], 'WildEncounter', P['id'], P['icons'],
        splash_qml(hx(P['win'] if P is ROUTE else P['red']), hx(P['text'] if P is ROUTE else (255, 255, 255)), hx(P['pos']),
                   'A WILD DESKTOP APPEARED!', '', 'Press Start 2P', 'blocks', letter=1, weight='Font.Normal', size=26))

install_widget(HERE, PKG, 'org.kde.wildencounter.battle')
write_env(ROOT, 'Wild Encounter', 'wildencounter', VARIANTS, 'route', 'light=route dark=fieldguide day=route night=fieldguide guide=fieldguide', lambda P: 'WildEncounter',
          widgets='org.kde.wildencounter.battle@80,90,520,360',
          extra={'WM_FONT': 'Press Start 2P,8,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
