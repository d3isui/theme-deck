"""Ringfall — a lone armoured soldier crash-landed on a vast ring-shaped world hanging in space: an arc of land curving up
into a blue-green sky, olive armour, a segmented blue energy shield, a motion tracker and a cool cyan visor HUD.
Light 'Skyline' by default (pale sky over the ring), dark 'Orbit' (deep space with the ring lit edge-on)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SHIELD, VISOR, ARMOUR, SKY, TRACK, ALIEN = (90, 170, 255), (120, 230, 240), (96, 110, 64), (170, 214, 226), (230, 70, 60), (170, 90, 220)

SKYL = variant('Ringfall', 'skyline', 'Skyline (light)', False,
    win=(226, 234, 236), view=(240, 245, 246), surf=(210, 222, 226), text=(24, 32, 38), muted=(96, 110, 118),
    accent=(30, 110, 200), selbg=(40, 100, 170), link=(20, 100, 180), visited=(120, 70, 170), pos=(60, 130, 50), neu=(180, 140, 30), neg=(190, 50, 40),
    line=(160, 176, 182), solid='#9cc4d0', title_on=(24, 32, 38), title_off=(150, 164, 170), shadow=(20, 40, 60), band=(214, 226, 230), seg=(40, 120, 220))
ORBIT = variant('Ringfall', 'orbit', 'Orbit (dark)', True,
    win=(16, 22, 30), view=(9, 13, 19), surf=(26, 34, 44), text=(214, 232, 240), muted=(120, 146, 160),
    accent=SHIELD, selbg=(30, 80, 140), link=VISOR, visited=(200, 150, 240), pos=(140, 210, 110), neu=(240, 200, 90), neg=TRACK,
    line=(0, 0, 0), solid='#0e1620', title_on=(220, 240, 250), title_off=(96, 116, 130), shadow=(0, 4, 12), band=(22, 30, 40), seg=SHIELD)
V = (SKYL, ORBIT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a segmented energy shield along the foot: four slanted cells per 24 px, glowing blue"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 6
    out = [band_rect(n, bx0, by0, bw, by0 + TT - 1, 1, hexp(P['seg'], 0.5 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 6 > x1: continue
        out.append(pth(f'M{t + 1:.2f},{y + 4:.2f} L{t + 2.5:.2f},{y:.2f} L{t + 6:.2f},{y:.2f} L{t + 4.5:.2f},{y + 4:.2f} Z', fill=P['seg'], op=0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """visor HUD tabs: a rounded box with clipped corners in shield blue; close warns red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = TRACK if kind == 'close' else P['seg']
    if hov: col = mix(col, WHITE, 0.3)
    w, h, c = 9, 7.5, 3
    d = (f'M{cx - w + c:.2f},{cy - h:.2f} L{cx + w:.2f},{cy - h:.2f} L{cx + w:.2f},{cy + h - c:.2f} '
         f'L{cx + w - c:.2f},{cy + h:.2f} L{cx - w:.2f},{cy + h:.2f} L{cx - w:.2f},{cy - h + c:.2f} Z')
    out = [pth(d, fill=col, op=op * (0.35 if (hov or prs) else 0.16)), pth(d, stroke=col, sw=1.3, sop=op)]
    out.append(glyph(kind, cx, cy, 2.2, col if not P['dark'] else mix(col, WHITE, 0.4), op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """the far side of the ring: a faint arc rising across the top of popups"""
    if n != 'top' or w_ < 40: return []
    return [pth(f'M{x:.2f},{y + 10:.2f} Q{x + w_ / 2:.2f},{y - 4:.2f} {x + w_:.2f},{y + 10:.2f}', stroke=P['seg'], sw=1.2, sop=0.45)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(P['seg'], 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(SHIELD, 0.16), extra=pill_extra(side, hexp(P['seg']), 3, 1))
    return None

S = dict(name='Ringfall', slug='ringfall', default='skyline', aliases='light=skyline dark=orbit', variants=V,
         widget=('org.kde.ringfall.tracker', 'Tracker', '120,100,460,420'),
         font=('Rajdhani', 600, 15, 'rajdhani', 'Rajdhani-SemiBold.ttf'),
         wm_font='Rajdhani,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A ring world curving into the sky, olive armour, a segmented blue shield and a cyan visor HUD.',
         deco_desc='A sky-pale title band over a segmented blue shield meter; visor HUD buttons with clipped corners',
         lnf_desc='A soldier stranded on a ring-shaped world: shield cells, a motion tracker and a visor HUD.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='ringfall', sub='shields recharging', style='bar', letter=8, weight='Font.DemiBold', size=70),
         icon_cols=[SHIELD, ARMOUR, VISOR, TRACK])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
