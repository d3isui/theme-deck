"""Sector — a mercenary in a rain-dark industrial megacity that drinks a planet's glowing green lifeblood: riveted rust
and gunmetal steel, pipes, a seam of mako-green glow, and buttons like little orbs of crystallised power.
Dark 'Glow' by default, light 'Steel'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
MAKO, RUST, STEEL, ORB_R, ORB_B, ORB_Y = (90, 240, 150), (150, 80, 46), (96, 104, 110), (230, 60, 50), (60, 130, 240), (240, 210, 60)

GLOW = variant('Sector', 'glow', 'Glow (dark)', True,
    win=(22, 26, 28), view=(14, 17, 19), surf=(34, 39, 42), text=(220, 230, 226), muted=(130, 146, 140),
    accent=MAKO, selbg=(30, 110, 76), link=(110, 220, 200), visited=(200, 150, 220), pos=MAKO, neu=ORB_Y, neg=ORB_R,
    line=(0, 0, 0), solid='#161a1c', title_on=(200, 255, 220), title_off=(100, 110, 108), shadow=(0, 0, 0), band=(42, 46, 48), rivet=(120, 128, 130), seam=MAKO)
STEELV = variant('Sector', 'steel', 'Steel (light)', False,
    win=(218, 222, 222), view=(234, 237, 236), surf=(204, 208, 208), text=(28, 34, 34), muted=(100, 110, 110),
    accent=(30, 130, 84), selbg=(40, 110, 80), link=(30, 100, 110), visited=(120, 70, 140), pos=(30, 130, 70), neu=(170, 130, 20), neg=(180, 50, 40),
    line=(150, 156, 156), solid='#6c7478', title_on=(30, 36, 36), title_off=(150, 156, 156), shadow=(20, 30, 30), band=(196, 200, 200), rivet=(140, 120, 100), seam=(30, 160, 100))
V = (GLOW, STEELV)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a riveted rust plate along the foot with a mako-green seam glowing beneath it; one rivet per 24 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 9, 7, hexp(RUST if P['dark'] else mix(RUST, WHITE, 0.25), 0.9 * a)),
           band_rect(n, bx0, by0, bw, by0 + TT - 2, 2, hexp(P['seam'], a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        cx = base + 12
        if cx - 2 < x0 or cx + 2 > x1: continue
        out.append(circ(cx, by0 + TT - 5.5, 1.8, P['rivet'], a))
        out.append(circ(cx - 0.5, by0 + TT - 6, 0.7, WHITE, 0.5 * a))
    return out

def btn(P, kind, st, bw, bh):
    """glowing orbs set in steel sockets: red closes, green maximises, blue minimises"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'close': ORB_R, 'maximize': MAKO, 'restore': MAKO, 'minimize': ORB_B}.get(kind, ORB_Y)
    out = [circ(cx, cy, 8.6, STEEL, op), circ(cx, cy, 7.4, (20, 22, 24), op)]
    if hov or prs: out.append(circ(cx, cy, 9.6, col, op * 0.3))
    out.append(f'<defs><radialGradient id="o{kind}{st}" cx="0.38" cy="0.35" r="0.7"><stop offset="0" stop-color="#ffffff"/>'
               f'<stop offset="0.35" stop-color="{hx(mix(col, WHITE, 0.3))}"/><stop offset="1" stop-color="{hx(mix(col, (0, 0, 0), 0.45))}"/></radialGradient></defs>')
    out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="6.4" style="fill:url(#o{kind}{st});fill-opacity:{op * (1 if hov else 0.9):.2f}"/>')
    out.append(glyph(kind, cx, cy, 2.0, (255, 255, 255), op * 0.9, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a mako seam across the top of popups"""
    if n not in ('top', 'topleft', 'topright'): return []
    i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
    return [rect(x + i0, y + 2, w_ - i0 - i1, 1.5, hexp(P['seam'], 0.85))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(RUST, 0.9)), rect(x + i0, y + 3, w_ - i0 - i1, 1, hexp(P['seam'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=4, fill=hexp(MAKO, 0.14), extra=pill_extra(side, hexp(P['seam']), 3, 3))
    return None

S = dict(name='Sector', slug='sector', default='glow', aliases='dark=glow light=steel', variants=V,
         widget=('org.kde.sector.slots', 'Slots', '120,100,460,400'),
         font=('Quantico', 700, 14, 'quantico', 'Quantico-Bold.ttf'),
         wm_font='Quantico,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Riveted rust and gunmetal, pipes, a seam of glowing green and orb buttons.',
         deco_desc='A gunmetal title band over a riveted rust plate and a glowing green seam; orb buttons in steel sockets',
         lnf_desc='A rain-dark industrial megacity of rust and steel, lit by a glowing green seam.',
         geo=dict(title_edge=(5, 13), edges=(16, 24), bw=22, spacing=4, rtop=4, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=4, panel_r=4,
         splash=dict(title='sector', sub='the reactor hums', style='bar', letter=10, weight='Font.Bold', size=66),
         icon_cols=[MAKO, RUST, ORB_B, ORB_R])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
