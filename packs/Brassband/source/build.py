"""Brassband — a 1967 concept record by a pop group dressed as an imaginary Edwardian brass band: satin military jackets
in acid yellow, pink, cyan and orange, gold braid and epaulettes, a big bass drum painted with circus lettering, a bed of
flowers spelling things out, and a crowd of cut-out faces behind. Light 'Satin' by default (bright satin colours on cream),
dark 'Garden' (the flower bed at dusk)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SATY, SATP, SATC, SATO, BRAID = (250, 210, 40), (240, 90, 150), (60, 190, 210), (250, 130, 40), (214, 170, 70)

SATIN = variant('Brassband', 'satin', 'Satin (light)', False,
    win=(250, 244, 230), view=(255, 251, 240), surf=(240, 230, 210), text=(40, 30, 40), muted=(124, 108, 112),
    accent=(210, 60, 120), selbg=(110, 50, 90), link=(30, 130, 160), visited=(130, 60, 130), pos=(60, 140, 70), neu=(210, 150, 20), neg=(200, 50, 50),
    line=(236, 224, 204), solid='#f6eedc', title_on=(40, 30, 40), title_off=(176, 160, 156), shadow=(60, 40, 40), band=(252, 240, 214), cord=BRAID)
GARD = variant('Brassband', 'garden', 'Garden (dark)', True,
    win=(26, 30, 36), view=(15, 18, 22), surf=(38, 44, 52), text=(244, 236, 224), muted=(160, 150, 150),
    accent=SATY, selbg=(90, 60, 100), link=(140, 220, 230), visited=(240, 170, 210), pos=(140, 210, 140), neu=SATY, neg=(250, 90, 90),
    line=(0, 0, 0), solid='#161a20', title_on=(250, 242, 230), title_off=(100, 104, 112), shadow=(0, 0, 0), band=(32, 38, 46), cord=BRAID)
V = (SATIN, GARD)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """gold military braid looped along the foot of the band, a knot every 12 px"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT - 5
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} C{b + 2:.2f},{yb - 5:.2f} {b + 10:.2f},{yb - 5:.2f} {b + 12:.2f},{yb:.2f}', stroke=P['cord'], sw=1, sop=0.95 * a))
        out.append(pth(f'M{b:.2f},{yb:.2f} C{b + 2:.2f},{yb + 4:.2f} {b + 10:.2f},{yb + 4:.2f} {b + 12:.2f},{yb:.2f}', stroke=P['cord'], sw=1, sop=0.95 * a))
        out.append(circ(b, yb, 1.2, P['cord'], a))
    return out

def btn(P, kind, st, bw, bh):
    """domed brass uniform buttons stamped with a star, on satin of a different colour each; close on pink"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    sat = SATP if kind == 'close' else (SATC if kind == 'minimize' else SATO)
    gold = mix(BRAID, WHITE, 0.3) if hov else BRAID
    star = 'M' + ' L'.join(f'{cx + (3.6 if k % 2 == 0 else 1.6) * math.cos(-math.pi / 2 + k * math.pi / 5):.2f},{cy + (3.6 if k % 2 == 0 else 1.6) * math.sin(-math.pi / 2 + k * math.pi / 5):.2f}' for k in range(10)) + ' Z'
    return circ(cx, cy, 8.6, sat, op) + circ(cx, cy, 6.4, mix(gold, (0, 0, 0), 0.2), op) + circ(cx - 0.4, cy - 0.5, 5.6, gold, op) + pth(star, fill=mix(gold, (0, 0, 0), 0.35), op=op)

def pop_ex(P, n, x, y, w_, h_):
    return [rect(x + w_ - 20, y + 6, 12, 3, hexp(BRAID, 0.9)), rect(x + w_ - 20, y + 10, 12, 1.2, hexp(BRAID, 0.7))] if n == 'topright' else []

S = dict(name='Brassband', slug='brassband', default='satin', aliases='light=satin dark=garden', variants=V,
         widget=('org.kde.brassband.bandstand', 'Bandstand', '120,100,460,440'),
         font=('Sail', 400, 16, 'sail', 'Sail-Regular.ttf'),
         wm_font='Sail,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='An imaginary Edwardian brass band in acid-bright satin jackets, gold braid, a painted bass drum and a bed of flowers.',
         deco_desc='A cream title band with gold military braid looped along its foot; domed brass star buttons on bright satin',
         lnf_desc='A 1967 concept record dressed as a brass band: satin jackets in acid colours, gold braid and a painted drum.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=24, spacing=3, rtop=6, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(SATY, 1, 0.95), (SATP, 1, 0.95), (SATC, 1, 0.95), (BRAID, 1, 0.9)]),
         task=focus_task(SATY, SATP, r=6), pop_r=6, panel_r=6,
         splash=dict(title='Brassband', sub='the band begins to play', style='dots', letter=2, weight='Font.Normal', size=74),
         icon_cols=[SATY, SATP, SATC, BRAID])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
