"""Belfry — a gothic castle that rises out of the dark every hundred years, explored room by room: candlelit stone,
pointed arches, deep stained glass in violet, crimson and gold, ornate gilt frames, a blood moon and a rush of bats.
Dark 'Crypt' by default, light 'Chapel' (pale limestone with sunlight through the glass)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GILT, GILT_D, VIOLET, CRIMSON, GLASS_B, MOON = (214, 172, 80), (150, 112, 40), (110, 60, 170), (170, 20, 40), (50, 80, 190), (210, 50, 50)

CRYPT = variant('Belfry', 'crypt', 'Crypt (dark)', True,
    win=(22, 16, 28), view=(14, 10, 18), surf=(34, 26, 42), text=(232, 222, 236), muted=(150, 136, 160),
    accent=GILT, selbg=(90, 30, 60), link=(180, 150, 240), visited=(230, 120, 150), pos=(130, 200, 140), neu=GILT, neg=(240, 70, 80),
    line=(0, 0, 0), solid='#1a1220', title_on=(244, 226, 190), title_off=(110, 96, 116), shadow=(0, 0, 0), band=(30, 22, 38), arch=GILT_D)
CHAPEL = variant('Belfry', 'chapel', 'Chapel (light)', False,
    win=(232, 226, 214), view=(244, 240, 230), surf=(218, 210, 194), text=(36, 26, 36), muted=(112, 100, 110),
    accent=CRIMSON, selbg=(110, 60, 150), link=(70, 50, 150), visited=(140, 40, 70), pos=(50, 110, 60), neu=(160, 110, 20), neg=CRIMSON,
    line=(180, 168, 150), solid='#8c7aa0', title_on=(36, 26, 36), title_off=(160, 150, 144), shadow=(40, 20, 40), band=(222, 214, 198), arch=GILT_D)
V = (CRYPT, CHAPEL)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a gothic arcade along the foot: a row of pointed arches, one every 12 px, filled alternately with violet and crimson glass"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 1
    out = [band_rect(n, bx0, by0, bw, y, 1, hexp(P['arch'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        if base < x0 or base + 12 > x1: continue
        i = int(round((base - origin) / 12))
        glass = VIOLET if i % 2 == 0 else CRIMSON
        d = f'M{base + 2:.2f},{y:.2f} L{base + 2:.2f},{y - 4:.2f} Q{base + 2:.2f},{y - 8:.2f} {base + 6:.2f},{y - 10:.2f} Q{base + 10:.2f},{y - 8:.2f} {base + 10:.2f},{y - 4:.2f} L{base + 10:.2f},{y:.2f} Z'
        out.append(pth(d, fill=glass, op=0.75 * a))
        out.append(pth(d, stroke=P['arch'], sw=1, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """small rose windows: a gilt ring with four petals of stained glass; close glows crimson"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    glass = CRIMSON if kind == 'close' else (VIOLET if kind == 'minimize' else GLASS_B)
    if hov: glass = mix(glass, WHITE, 0.3)
    out = [circ(cx, cy, 8.6, GILT, op), circ(cx, cy, 7.2, (20, 14, 24), op)]
    for k in range(4):
        a_ = math.radians(45 + 90 * k)
        out.append(circ(cx + 3.4 * math.cos(a_), cy + 3.4 * math.sin(a_), 2.8, glass, op * 0.9))
    out.append(circ(cx, cy, 2.4, GILT, op))
    out.append(glyph(kind, cx, cy, 1.6, (30, 20, 30), op, 1.2) if kind != 'close' else circ(cx, cy, 1.1, (255, 220, 220), op))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """gilt corner flourishes on popups: a small trefoil in each top corner"""
    if n == 'topleft': cx = x + 10
    elif n == 'topright': cx = x + w_ - 10
    else: return []
    cy = y + 10
    return [circ(cx - 3, cy, 2.2, GILT, 0.8), circ(cx + 3, cy, 2.2, GILT, 0.8), circ(cx, cy - 3.6, 2.2, GILT, 0.8)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1.4, hexp(GILT, 0.9)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(VIOLET, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(VIOLET, 0.2), extra=pill_extra(side, hexp(GILT), 3, 2))
    return None

S = dict(name='Belfry', slug='belfry', default='crypt', aliases='dark=crypt light=chapel', variants=V,
         widget=('org.kde.belfry.rose', 'Rose', '120,100,440,460'),
         font=('Grenze Gotisch', 600, 16, 'grenzegotisch', 'GrenzeGotisch[wght].ttf'),
         wm_font='Grenze Gotisch,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Candlelit stone, pointed arches, violet, crimson and gold stained glass and a blood moon.',
         deco_desc='A dark title band over a gothic arcade of stained-glass arches; small rose-window buttons in gilt',
         lnf_desc='A gothic castle risen from the dark: stained glass, gilt frames, a blood moon and bats.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=17),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='belfry', sub='the castle rises', style='bar', letter=4, weight='Font.DemiBold', size=78),
         icon_cols=[VIOLET, CRIMSON, GILT, GLASS_B])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
