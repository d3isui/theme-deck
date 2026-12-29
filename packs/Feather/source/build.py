"""Feather — a kind, simple man telling his whole life story to strangers on a bus-stop bench, from leg braces to running
across the country: a white feather drifting on a blue sky, a park bench, a box of chocolates, a ping-pong paddle, a shrimp
boat and a long straight road. Light 'Bench' by default (soft sky and park green), dark 'Bayou' (warm southern night)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SKYF, PARKG, CHOC, CHOC_L, FOILR, WHITEF = (150, 200, 236), (70, 120, 70), (84, 50, 30), (140, 96, 60), (200, 50, 50), (250, 250, 248)

BENCH = variant('Feather', 'bench', 'Bench (light)', False,
    win=(240, 244, 242), view=(250, 252, 251), surf=(224, 232, 230), text=(28, 36, 40), muted=(100, 112, 116),
    accent=(50, 110, 170), selbg=(60, 110, 70), link=(40, 100, 170), visited=(130, 70, 50), pos=(50, 120, 60), neu=(180, 130, 30), neg=FOILR,
    line=(190, 200, 198), solid='#96c8ec', title_on=(28, 36, 40), title_off=(150, 160, 162), shadow=(20, 40, 50), band=(230, 238, 236))
BAYOU = variant('Feather', 'bayou', 'Bayou (dark)', True,
    win=(22, 28, 26), view=(13, 17, 16), surf=(34, 42, 40), text=(226, 232, 226), muted=(136, 148, 140),
    accent=(230, 190, 110), selbg=(60, 70, 50), link=(160, 200, 220), visited=(220, 160, 130), pos=(150, 190, 130), neu=(230, 190, 110), neg=(220, 90, 80),
    line=(0, 0, 0), solid='#1a2220', title_on=(234, 240, 234), title_off=(104, 114, 108), shadow=(0, 0, 0), band=(30, 37, 35))
V = (BENCH, BAYOU)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a row of chocolates in pleated paper cups along the foot, one every 12 px, with a red-foiled one every 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 6
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    out = []
    for base in range(int(k0), int(x1) + 12, 12):
        cx = base + 6
        if cx - 4.4 < x0 or cx + 4.4 > x1: continue
        i = int(round((base - origin) / 12))
        out.append(pth(f'M{cx - 4.4:.2f},{y + 1:.2f} L{cx + 4.4:.2f},{y + 1:.2f} L{cx + 3.4:.2f},{y + 5.4:.2f} L{cx - 3.4:.2f},{y + 5.4:.2f} Z', fill=(236, 226, 206) if not P['dark'] else (120, 110, 96), op=a))
        out.append(circ(cx, y + 0.6, 3.2, FOILR if i % 2 else CHOC, a))
        if i % 2 == 0: out.append(pth(f'M{cx - 1.6:.2f},{y - 0.4:.2f} Q{cx:.2f},{y - 1.8:.2f} {cx + 1.6:.2f},{y - 0.4:.2f}', stroke=CHOC_L, sw=0.6, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """chocolates seen from above with a piped swirl; the close one is wrapped in red foil"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = FOILR if kind == 'close' else CHOC
    if hov: col = mix(col, (255, 230, 200), 0.25)
    out = [circ(cx, cy, 8.4, (236, 226, 206) if not P['dark'] else (110, 100, 86), op), circ(cx, cy, 6.6, col, op)]
    if kind == 'close':
        for k in range(8):
            a_ = math.radians(45 * k)
            out.append(pth(f'M{cx + 5 * math.cos(a_):.2f},{cy + 5 * math.sin(a_):.2f} L{cx + 6.6 * math.cos(a_ + 0.2):.2f},{cy + 6.6 * math.sin(a_ + 0.2):.2f}', stroke=(255, 160, 160), sw=0.6, sop=op))
    out.append(glyph(kind, cx, cy, 1.8, (250, 236, 214), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small white feather drifting at the top-right of popups"""
    if n != 'topright': return []
    cx, cy = x + w_ - 18, y + 12
    return [pth(f'M{cx - 8:.2f},{cy + 4:.2f} Q{cx:.2f},{cy - 8:.2f} {cx + 9:.2f},{cy - 4:.2f} Q{cx + 2:.2f},{cy + 6:.2f} {cx - 8:.2f},{cy + 4:.2f} Z', fill=WHITEF if P['dark'] else (210, 216, 220), op=0.8),
            pth(f'M{cx - 9:.2f},{cy + 5:.2f} L{cx + 8:.2f},{cy - 3:.2f}', stroke=P['muted'], sw=0.6, sop=0.6)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(PARKG, 0.9)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(SKYF, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=10, fill=hexp(SKYF, 0.24), extra=pill_extra(side, hexp(FOILR), 3, 3))
    return None

S = dict(name='Feather', slug='feather', default='bench', aliases='light=bench dark=bayou', variants=V,
         widget=('org.kde.feather.bench', 'Bench', '120,100,460,420'),
         font=('Domine', 500, 14, 'domine', 'Domine[wght].ttf'),
         wm_font='Domine,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A white feather on a blue sky, a park bench, a box of chocolates and a long straight road.',
         deco_desc='A sky-pale title band with a row of chocolates in paper cups along its foot; chocolate buttons, the close in red foil',
         lnf_desc='A kind, simple man telling his life story on a bench: a feather, chocolates and a long road.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=5, rtop=10, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=10, panel_r=10,
         splash=dict(title='feather', sub='a long way to run', style='dots', letter=6, weight='Font.Medium', size=62),
         icon_cols=[SKYF, CHOC, FOILR, PARKG])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
