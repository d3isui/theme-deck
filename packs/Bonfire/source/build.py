"""Bonfire — a dying age of fire in a kingdom of ruins, where every rest by the flame brings the dead back with you: ash
grey and cold stone, worn and faded gold, the soft orange of embers, and thin, plain bars at the edge of your sight.
Dark 'Cinder' by default, light 'Pale' (an ash-white sky over the ruins)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
ASH, EMBER, FADED, HP, STAM, STONEB = (130, 126, 118), (236, 130, 50), (176, 150, 96), (160, 30, 30), (70, 130, 60), (70, 68, 64)

CINDER = variant('Bonfire', 'cinder', 'Cinder (dark)', True,
    win=(20, 19, 18), view=(12, 12, 11), surf=(32, 30, 28), text=(214, 208, 196), muted=(130, 124, 114),
    accent=EMBER, selbg=(90, 60, 30), link=(200, 180, 140), visited=(200, 130, 110), pos=(130, 170, 110), neu=FADED, neg=(200, 60, 50),
    line=(0, 0, 0), solid='#161514', title_on=(224, 214, 192), title_off=(100, 96, 90), shadow=(0, 0, 0), band=(26, 25, 24), trim=FADED)
PALE = variant('Bonfire', 'pale', 'Pale (light)', False,
    win=(222, 220, 214), view=(234, 232, 228), surf=(208, 206, 200), text=(34, 32, 30), muted=(110, 106, 100),
    accent=(150, 70, 20), selbg=(80, 76, 70), link=(80, 70, 50), visited=(120, 60, 40), pos=(60, 100, 50), neu=(150, 110, 40), neg=HP,
    line=(170, 166, 158), solid='#9e9a92', title_on=(34, 32, 30), title_off=(154, 150, 144), shadow=(20, 18, 14), band=(212, 210, 204), trim=(130, 108, 66))
V = (CINDER, PALE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a worn gold hairline along the foot, broken where it has rubbed away, with an ember rising from it every 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 3
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    out = []
    for base in range(int(k0), int(x1) + 24, 24):
        for l, r, o in ((base, base + 9, 0.85), (base + 11, base + 20, 0.6), (base + 21, base + 24, 0.85)):
            l2, r2 = max(x0, l), min(x1, r)
            if r2 - l2 > 0.2: out.append(rect(l2, y, r2 - l2, 1, hexp(P['trim'], o * a)))
        ex = base + 15
        if x0 <= ex - 1 and ex + 1 <= x1:
            out.append(circ(ex, y - 4, 0.9, EMBER, 0.9 * a)); out.append(circ(ex + 2, y - 8, 0.6, EMBER, 0.6 * a))
    return out

def btn(P, kind, st, bw, bh):
    """rough-cut stone tablets edged in faded gold; close holds a small ember"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    stone = STONEB if P['dark'] else (150, 146, 138)
    if hov: stone = mix(stone, EMBER, 0.25)
    d = f'M{cx - 7:.2f},{cy - 8:.2f} L{cx + 6.6:.2f},{cy - 8.4:.2f} L{cx + 8:.2f},{cy + 7:.2f} L{cx - 7.6:.2f},{cy + 8:.2f} Z'
    out = [pth(d, fill=stone, op=op), pth(d, stroke=P['trim'], sw=1, sop=op * 0.9)]
    if kind == 'close':
        out.append(circ(cx, cy, 4.6, EMBER, op * (0.5 if not hov else 0.8)))
        out.append(circ(cx, cy, 2.2, (255, 220, 140), op))
    else: out.append(glyph(kind, cx, cy, 2.2, (236, 226, 204) if P['dark'] else (30, 28, 26), op, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 10 if n == 'topleft' else 0; i1 = 10 if n == 'topright' else 0
    return [rect(x + i0, y + 3, w_ - i0 - i1, 0.8, hexp(P['trim'], 0.6))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['trim'], 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=1, fill=hexp(EMBER, 0.12), extra=pill_extra(side, hexp(EMBER), 2, 0))
    return None

S = dict(name='Bonfire', slug='bonfire', default='cinder', aliases='dark=cinder light=pale', variants=V,
         widget=('org.kde.bonfire.rest', 'Rest', '120,100,460,440'),
         font=('Spectral SC', 500, 14, 'spectralsc', 'SpectralSC-Medium.ttf'),
         wm_font='Spectral SC,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Ash grey and cold stone, worn faded gold, ember orange and thin, plain bars.',
         deco_desc='An ash-dark title band over a worn gold hairline with rising embers; rough stone tablet buttons, the close holding an ember',
         lnf_desc='A dying age of fire in a kingdom of ruins: ash, stone, faded gold and embers.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=1, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=1, panel_r=1,
         splash=dict(title='bonfire', sub='rest a while', style='bar', letter=12, weight='Font.Medium', size=60),
         icon_cols=[EMBER, FADED, ASH, HP])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
