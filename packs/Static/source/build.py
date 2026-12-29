"""Static — a man walks into a fog-bound lakeside town after a letter from someone who shouldn't be able to write one: thick
grey-white fog, rust and peeling paint, chain-link and wire mesh, a pocket radio that hisses when something is near, a
typewritten note and one red square. Light 'Fog' by default, dark 'Otherworld' (rust, grime and the dark under the town)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
FOGS, RUSTX, RUST_D, MESH, REDSQ, PAPER = (206, 206, 200), (140, 70, 40), (80, 40, 26), (110, 110, 106), (170, 20, 20), (232, 226, 210)

FOG = variant('Static', 'fog', 'Fog (light)', False,
    win=(216, 216, 212), view=(230, 230, 226), surf=(202, 202, 196), text=(34, 32, 30), muted=(110, 108, 104),
    accent=REDSQ, selbg=(90, 88, 84), link=(60, 70, 90), visited=(110, 50, 40), pos=(70, 100, 60), neu=(150, 110, 40), neg=REDSQ,
    line=(176, 176, 170), solid='#b8b8b2', title_on=(34, 32, 30), title_off=(158, 158, 152), shadow=(20, 20, 20), band=(208, 208, 204), mesh=MESH)
OTHER = variant('Static', 'otherworld', 'Otherworld (dark)', True,
    win=(26, 20, 18), view=(16, 12, 11), surf=(40, 30, 26), text=(222, 210, 196), muted=(140, 120, 106),
    accent=(200, 50, 40), selbg=(90, 30, 20), link=(190, 170, 150), visited=(200, 120, 100), pos=(140, 160, 110), neu=(200, 150, 70), neg=(220, 50, 40),
    line=(0, 0, 0), solid='#1e1614', title_on=(232, 216, 196), title_off=(110, 92, 80), shadow=(0, 0, 0), band=(36, 27, 23), mesh=RUSTX)
V = (FOG, OTHER)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of chain-link mesh along the foot: diamond wires on a 6 px pitch between two rails"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 7
    out = [band_rect(n, bx0, by0, bw, y, 0.9, hexp(P['mesh'], a)), band_rect(n, bx0, by0, bw, y + 6, 0.9, hexp(P['mesh'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 6 > x1: continue
        out.append(pth(f'M{t:.2f},{y + 0.5:.2f} L{t + 3:.2f},{y + 3.4:.2f} L{t:.2f},{y + 6.3:.2f} M{t + 6:.2f},{y + 0.5:.2f} L{t + 3:.2f},{y + 3.4:.2f} L{t + 6:.2f},{y + 6.3:.2f}',
                       stroke=P['mesh'], sw=0.7, sop=0.8 * a))
    return out

def btn(P, kind, st, bw, bh):
    """radio dials: a knurled knob with a pointer; close is a flat red square"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        col = mix(REDSQ, WHITE, 0.2) if hov else REDSQ
        return rect(cx - 6.6, cy - 6.6, 13.2, 13.2, hexp(col, op)) + glyph(kind, cx, cy, 1.8, (240, 220, 210), op * (1 if hov else 0.7), 1.4)
    knob = (70, 68, 64) if not hov else (100, 98, 92)
    out = [circ(cx, cy, 8, (30, 28, 26), op), circ(cx, cy, 6.8, knob, op)]
    for k in range(12):
        a_ = math.radians(30 * k)
        out.append(circ(cx + 7.4 * math.cos(a_), cy + 7.4 * math.sin(a_), 0.6, (30, 28, 26), op))
    out.append(glyph(kind, cx, cy, 1.7, (220, 216, 206), op, 1.3))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a rust stain bleeding down from the top-right corner of popups"""
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 20:.2f},{y + 2:.2f} Q{x + w_ - 14:.2f},{y + 14:.2f} {x + w_ - 16:.2f},{y + 24:.2f} L{x + w_ - 12:.2f},{y + 24:.2f} Q{x + w_ - 8:.2f},{y + 12:.2f} {x + w_ - 4:.2f},{y + 2:.2f} Z', fill=RUSTX, op=0.35)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['mesh'], 0.9)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(P['mesh'], 0.6))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=0, fill=hexp(REDSQ, 0.12), extra=pill_extra(side, hexp(REDSQ), 3, 0))
    return None

S = dict(name='Static', slug='static', default='fog', aliases='light=fog dark=otherworld', variants=V,
         widget=('org.kde.static.radio', 'Radio', '120,100,460,440'),
         font=('Courier Prime', 400, 13, 'courierprime', 'CourierPrime-Regular.ttf'),
         wm_font='Courier Prime,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Thick fog, rust and peeling paint, chain-link mesh, a hissing pocket radio and one red square.',
         deco_desc='A fog-grey title band over a strip of chain-link mesh; knurled radio-dial buttons and a flat red square to close',
         lnf_desc='A fog-bound lakeside town, rust and chain-link, a hissing pocket radio and a typewritten letter.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=0, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=0, panel_r=0,
         splash=dict(title='static', sub='the fog never lifts', style='bar', letter=10, weight='Font.Normal', size=60),
         icon_cols=[REDSQ, FOGS, RUSTX, MESH])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
