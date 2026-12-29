"""Candyroll — chalky pastel candy tablets in crimped cellophane rolls: a vertical candy-roll bar with zig-zag
wrapper ends, embossed tablet buttons, a scatter of tablets for a wallpaper. Light 'Cellophane', dark 'Grape'."""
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
TABS = [(250, 176, 200), (250, 248, 238), (250, 226, 140), (250, 192, 136), (204, 176, 232), (172, 222, 176)]
CELLO = dict(key='cellophane', label='Cellophane (light)', id='CandyrollCellophane', name='Candyroll Cellophane',
    win=(252, 249, 252), view=(255, 255, 255), surf=(244, 237, 246), header=(250, 244, 250), text=(78, 60, 92), muted=(152, 140, 162),
    accent=(240, 140, 180), selbg=(196, 150, 226), seltext=(255, 255, 255), link=(112, 92, 204), visited=(190, 90, 150), pos=(96, 176, 124),
    neu=(232, 160, 70), neg=(226, 86, 118), hover=(240, 140, 180), comp_bg=(54, 34, 72), comp_text=(248, 236, 250), icons='breeze',
    bg=(250, 246, 250))
GRAPE = dict(key='grape', label='Grape (dark)', id='CandyrollGrape', name='Candyroll Grape',
    win=(56, 36, 74), view=(44, 27, 60), surf=(72, 50, 94), header=(64, 42, 84), text=(250, 238, 252), muted=(192, 172, 208),
    accent=(250, 176, 200), selbg=(250, 176, 200), seltext=(56, 36, 74), link=(196, 176, 255), visited=(255, 170, 210), pos=(172, 222, 176),
    neu=(250, 226, 140), neg=(255, 132, 152), hover=(250, 176, 200), comp_bg=(252, 249, 252), comp_text=(78, 60, 92), icons='breeze-dark',
    bg=(52, 32, 70))
VARIANTS = (CELLO, GRAPE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is GRAPE:
        ansi = [((72, 50, 94), (140, 118, 160)), ((255, 132, 152), (255, 176, 190)), ((172, 222, 176), (206, 238, 208)), ((250, 226, 140), (255, 240, 190)),
                ((170, 170, 255), (204, 204, 255)), ((230, 170, 236), (244, 206, 246)), ((150, 220, 226), (196, 238, 240)), ((230, 220, 236), (255, 252, 255))]
    else:
        ansi = [((78, 60, 92), (152, 140, 162)), ((214, 70, 106), (236, 110, 140)), ((80, 156, 106), (106, 186, 132)), ((206, 140, 40), (232, 170, 80)),
                ((96, 96, 200), (130, 130, 226)), ((166, 90, 190), (196, 130, 214)), ((60, 150, 160), (96, 182, 190)), ((212, 204, 216), (255, 252, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: soft candy cards; the bar is a roll with crimped ends
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
WRAP = cls('Highlight', 0.45)
def crimp(ends):
    """zig-zag cellophane at the roll's two ends ('tb' for a vertical roll, 'lr' for a horizontal one)"""
    def ex(n, x, y, w_, h_):
        out = []
        if 't' in ends and n.startswith('top'):
            d = f'M{x},{y + 18} ' + ' '.join(f'L{x + k + 3},{y} L{x + k + 6},{y + 10}' for k in range(0, int(w_), 6)) + f' L{x + w_},{y + 18} Z'
            out.append(path(d, WRAP)); out.append(rect(x, y + 17, w_, 1, INK(0.30)))
        if 'b' in ends and n.startswith('bottom'):
            d = f'M{x},{y + h_ - 18} ' + ' '.join(f'L{x + k + 3},{y + h_} L{x + k + 6},{y + h_ - 10}' for k in range(0, int(w_), 6)) + f' L{x + w_},{y + h_ - 18} Z'
            out.append(path(d, WRAP)); out.append(rect(x, y + h_ - 18, w_, 1, INK(0.30)))
        if 'l' in ends and n.endswith('left'):
            d = f'M{x + 18},{y} ' + ' '.join(f'L{x},{y + k + 3} L{x + 10},{y + k + 6}' for k in range(0, int(h_), 6)) + f' L{x + 18},{y + h_} Z'
            out.append(path(d, WRAP)); out.append(rect(x + 17, y, 1, h_, INK(0.30)))
        if 'r' in ends and n.endswith('right'):
            d = f'M{x + w_ - 18},{y} ' + ' '.join(f'L{x + w_},{y + k + 3} L{x + w_ - 10},{y + k + 6}' for k in range(0, int(h_), 6)) + f' L{x + w_ - 18},{y + h_} Z'
            out.append(path(d, WRAP)); out.append(rect(x + w_ - 18, y, 1, h_, INK(0.30)))
        return out
    return ex
def roll(ends):
    vert = ends == 'tb'
    B = (6, 30, 6, 30) if vert else (30, 6, 30, 6)
    return dict(borders=B, r=0, fill=None, extra=chain(lambda n, x, y, w_, h_: _roll_body(n, x, y, w_, h_, vert), crimp(ends)),
                margins=(6, 26, 6, 26) if vert else (26, 6, 26, 6))
def _roll_body(n, x, y, w_, h_, vert):
    # body area excludes the 14px crimp ends
    out = []
    if vert:
        y0 = y + (18 if n.startswith('top') else 0); y1 = y + h_ - (18 if n.startswith('bottom') else 0)
        if y1 > y0: out.append(rect(x, y0, w_, y1 - y0, cls('Background', 0.94)))
        if n.endswith('left') and y1 > y0: out.append(rect(x, y0, 2, y1 - y0, INK(0.20)))
        if n.endswith('right') and y1 > y0: out.append(rect(x + w_ - 2, y0, 2, y1 - y0, INK(0.20)))
        if n.endswith('left') and y1 > y0: out.append(rect(x + 3, y0, 2, y1 - y0, cls('ViewBackground', 0.9)))   # sheen
    else:
        x0 = x + (18 if n.endswith('left') else 0); x1 = x + w_ - (18 if n.endswith('right') else 0)
        if x1 > x0: out.append(rect(x0, y, x1 - x0, h_, cls('Background', 0.94)))
        if n.startswith('top') and x1 > x0: out += [rect(x0, y, x1 - x0, 2, INK(0.20)), rect(x0, y + 3, x1 - x0, 2, cls('ViewBackground', 0.9))]
        if n.startswith('bottom') and x1 > x0: out.append(rect(x0, y + h_ - 2, x1 - x0, 2, INK(0.20)))
    return out
card = lambda r, m, fill=0.98: dict(borders=(r + 2, r + 2, r + 2, r + 2), r=r, fill=cls('Background', fill), line=cls('Highlight', 0.55), lw=2, margins=m,
                                    shadow=(16, r, 0.14, 4, (120, 60, 120)))
look = dict(
    dialog=card(18, (18, 18, 18, 18)),
    header=dict(header=dict(borders=(20, 20, 20, 3), r=(18, 18, 0, 0), fill=cls('Background', 0.98), line=cls('Highlight', 0.55), lw=2, line_sides='ltr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, cls('Highlight', 0.25))] if n.startswith('bottom') else [],
                            margins=(18, 18, 18, 18)),
                footer=dict(borders=(20, 3, 20, 20), r=(0, 0, 18, 18), fill=cls('Background', 0.98), line=cls('Highlight', 0.55), lw=2, line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, cls('Highlight', 0.25))] if n.startswith('top') else [], margins=(18, 18, 18, 18))),
    panel=roll('tb'), panel_by_loc={'west': roll('tb'), 'east': roll('tb'), 'north': roll('lr'), 'south': roll('lr'), '': roll('tb')},
    tooltip=card(12, (12, 8, 12, 8), 0.99),
    widget=card(20, (22, 20, 22, 20), 0.95),
    viewitem=dict(borders=(12, 12, 12, 12), margins=(12, 6, 12, 6),
                  hover=dict(r=12, fill=cls('Highlight', 0.12)), focus=dict(r=12, line=cls('Highlight')),
                  selected=dict(r=12, fill=cls('Highlight', 0.35)), **{'selected+hover': dict(r=12, fill=cls('Highlight', 0.45))}),
    task_pad=(5, 5),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 12, 10)),
        'focus': dict(borders=task_borders(side, 12, 10), r=14, fill=cls('Highlight', 0.40), line=cls('Highlight'), lw=2),
        'hover': dict(borders=task_borders(side, 12, 10), r=14, fill=cls('Highlight', 0.18)),
        'attention': dict(borders=task_borders(side, 12, 10), r=14, fill=cls('NeutralText', 0.45)),
        'minimized': dict(borders=task_borders(side, 12, 10), r=14, line=cls('Highlight', 0.5), lw=2),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Candyroll'
STYLE_SVGS = style_pack(DT, 'Candyroll', 'Candyroll', 'Soft candy cards and a crimped candy-roll bar. Follows your colour scheme.', stylemap(CELLO), look)

# ------------------------------------------------------------------ aurorae: a candy card with a little tablet stack and tablet buttons
def tablet(cx, cy, r, col, a=1.0, ring=True):
    hi = mix(col, (255, 255, 255), 0.45); lo = mix(col, (0, 0, 0), 0.16)
    out = [f'<circle cx="{cx}" cy="{cy+1}" r="{r}" style="fill:{hx(lo)};fill-opacity:{a}"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{a}"/>']
    if ring:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.68}" style="fill:none;stroke:{hx(lo)};stroke-width:1;stroke-opacity:{0.7*a}"/>')
        out.append(f'<circle cx="{cx-r*0.3}" cy="{cy-r*0.35}" r="{r*0.28}" style="fill:{hx(hi)};fill-opacity:{0.7*a}"/>')
    return out
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=22, PR=22, PT=14, PB=30, TT=40, BORD=2, TLW=22 + 92, TRW=22 + 18, BH=30 + 2 + 6, rtop=18,
             shadow=(24, 0.22 if P is CELLO else 0.45, 0.12, 7, (120, 60, 120) if P is CELLO else (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        if n.replace('max-', '') != 'topleft': return []
        a = 1 if active else 0.45
        out = []
        for i, col in enumerate(TABS[:5]):
            out += tablet(bx0 + 22 + i * 15, by0 + 20, 8.5, col, a, ring=False)
        out.append(f'<rect x="{bx0+12}" y="{by0+12}" width="84" height="17" rx="8.5" style="fill:#ffffff;fill-opacity:{0.28*a}"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['selbg'], 0.65 if a else 0.3), rtop=18,
                       title_rule=lambda a, P=P: hexp(P['selbg'], 0.18), extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        col = {'close': TABS[0], 'minimize': TABS[2], 'maximize': TABS[5], 'restore': TABS[5]}.get(kind, TABS[4])
        if dim: col = mix(col, P['win'], 0.55)
        a = 0.4 if st.startswith('deactivated') else 1
        out = tablet(cx, cy, 10.5 if (hov or prs) else 9.5, mix(col, (0, 0, 0), 0.1) if prs else col, a)
        if hov or prs:
            G = {'close': f'M{cx-3.3},{cy-3.3} L{cx+3.3},{cy+3.3} M{cx+3.3},{cy-3.3} L{cx-3.3},{cy+3.3}', 'minimize': f'M{cx-3.5},{cy} L{cx+3.5},{cy}',
                 'maximize': f'M{cx-3.3},{cy-3.3} L{cx+3.3},{cy-3.3} L{cx+3.3},{cy+3.3} L{cx-3.3},{cy+3.3} Z', 'restore': f'M{cx-3.5},{cy+2} L{cx},{cy-2} L{cx+3.5},{cy+2}'}.get(kind, '')
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:#6a4a7c;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 26))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (7, 7), (16, 16), 26, 26, 26, 6, (16, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A candy card with a tablet stack and embossed tablet buttons')

# ------------------------------------------------------------------ wallpaper: scattered tablets and a couple of rolls
import cv2
def wall(P):
    def make(W, H):
        s_ = H / 1440
        rng = np.random.default_rng(14)
        img = np.zeros((H, W, 3), np.float32) + np.array(P['bg'], np.float32)
        sh = np.zeros((H // 2, W // 2), np.float32)
        tabs = []
        for _ in range(110):
            x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(26, 44) * s_
            tabs.append((x, y, r, TABS[int(rng.integers(len(TABS)))]))
        for x, y, r, _ in tabs: cv2.circle(sh, (int(x / 2 + 3 * s_), int(y / 2 + 5 * s_)), int(r / 2), 1.0, -1, cv2.LINE_AA)
        sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 4 * s_), (W, H))
        img *= (1 - sh[..., None] * (0.12 if P is CELLO else 0.35))
        img = np.clip(img, 0, 255).astype(np.uint8)
        for x, y, r, col in tabs:
            lo = [int(v) for v in mix(col, (0, 0, 0), 0.10)]; hi = [int(v) for v in mix(col, (255, 255, 255), 0.4)]
            cv2.circle(img, (int(x), int(y)), int(r), [int(v) for v in col], -1, cv2.LINE_AA)
            cv2.circle(img, (int(x), int(y)), int(r * 0.70), lo, max(1, int(2 * s_)), cv2.LINE_AA)
            cv2.circle(img, (int(x), int(y)), int(r), lo, max(1, int(1.5 * s_)), cv2.LINE_AA)   # matte rim, no gloss
        a = img.astype(np.int16) + np.random.default_rng(9).integers(-6, 7, (H, W, 1)).astype(np.int16)   # chalky speckle
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.candyroll.{P['key']}.desktop", P['name'], 'Chalky pastel tablets and crimped cellophane.', P['id'], 'Candyroll', P['id'], P['icons'],
        splash_qml(hx(P['bg']), hx(P['text']), hx(P['accent']), 'candyroll', 'unwrapping', 'Fredoka', 'dots', letter=1, weight='Font.DemiBold', size=56))

install_widget(HERE, PKG, 'org.kde.candyroll.count')
write_env(ROOT, 'Candyroll', 'candyroll', VARIANTS, 'cellophane', 'light=cellophane dark=grape day=cellophane night=grape', lambda P: 'Candyroll',
          widgets='org.kde.candyroll.count@120,80,420,360',
          extra={'WM_FONT': 'Fredoka,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
