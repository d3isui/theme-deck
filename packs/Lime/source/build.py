"""Lime — a 2012 tiling-desktop screenshot: charcoal, lime borders, small terminal type, curved hatching,
a big grey clock and a split status line. Dark 'Night', light 'Day'."""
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
NIGHT = dict(key='night', label='Night (dark)', id='LimeNight', name='Lime Night',
    win=(36, 36, 36), view=(26, 26, 26), surf=(48, 48, 48), header=(30, 30, 30), text=(206, 206, 194), muted=(122, 122, 114),
    accent=(166, 196, 28), selbg=(166, 196, 28), seltext=(24, 24, 18), link=(222, 208, 92), visited=(202, 152, 82), pos=(166, 196, 28),
    neu=(232, 192, 62), neg=(232, 72, 62), hover=(166, 196, 28), comp_bg=(226, 228, 220), comp_text=(40, 42, 34), icons='breeze-dark',
    lime=(166, 196, 28), hatch=(52, 52, 52), disc=(206, 206, 206))
DAY = dict(key='day', label='Day (light)', id='LimeDay', name='Lime Day',
    win=(226, 228, 220), view=(238, 240, 232), surf=(212, 216, 204), header=(216, 219, 208), text=(40, 42, 34), muted=(112, 116, 104),
    accent=(104, 132, 8), selbg=(104, 132, 8), seltext=(250, 252, 240), link=(116, 92, 18), visited=(140, 80, 40), pos=(90, 120, 10),
    neu=(170, 120, 10), neg=(180, 50, 40), hover=(104, 132, 8), comp_bg=(36, 36, 36), comp_text=(206, 206, 194), icons='breeze',
    lime=(104, 132, 8), hatch=(204, 207, 196), disc=(60, 62, 56))
VARIANTS = (DAY, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((30, 30, 30), (110, 110, 104)), ((232, 72, 62), (246, 112, 100)), ((166, 196, 28), (196, 222, 70)), ((232, 192, 62), (246, 214, 110)),
                ((110, 150, 190), (150, 184, 216)), ((190, 120, 170), (216, 160, 200)), ((90, 180, 170), (130, 210, 200)), ((206, 206, 194), (246, 246, 236))]
    else:
        ansi = [((40, 42, 34), (112, 116, 104)), ((180, 50, 40), (210, 84, 70)), ((90, 120, 10), (120, 150, 30)), ((160, 112, 10), (196, 146, 40)),
                ((50, 90, 140), (84, 124, 176)), ((130, 66, 116), (164, 100, 150)), ((40, 120, 110), (70, 156, 146)), ((196, 198, 188), (250, 252, 244))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: square boxes, lime rules
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
LIME = cls('Highlight')
look = dict(
    dialog=dict(borders=(6, 6, 6, 6), r=0, fill=cls('Background', 0.99), line=LIME, margins=(12, 10, 12, 10)),
    header=dict(header=dict(borders=(6, 6, 6, 2), r=0, fill=cls('Background', 0.99), line=LIME, line_sides='ltr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, INK(0.25))] if n.startswith('bottom') else [],
                            margins=(12, 10, 12, 10)),
                footer=dict(borders=(6, 2, 6, 6), r=0, fill=cls('Background', 0.99), line=LIME, line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, INK(0.25))] if n.startswith('top') else [], margins=(12, 10, 12, 10))),
    panel=dict(borders=(4, 4, 4, 4), r=0, fill=cls('Background', 0.97), line=INK(0.30), margins=(4, 2, 4, 2)),
    tooltip=dict(borders=(5, 5, 5, 5), r=0, fill=cls('Background'), line=LIME, margins=(9, 6, 9, 6)),
    widget=dict(borders=(6, 6, 6, 6), r=0, fill=cls('Background', 0.94), line=INK(0.35), margins=(16, 14, 16, 14)),
    viewitem=dict(borders=(4, 4, 4, 4), margins=(8, 4, 8, 4),
                  hover=dict(r=0, fill=INK(0.07)), focus=dict(r=0, line=LIME),
                  selected=dict(r=0, fill=cls('Highlight', 0.28), line=LIME), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.36), line=LIME)}),
    task_pad=(4, 2),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 8, 6)),
        'focus': dict(borders=task_borders(side, 8, 6), r=0, fill=cls('Highlight', 0.22), line=LIME),
        'hover': dict(borders=task_borders(side, 8, 6), r=0, fill=INK(0.07)),
        'attention': dict(borders=task_borders(side, 8, 6), r=0, fill=cls('NegativeText', 0.3), line=cls('NegativeText')),
        'minimized': dict(borders=task_borders(side, 8, 6), extra=pill_extra(side, INK(0.3), 1, 0)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Lime'
STYLE_SVGS = style_pack(DT, 'Lime', 'Lime', 'Square boxes with lime rules. Follows your colour scheme.', stylemap(NIGHT), look)

# ------------------------------------------------------------------ aurorae: a 2px lime frame, slim title, tiny square buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=8, PR=8, PT=6, PB=10, TT=24, BORD=2, TLW=8 + 10, TRW=8 + 10, BH=10 + 2 + 6, rtop=0,
             shadow=(10, 0.35, 0.18, 3, (0, 0, 0)))
    def tfill(active, by0, TT, P=P): return ([], hexp(P['header']))
    painter = std_body(P, g, fill=hexp(P['view']), line=lambda a, P=P: hexp(P['lime'] if a else P['muted'], 1 if a else 0.5),
                       title_fill=tfill, rtop=0, title_rule=lambda a, P=P: hexp(P['lime'] if a else P['muted'], 0.6 if a else 0.25))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def tiny(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        col = P['muted'] if dim else P['text']
        op = 0.35 if st.startswith('deactivated') else 1
        fill = (P['neg'] if kind == 'close' else P['lime']) if (hov or prs) else None
        out = [f'<rect x="{cx-5.5}" y="{cy-5.5}" width="11" height="11" style="fill:{hx(fill) if fill else "none"};stroke:{hx(fill or col)};stroke-width:1;stroke-opacity:{op}"/>']
        G = {'close': f'M{cx-2.5},{cy-2.5} L{cx+2.5},{cy+2.5} M{cx+2.5},{cy-2.5} L{cx-2.5},{cy+2.5}', 'minimize': f'M{cx-2.5},{cy+2.5} L{cx+2.5},{cy+2.5}',
             'maximize': f'M{cx-2.5},{cy-2.5} L{cx+2.5},{cy-2.5}', 'restore': f'M{cx-2.5},{cy} L{cx+2.5},{cy}'}.get(kind, '')
        if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["view"]) if fill else hx(col)};stroke-width:1.2;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, tiny, size=(16, 16))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (4, 4), (8, 8), 16, 16, 16, 3, (8, 8)))
    aurorae_meta(AU, P['id'], P['name'], 'A 2px lime frame, slim title and tiny square buttons')

# ------------------------------------------------------------------ wallpaper: curved hatching and a disc
import cv2
def wall(P):
    def make(W, H):
        s_ = H / 1440
        img = np.zeros((H, W, 3), np.uint8) + np.array(P['win'], np.uint8)
        col = [int(v) for v in P['hatch']]
        cx, cy = int(-0.35 * W), int(-0.9 * H)
        for k in range(0, 160):
            r = int((0.95 + k * 0.012) * H + 9 * math.sin(k * 0.7) * s_)
            cv2.circle(img, (cx, cy), r, col, max(1, int(1.6 * s_)), cv2.LINE_AA)
        cv2.circle(img, (int(1.02 * W), int(1.30 * H)), int(0.78 * H), [int(v) for v in P['disc']], -1, cv2.LINE_AA)
        cv2.circle(img, (int(1.02 * W), int(1.30 * H)), int(0.78 * H), [int(v) for v in P['win']], max(2, int(3 * s_)), cv2.LINE_AA)
        return Image.fromarray(img)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.lime.{P['key']}.desktop", P['name'], 'Charcoal, lime borders and curved hatching.', P['id'], 'Lime', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(P['lime']), 'startx', 'loading modules', 'VT323', 'blocks', letter=2, weight='Font.Normal', size=56))

install_widget(HERE, PKG, 'org.kde.lime.conky')
write_env(ROOT, 'Lime', 'lime', VARIANTS, 'night', 'light=day dark=night', lambda P: 'Lime',
          widgets='org.kde.lime.conky@560,300,440,250',
          extra={'WM_FONT': 'VT323,14,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
