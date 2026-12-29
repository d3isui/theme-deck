"""Beacon — the last great war of an age, fought before a white city of seven tiers cut into a mountain: chains of signal
fires leaping from peak to peak, white stone and silver, a blossoming white tree, black banners and the red fire of a
volcano on the horizon. Light 'Whitestone' by default, dark 'Siege' (smoke, ash and fire)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
WSTONE, SILVERB, FIREB, ASHB, PEAK, GOLDB = (236, 234, 226), (180, 186, 194), (250, 140, 40), (60, 56, 54), (110, 116, 124), (210, 180, 110)

WHITE_ = variant('Beacon', 'whitestone', 'Whitestone (light)', False,
    win=(234, 234, 230), view=(246, 246, 242), surf=(220, 220, 214), text=(30, 32, 38), muted=(110, 112, 118),
    accent=(170, 120, 40), selbg=(60, 66, 80), link=(50, 80, 130), visited=(120, 80, 50), pos=(60, 110, 60), neu=(180, 130, 30), neg=(180, 50, 30),
    line=(186, 186, 180), solid='#c8ccd0', title_on=(30, 32, 38), title_off=(156, 158, 160), shadow=(20, 24, 30), band=(226, 226, 220), peak=PEAK)
SIEGE = variant('Beacon', 'siege', 'Siege (dark)', True,
    win=(22, 20, 20), view=(13, 12, 12), surf=(34, 31, 30), text=(228, 222, 214), muted=(140, 132, 124),
    accent=FIREB, selbg=(100, 40, 20), link=(200, 200, 210), visited=(220, 150, 120), pos=(150, 180, 130), neu=GOLDB, neg=(230, 70, 40),
    line=(0, 0, 0), solid='#1a1716', title_on=(236, 230, 220), title_off=(110, 102, 96), shadow=(0, 0, 0), band=(30, 27, 26), peak=(70, 66, 64))
V = (WHITE_, SIEGE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a chain of mountain peaks along the foot, a signal fire burning on top of one every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    yb = by0 + TT
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    out = []
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 or base + 12 > x1: continue
        i = int(round((base - origin) / 12))
        h = 7 if i % 2 == 0 else 4.5
        out.append(pth(f'M{base:.2f},{yb:.2f} L{base + 6:.2f},{yb - h:.2f} L{base + 12:.2f},{yb:.2f} Z', fill=P['peak'], op=0.9 * a))
        if i % 2 == 0:
            out.append(pth(f'M{base + 4.6:.2f},{yb - h:.2f} Q{base + 6:.2f},{yb - h - 4:.2f} {base + 7.4:.2f},{yb - h:.2f} Z', fill=FIREB, op=a))
    return out

def btn(P, kind, st, bw, bh):
    """white stone roundels rimmed in silver; close burns with a signal fire"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        out = [circ(cx, cy, 8, SILVERB, op), circ(cx, cy, 6.8, (40, 34, 30), op)]
        out.append(pth(f'M{cx - 4:.2f},{cy + 4:.2f} Q{cx - 3:.2f},{cy - 2:.2f} {cx:.2f},{cy - 6:.2f} Q{cx + 3:.2f},{cy - 2:.2f} {cx + 4:.2f},{cy + 4:.2f} Z', fill=FIREB if not hov else (255, 190, 90), op=op))
        return ''.join(out)
    stone = WSTONE if not hov else (255, 250, 236)
    return circ(cx, cy, 8, SILVERB, op) + circ(cx, cy, 6.8, stone, op) + glyph(kind, cx, cy, 1.9, (60, 64, 72), op, 1.5)

def pop_ex(P, n, x, y, w_, h_):
    """seven tiny tiers of a white city in the top-right corner of popups"""
    if n != 'topright': return []
    out = []
    for k in range(4):
        w = 18 - k * 4
        out.append(rect(x + w_ - 14 - w / 2, y + 16 - k * 3, w, 2.4, hexp(SILVERB, 0.6)))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(SILVERB, 0.95)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(FIREB, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(GOLDB, 0.16), extra=pill_extra(side, hexp(FIREB), 3, 2))
    return None

S = dict(name='Beacon', slug='beacon', default='whitestone', aliases='light=whitestone dark=siege', variants=V,
         widget=('org.kde.beacon.peaks', 'Peaks', '120,100,480,420'),
         font=('Castoro Titling', 400, 14, 'castorotitling', 'CastoroTitling-Regular.ttf'),
         wm_font='Castoro Titling,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A white city of seven tiers, signal fires on the peaks, silver, a white tree and a red volcano sky.',
         deco_desc='A white-stone title band over a chain of peaks with signal fires; silver-rimmed stone buttons and a burning close',
         lnf_desc='The last great war of an age, before a white city cut into a mountain and a chain of signal fires.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='beacon', sub='the fires are lit', style='bar', letter=10, weight='Font.Normal', size=66),
         icon_cols=[WSTONE, FIREB, SILVERB, ASHB])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
