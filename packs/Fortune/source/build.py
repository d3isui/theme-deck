"""Fortune — a wisecracking treasure hunter chasing a lost city into the high mountains: sun-faded tan canvas and leather,
an old explorer's map, strings of five-colour prayer flags in the wind, snow peaks and a glint of relic gold.
Light 'Expedition' by default, dark 'Nightfall' (mountain night lit by a torch)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
CANVAS_, LEATHER, RELIC, TORCH = (222, 204, 166), (132, 86, 50), (214, 168, 60), (236, 130, 40)
FLAGS = [(40, 100, 200), (244, 244, 240), (200, 40, 40), (40, 150, 80), (240, 200, 40)]

EXP = variant('Fortune', 'expedition', 'Expedition (light)', False,
    win=(236, 226, 202), view=(246, 240, 224), surf=(224, 210, 180), text=(44, 32, 22), muted=(120, 100, 78),
    accent=(170, 90, 30), selbg=(120, 76, 40), link=(40, 90, 150), visited=(140, 60, 60), pos=(60, 120, 60), neu=(180, 130, 30), neg=(180, 50, 40),
    line=(190, 170, 136), solid='#c8b088', title_on=(44, 32, 22), title_off=(160, 144, 120), shadow=(70, 44, 20), band=(230, 216, 186), cord=LEATHER)
NIGHT = variant('Fortune', 'nightfall', 'Nightfall (dark)', True,
    win=(22, 26, 38), view=(14, 17, 26), surf=(32, 37, 52), text=(232, 226, 212), muted=(140, 140, 150),
    accent=TORCH, selbg=(110, 60, 30), link=(140, 180, 230), visited=(230, 150, 120), pos=(140, 200, 120), neu=RELIC, neg=(230, 80, 60),
    line=(0, 0, 0), solid='#1a2030', title_on=(240, 232, 214), title_off=(110, 112, 124), shadow=(0, 0, 8), band=(28, 33, 46), cord=(170, 150, 120))
V = (EXP, NIGHT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a string of prayer flags along the foot: a sagging cord with five coloured flags per 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 9
    out = [band_rect(n, bx0, by0, bw, y, 0.8, hexp(P['cord'], 0.9 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for i in range(5):
            l = base + i * 4.8 + 0.6
            if l < x0 or l + 3.6 > x1: continue
            out.append(pth(f'M{l:.2f},{y + 0.8:.2f} L{l + 3.6:.2f},{y + 0.8:.2f} L{l + 3.4:.2f},{y + 6.4:.2f} L{l + 0.2:.2f},{y + 6:.2f} Z',
                           fill=FLAGS[i], op=0.92 * a))
    return out

def btn(P, kind, st, bw, bh):
    """stitched leather tags; the close tag is stamped with a red relic seal"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = mix(LEATHER, WHITE, 0.2) if hov else LEATHER
    out = [rr(cx - 8.5, cy - 7.5, 17, 15, 4, col, op),
           f'<rect x="{cx - 6.6:.2f}" y="{cy - 5.6:.2f}" width="13.2" height="11.2" rx="2.6" style="fill:none;stroke:{hx(CANVAS_)};stroke-width:0.8;stroke-dasharray:1.6,1.2;stroke-opacity:{op * 0.8:.2f}"/>']
    if kind == 'close': out.append(circ(cx, cy, 4.2, (176, 40, 34), op))
    out.append(glyph(kind, cx, cy, 2.0, CANVAS_ if kind != 'close' else (255, 236, 220), op, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small compass rose in the top-right corner of popups"""
    if n != 'topright': return []
    cx, cy = x + w_ - 14, y + 14
    return [pth(f'M{cx:.2f},{cy - 7:.2f} L{cx + 2:.2f},{cy:.2f} L{cx:.2f},{cy + 7:.2f} L{cx - 2:.2f},{cy:.2f} Z', fill=P['cord'], op=0.75),
            pth(f'M{cx - 7:.2f},{cy:.2f} L{cx:.2f},{cy - 2:.2f} L{cx + 7:.2f},{cy:.2f} L{cx:.2f},{cy + 2:.2f} Z', fill=P['cord'], op=0.5)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['cord'], 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=4, fill=hexp(RELIC, 0.16), extra=pill_extra(side, hexp(TORCH if P['dark'] else (170, 90, 30)), 3, 2))
    return None

S = dict(name='Fortune', slug='fortune', default='expedition', aliases='light=expedition dark=nightfall', variants=V,
         widget=('org.kde.fortune.map', 'Map', '120,100,460,440'),
         font=('Alegreya SC', 700, 14, 'alegreyasc', 'AlegreyaSC-Bold.ttf'),
         wm_font='Alegreya SC,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Sun-faded canvas and leather, an explorer\'s map, five-colour prayer flags and relic gold.',
         deco_desc='A canvas title band with a string of prayer flags along its foot; stitched leather tag buttons',
         lnf_desc='A treasure hunter chasing a lost city into the high mountains: maps, leather and prayer flags.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=4, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=4, panel_r=4,
         splash=dict(title='fortune', sub='x marks the spot', style='dots', letter=6, weight='Font.Bold', size=68),
         icon_cols=[RELIC, LEATHER, FLAGS[0], FLAGS[2]])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
