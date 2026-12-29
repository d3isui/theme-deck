"""Timeline — a social feed's design language: pure black or bright white, hairline separators, pill shapes,
round icon-button hovers, one bright blue. Dark 'Lights Out', light 'Paper'."""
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
BLUE = (29, 155, 240)
LIGHTSOUT = dict(key='lightsout', label='Lights Out (dark)', id='TimelineLightsOut', name='Timeline Lights Out',
    win=(0, 0, 0), view=(0, 0, 0), surf=(22, 24, 28), header=(0, 0, 0), text=(231, 233, 234), muted=(113, 118, 123),
    accent=BLUE, selbg=BLUE, seltext=(255, 255, 255), link=BLUE, visited=(120, 86, 255), pos=(0, 186, 124),
    neu=(255, 212, 0), neg=(249, 24, 128), hover=BLUE, comp_bg=(255, 255, 255), comp_text=(15, 20, 25), icons='breeze-dark',
    line=(47, 51, 54), sha=0.0)
PAPER = dict(key='paper', label='Paper (light)', id='TimelinePaper', name='Timeline Paper',
    win=(255, 255, 255), view=(255, 255, 255), surf=(247, 249, 249), header=(255, 255, 255), text=(15, 20, 25), muted=(83, 100, 113),
    accent=BLUE, selbg=BLUE, seltext=(255, 255, 255), link=(26, 140, 216), visited=(100, 70, 220), pos=(0, 160, 106),
    neu=(214, 160, 0), neg=(244, 33, 46), hover=BLUE, comp_bg=(0, 0, 0), comp_text=(231, 233, 234), icons='breeze',
    line=(239, 243, 244), sha=0.10)
VARIANTS = (PAPER, LIGHTSOUT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is LIGHTSOUT:
        ansi = [((22, 24, 28), (113, 118, 123)), ((249, 24, 128), (255, 100, 170)), ((0, 186, 124), (80, 220, 170)), ((255, 212, 0), (255, 230, 100)),
                (BLUE, (110, 190, 250)), ((120, 86, 255), (170, 150, 255)), ((0, 200, 220), (110, 225, 240)), ((200, 204, 206), (255, 255, 255))]
    else:
        ansi = [((15, 20, 25), (83, 100, 113)), ((244, 33, 46), (249, 24, 128)), ((0, 150, 100), (0, 186, 124)), ((190, 140, 0), (226, 176, 20)),
                ((26, 120, 200), BLUE), ((100, 70, 220), (130, 100, 240)), ((0, 150, 170), (0, 186, 206)), ((207, 217, 222), (247, 249, 249))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: hairline cards, pills, a nav column
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
HAIR = INK(0.17)
nav = dict(borders=(2, 2, 2, 2), r=0, fill=cls('Background'), line=HAIR, line_sides='r', margins=(8, 6, 8, 6))
look = dict(
    dialog=dict(borders=(16, 16, 16, 16), r=16, fill=cls('Background'), line=HAIR, margins=(16, 16, 16, 16), shadow=(20, 16, 0.22, 4, (100, 110, 120))),
    header=dict(header=dict(borders=(16, 16, 16, 2), r=(16, 16, 0, 0), fill=cls('Background'), line=HAIR, line_sides='ltr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, HAIR)] if n.startswith('bottom') else [], margins=(16, 16, 16, 16)),
                footer=dict(borders=(16, 2, 16, 16), r=(0, 0, 16, 16), fill=cls('Background'), line=HAIR, line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, HAIR)] if n.startswith('top') else [], margins=(16, 16, 16, 16))),
    panel=nav, panel_by_loc={'west': nav, 'east': dict(nav, line_sides='l'), 'north': dict(nav, line_sides='b'), 'south': dict(nav, line_sides='t'),
                             '': dict(borders=(18, 18, 18, 18), r=18, fill=cls('Background'), line=HAIR, margins=(10, 4, 10, 4))},
    tooltip=dict(borders=(6, 6, 6, 6), r=4, fill=cls('Background'), line=HAIR, margins=(10, 6, 10, 6)),
    widget=dict(borders=(16, 16, 16, 16), r=16, fill=cls('Background', 0.97), line=HAIR, margins=(18, 16, 18, 16)),
    viewitem=dict(borders=(10, 10, 10, 10), margins=(12, 6, 12, 6),
                  hover=dict(r=10, fill=INK(0.08)), focus=dict(r=10, line=cls('Highlight', 0.7)),
                  selected=dict(r=10, fill=cls('Highlight', 0.18)), **{'selected+hover': dict(r=10, fill=cls('Highlight', 0.26))}),
    task_pad=(6, 6),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 14, 14)),
        'focus': dict(borders=task_borders(side, 14, 14), r=14, fill=INK(0.12)),
        'hover': dict(borders=task_borders(side, 14, 14), r=14, fill=INK(0.08)),
        'attention': dict(borders=task_borders(side, 14, 14), r=14, fill=cls('Highlight', 0.22)),
        'minimized': dict(borders=task_borders(side, 14, 14), r=14, line=INK(0.20)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Timeline'
STYLE_SVGS = style_pack(DT, 'Timeline', 'Timeline', 'Hairline cards, pills and a navigation column. Follows your colour scheme.', stylemap(LIGHTSOUT), look)

# ------------------------------------------------------------------ aurorae: a hairline card; round icon-button hovers
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=20, PR=20, PT=12, PB=26, TT=44, BORD=1, TLW=20 + 16, TRW=20 + 16, BH=26 + 1 + 6, rtop=16,
             shadow=(24, 0.28 if P is LIGHTSOUT else 0.12, 0.10, 6, (90, 100, 110) if P is LIGHTSOUT else (0, 0, 0)))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['line'] if P is LIGHTSOUT else (207, 217, 222), 1 if a else 0.7),
                       rtop=16, title_rule=lambda a, P=P: hexp(P['line'] if P is LIGHTSOUT else (239, 243, 244)))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def ib(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        tint = P['neg'] if kind == 'close' else BLUE
        out = []
        if hov or prs: out.append(f'<circle cx="{cx}" cy="{cy}" r="15" style="fill:{hx(tint)};fill-opacity:{0.22 if prs else 0.12}"/>')
        ink = tint if (hov or prs) else (P['muted'] if dim else P['text'])
        op = 0.35 if st.startswith('deactivated') else (0.7 if dim else 1)
        G = {'close': f'M{cx-5},{cy-5} L{cx+5},{cy+5} M{cx+5},{cy-5} L{cx-5},{cy+5}', 'minimize': f'M{cx-6},{cy} L{cx+6},{cy}',
             'maximize': f'M{cx-5.5},{cy-5.5} L{cx+5.5},{cy-5.5} L{cx+5.5},{cy+5.5} L{cx-5.5},{cy+5.5} Z',
             'restore': f'M{cx-5.5},{cy-2} L{cx+2},{cy-2} L{cx+2},{cy+5.5} L{cx-5.5},{cy+5.5} Z M{cx-2},{cy-5.5} L{cx+5.5},{cy-5.5} L{cx+5.5},{cy+2}',
             'keepabove': f'M{cx-5},{cy+3} L{cx},{cy-3} L{cx+5},{cy+3}', 'keepbelow': f'M{cx-5},{cy-3} L{cx},{cy+3} L{cx+5},{cy-3}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-5},{cy-3} L{cx+5},{cy-3}', 'help': f'M{cx},{cy+4} L{cx},{cy+4.5} M{cx},{cy+1.5} L{cx},{cy} L{cx+3},{cy-3} L{cx-2},{cy-5}'}[kind]
        out.append(f'<path d="{G}" style="fill:none;stroke:{hx(ink)};stroke-width:2;stroke-linecap:round;stroke-linejoin:round;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, ib, size=(32, 32))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (6, 6), (14, 12), 32, 32, 32, 2, (16, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'A hairline card with round icon-button hovers')

# ------------------------------------------------------------------ wallpaper: a faint social graph
import cv2
def wall(P):
    dark = P is LIGHTSOUT
    def make(W, H):
        s_ = H / 1440
        img = np.zeros((H, W, 3), np.uint8) + np.array(P['win'], np.uint8)
        rng = np.random.default_rng(17)
        hubs = rng.uniform((0.1 * W, 0.1 * H), (0.95 * W, 0.92 * H), (9, 2))
        pts = []
        for hx_, hy in hubs:
            for _ in range(int(rng.integers(14, 34))):
                a = rng.uniform(0, 2 * math.pi); d = abs(rng.normal(0, 150 * s_))
                pts.append((hx_ + math.cos(a) * d, hy + math.sin(a) * d))
        pts = np.array(pts)
        line = tuple(int(v) for v in ((40, 44, 48) if dark else (226, 232, 236)))
        for i, p in enumerate(pts):
            dd = np.hypot(*(pts - p).T)
            for j in np.argsort(dd)[1:3]:
                cv2.line(img, tuple(int(v) for v in p), tuple(int(v) for v in pts[j]), line, 1, cv2.LINE_AA)
        for i, p in enumerate(pts):
            c = BLUE if rng.random() < 0.08 else ((90, 96, 102) if dark else (190, 200, 208))
            cv2.circle(img, tuple(int(v) for v in p), int(rng.uniform(2, 5) * s_ + (6 * s_ if c == BLUE else 0)), tuple(int(v) for v in c), -1, cv2.LINE_AA)
        return Image.fromarray(img)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.timeline.{P['key']}.desktop", P['name'], 'Black or white, hairlines, pills and one blue.', P['id'], 'Timeline', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(BLUE), 'timeline', '', 'Figtree', 'bar', letter=0, weight='Font.ExtraBold', size=52))

install_widget(HERE, PKG, 'org.kde.timeline.trends')
write_env(ROOT, 'Timeline', 'timeline', VARIANTS, 'lightsout', 'light=paper dark=lightsout day=paper night=lightsout', lambda P: 'Timeline',
          widgets='org.kde.timeline.trends@110,60,420,520',
          extra={'WM_FONT': 'Figtree,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
