"""Aria — a sixteen-bit steampunk opera at the end of a world: a gilded opera house in crimson velvet, a mad jester's
violet, the iron and steam of armoured machines, snowbound mining towns, and the sheet music of one famous aria.
Dark 'Opera' by default (velvet crimson-violet and gold), light 'Snowfield' (snowy grey-white and iron)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
VELV, GILTA, VIOL, IRONA, STEAM, SNOWA = (130, 20, 40), (220, 180, 90), (120, 70, 160), (80, 84, 92), (220, 226, 232), (236, 238, 242)

OPERA = variant('Aria', 'opera', 'Opera (dark)', True,
    win=(30, 14, 24), view=(20, 8, 16), surf=(44, 22, 36), text=(240, 226, 220), muted=(170, 140, 150),
    accent=GILTA, selbg=(110, 30, 60), link=(200, 170, 240), visited=(240, 150, 170), pos=(150, 210, 140), neu=GILTA, neg=(240, 80, 90),
    line=(0, 0, 0), solid='#22101c', title_on=(250, 232, 200), title_off=(130, 100, 112), shadow=(0, 0, 0), band=(40, 18, 32), ink=GILTA)
SNOW = variant('Aria', 'snowfield', 'Snowfield (light)', False,
    win=(232, 234, 238), view=(244, 245, 248), surf=(216, 220, 226), text=(30, 26, 40), muted=(106, 104, 120),
    accent=VELV, selbg=(110, 60, 140), link=(70, 60, 150), visited=(130, 40, 70), pos=(50, 110, 60), neu=(160, 120, 30), neg=VELV,
    line=(176, 180, 190), solid='#a8aebc', title_on=(30, 26, 40), title_off=(156, 156, 168), shadow=(30, 30, 40), band=(222, 224, 230), ink=IRONA)
V = (OPERA, SNOW)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a five-line music staff along the foot with a note every 24 px, rising and falling like a melody"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    top = by0 + TT - 11
    out = [band_rect(n, bx0, by0, bw, top + i * 2.2, 0.6, hexp(P['ink'], 0.7 * a)) for i in range(5)]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    steps = [3, 1, 2, 0]
    for base in range(int(k0), int(x1) + 24, 24):
        nx = base + 12
        if nx - 2 < x0 or nx + 3 > x1: continue
        i = int(round((base - origin) / 24)) % 4
        ny = top + steps[i] * 2.2 + 1.1
        out.append(f'<ellipse cx="{nx:.2f}" cy="{ny:.2f}" rx="1.9" ry="1.3" transform="rotate(-20 {nx:.2f} {ny:.2f})" style="fill:{hx(P["ink"])};fill-opacity:{a:.2f}"/>')
        out.append(rect(nx + 1.4, ny - 6, 0.7, 6, hexp(P['ink'], a)))
    return out

def btn(P, kind, st, bw, bh):
    """gilt medallions with velvet centres, like the boxes of an opera house; close is crimson"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    centre = VELV if kind == 'close' else (VIOL if P['dark'] else IRONA)
    if hov: centre = mix(centre, WHITE, 0.25)
    out = [circ(cx, cy, 8.6, GILTA, op), circ(cx, cy, 7.2, mix(GILTA, (0, 0, 0), 0.4), op), circ(cx, cy, 6.2, centre, op)]
    for k in range(8):
        a_ = math.radians(45 * k)
        out.append(circ(cx + 7.9 * math.cos(a_), cy + 7.9 * math.sin(a_), 0.7, (255, 236, 180), op))
    out.append(glyph(kind, cx, cy, 1.9, (255, 240, 210), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small treble-clef-like curl in the top-left of popups"""
    if n != 'topleft': return []
    cx, cy = x + 12, y + 14
    return [pth(f'M{cx:.2f},{cy + 8:.2f} L{cx:.2f},{cy - 9:.2f} Q{cx + 6:.2f},{cy - 6:.2f} {cx:.2f},{cy - 1:.2f} Q{cx - 5:.2f},{cy + 3:.2f} {cx + 1:.2f},{cy + 5:.2f} Q{cx + 6:.2f},{cy + 4:.2f} {cx + 3:.2f},{cy}', stroke=P['ink'], sw=1.2, sop=0.8)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.4, hexp(GILTA, 0.9)), rect(x + i0, y + 3, w_ - i0 - i1, 1.4, hexp(VELV, 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(VELV, 0.2), extra=pill_extra(side, hexp(GILTA), 3, 2))
    return None

S = dict(name='Aria', slug='aria', default='opera', aliases='dark=opera light=snowfield', variants=V,
         widget=('org.kde.aria.score', 'Score', '120,100,460,440'),
         font=('Playfair Display SC', 700, 14, 'playfairdisplaysc', 'PlayfairDisplaySC-Bold.ttf'),
         wm_font='Playfair Display SC,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A gilded opera house in crimson velvet, a jester\'s violet, steam and iron, and sheet music.',
         deco_desc='A velvet title band over a five-line music staff with a note every 24 px; gilt opera-box medallion buttons',
         lnf_desc='A sixteen-bit steampunk opera at the end of a world: velvet, gold, steam and sheet music.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='aria', sub='overture', style='dots', letter=16, weight='Font.Bold', size=64),
         icon_cols=[VELV, GILTA, VIOL, IRONA])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
