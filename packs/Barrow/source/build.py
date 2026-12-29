"""Barrow — a cold northern province of pine, snow and burial mounds, where dragons have come back: smoke-grey and
silver, worn iron, a thin ornate compass line, and three vital colours, health red, magic blue and stamina green.
Dark 'Tomb' by default, light 'Smoke' (the pale silver-grey of a winter sky)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SILVER, IRON, HEALTH, MAGIC, STAMINA, EMBER = (206, 210, 212), (70, 74, 76), (176, 40, 34), (60, 110, 200), (70, 150, 80), (220, 150, 70)

TOMB = variant('Barrow', 'tomb', 'Tomb (dark)', True,
    win=(24, 25, 26), view=(15, 16, 17), surf=(36, 37, 38), text=(222, 222, 216), muted=(140, 140, 136),
    accent=SILVER, selbg=(70, 74, 80), link=(150, 180, 220), visited=(200, 160, 120), pos=(120, 190, 120), neu=EMBER, neg=(220, 80, 70),
    line=(0, 0, 0), solid='#1c1d1e', title_on=(236, 236, 230), title_off=(110, 110, 106), shadow=(0, 0, 0), band=(30, 31, 32), orn=SILVER)
SMOKE = variant('Barrow', 'smoke', 'Smoke (light)', False,
    win=(222, 223, 222), view=(236, 237, 236), surf=(208, 210, 210), text=(30, 30, 30), muted=(104, 106, 106),
    accent=(60, 64, 68), selbg=(70, 74, 80), link=(40, 80, 150), visited=(120, 80, 50), pos=(50, 120, 60), neu=(170, 120, 40), neg=(170, 40, 34),
    line=(160, 162, 162), solid='#8c9094', title_on=(30, 30, 30), title_off=(150, 152, 152), shadow=(30, 30, 34), band=(214, 216, 216), orn=IRON)
V = (TOMB, SMOKE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a thin double compass line along the foot with a small lozenge every 24 px, like the bearing line of a compass"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 5
    out = [band_rect(n, bx0, by0, bw, y - 2, 1, hexp(P['orn'], 0.55 * a)), band_rect(n, bx0, by0, bw, y + 2, 1, hexp(P['orn'], 0.55 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        cx = base + 12
        if cx - 4 < x0 or cx + 4 > x1: continue
        out.append(pth(f'M{cx - 4:.2f},{y + 0.5:.2f} L{cx:.2f},{y - 2.5:.2f} L{cx + 4:.2f},{y + 0.5:.2f} L{cx:.2f},{y + 3.5:.2f} Z', fill=P['orn'], op=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """silver-edged lozenges, like the marks on a compass; close glows health red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    edge = HEALTH if kind == 'close' else P['orn']
    if hov: edge = mix(edge, WHITE, 0.3)
    d = f'M{cx:.2f},{cy - 9:.2f} L{cx + 9:.2f},{cy:.2f} L{cx:.2f},{cy + 9:.2f} L{cx - 9:.2f},{cy:.2f} Z'
    out = [pth(d, fill=P['band'], op=op), pth(d, stroke=edge, sw=1.4, sop=op)]
    if hov or prs: out.insert(0, pth(d, fill=edge, op=op * 0.25))
    out.append(glyph(kind, cx, cy, 2.0, edge if kind == 'close' else P['title_on'], op, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a single compass lozenge at the top centre of popups, on a thin line"""
    if n != 'top': return []
    cx = x + w_ / 2
    return [rect(x, y + 4, w_, 1, hexp(P['orn'], 0.5)),
            pth(f'M{cx - 5:.2f},{y + 4.5:.2f} L{cx:.2f},{y + 1:.2f} L{cx + 5:.2f},{y + 4.5:.2f} L{cx:.2f},{y + 8:.2f} Z', fill=P['orn'], op=0.9)] if w_ > 20 else []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['orn'], 0.7)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(P['orn'], 0.4))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(SILVER, 0.12), extra=pill_extra(side, hexp(P['orn']), 2, 1))
    return None

S = dict(name='Barrow', slug='barrow', default='tomb', aliases='dark=tomb light=smoke', variants=V,
         widget=('org.kde.barrow.stars', 'Stars', '120,100,460,420'),
         font=('Marcellus SC', 400, 14, 'marcellussc', 'MarcellusSC-Regular.ttf'),
         wm_font='Marcellus SC,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Smoke-grey and silver, worn iron, a thin ornate compass line and three vital colours.',
         deco_desc='A smoke-grey title band over a double compass line with a lozenge every 24 px; silver lozenge buttons',
         lnf_desc='A cold northern province of pine, snow and burial mounds, under a sky full of constellations.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='barrow', sub='the mounds are waking', style='bar', letter=10, weight='Font.Normal', size=66),
         icon_cols=[SILVER, HEALTH, MAGIC, STAMINA])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
