"""Regrowth — twenty years after the outbreak, when the city has gone back to green: cracked concrete and rust, ivy
pouring over every ledge, moss in the gutters and fireflies after dark. Light 'Summer' (sunlight through broken windows),
dark 'Winter' (blue-grey cold, and the orange of a fire)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
IVY, IVY_D, MOSS, RUST, FIRE = (96, 140, 62), (58, 92, 40), (128, 150, 78), (156, 86, 48), (226, 140, 60)

SUMMER = variant('Regrowth', 'summer', 'Summer (light)', False,
    win=(226, 224, 210), view=(238, 236, 226), surf=(210, 208, 192), text=(40, 44, 36), muted=(110, 112, 100),
    accent=(90, 124, 58), selbg=(84, 116, 54), link=(64, 104, 72), visited=(160, 100, 60), pos=(76, 128, 56), neu=(176, 128, 40),
    neg=(168, 60, 40), line=(150, 148, 136), solid='#5d6b4a', title_on=(44, 48, 40), title_off=(140, 140, 128), shadow=(30, 40, 20),
    band=(214, 212, 196), leaf=IVY, leaf2=MOSS)
WINTER = variant('Regrowth', 'winter', 'Winter (dark)', True,
    win=(30, 34, 38), view=(20, 23, 26), surf=(42, 47, 52), text=(226, 230, 232), muted=(150, 158, 164),
    accent=FIRE, selbg=(150, 88, 40), link=(160, 190, 210), visited=(210, 170, 140), pos=(140, 190, 120), neu=(220, 180, 90),
    neg=(220, 90, 70), line=(6, 8, 10), solid='#2b3238', title_on=(228, 232, 234), title_off=(120, 128, 134), shadow=(0, 6, 12),
    band=(38, 43, 48), leaf=(92, 120, 84), leaf2=(150, 170, 160))
V = (SUMMER, WINTER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def leaf(cx, cy, s, rot, col, a):
    """one ivy leaf: a solid oval, tilted, with a lighter vein"""
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{s:.2f}" ry="{s * 0.62:.2f}" transform="rotate({rot} {cx:.2f} {cy:.2f})" '
            f'style="fill:{hx(col)};fill-opacity:{a:.2f}"/>')

IVY_RUN = [(4, 2.2, 3.4, 80), (10, 3.8, 3.8, 110), (16, 2.0, 3.2, 70), (21, 3.4, 3.4, 100)]   # (x, y, size, angle) every 24 px
def ivy(x0, x1, y, P, a, origin=0):
    """a fringe of ivy along a ledge, on a 24 px repeat"""
    out = []
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for i, (dx, dy, s, r) in enumerate(IVY_RUN):
            cx = base + dx
            if cx - s >= x0 and cx + s <= x1: out.append(leaf(cx, y + dy, s, r, P['leaf'] if i % 2 == 0 else P['leaf2'], a))
    return out

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """ivy hanging along the top edge, a moss line and a rust stain along the foot"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    origin = bx0 + bw if nn == 'topleft' else bx0
    ins = 10 if (nn in ('topleft', 'topright') and not mx) else 0
    out = ivy(x0 + (ins if nn == 'topleft' else 0), x1 - (ins if nn == 'topright' else 0), by0 + 1, P, 0.9 * a, origin)
    out += [band_rect(n, bx0, by0, bw, by0 + TT - 3, 3, hexp(MOSS if not P['dark'] else (70, 92, 64), a)),
            band_rect(n, bx0, by0, bw, by0 + TT - 5, 2, hexp(RUST, 0.35 * a))]
    return out

def btn(P, kind, st, bw, bh):
    """worn steel washers; the close one is rusted through"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 1
    ring = RUST if kind == 'close' else ((150, 154, 150) if not P['dark'] else (120, 128, 134))
    if hov: ring = mix(ring, WHITE, 0.25) if kind != 'close' else FIRE
    face = P['band']
    return ''.join([circ(cx, cy, 7.6, ring, op), circ(cx, cy, 4.6, face, op), circ(cx - 2, cy - 2.6, 1.2, WHITE, op * 0.4),
                    glyph(kind, cx, cy, 2.2, P['text'], op, 1.5)])

def pop_ex(P, n, x, y, w_, h_):
    """ivy creeping in at the top-left corner of popups, moss along the foot"""
    out = []
    if n == 'topleft':
        for i, (dx, dy, s, r) in enumerate([(6, 6, 3.4, 40), (12, 4, 2.6, 80), (5, 13, 2.8, 120), (17, 7, 2.2, 60), (9, 19, 2.2, 150)]):
            out.append(leaf(x + dx, y + dy, s, r, P['leaf'] if i % 2 == 0 else P['leaf2'], 0.95))
    if n in ('bottom', 'bottomleft', 'bottomright'):
        i0 = 12 if n == 'bottomleft' else 0; i1 = 12 if n == 'bottomright' else 0
        out.append(rect(x + i0, y + h_ - 7, w_ - i0 - i1, 2, hexp(MOSS, 0.8)))
    return out

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1.6, hexp(MOSS if not P['dark'] else FIRE, 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        c = IVY if not P['dark'] else FIRE
        return dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(c, 0.18), extra=pill_extra(side, hexp(c), 3, 4))
    return None

S = dict(name='Regrowth', slug='regrowth', default='summer', aliases='light=summer dark=winter', variants=V,
         widget=('org.kde.regrowth.skyline', 'Skyline', '120,100,460,420'),
         font=('Antonio', 600, 15, 'antonio', 'Antonio[wght].ttf'),
         wm_font='Antonio,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Cracked concrete, rust and ivy pouring over every ledge, and fireflies after dark.',
         deco_desc='A concrete title band with ivy hanging from its top edge and moss and rust along its foot; worn steel washer buttons',
         lnf_desc='Twenty years on, when the city has gone back to green: concrete, rust, ivy and fireflies.',
         geo=dict(title_edge=(7, 9), edges=(16, 24), bw=22, spacing=4, rtop=6, title_size=17),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=6, panel_r=6,
         splash=dict(title='regrowth', sub='the city grows back', style='bar', letter=6, weight='Font.DemiBold', size=72),
         icon_cols=[IVY, RUST, (120, 128, 134), FIRE])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
