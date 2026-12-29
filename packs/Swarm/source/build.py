"""Swarm — a three-way war at the edge of the galaxy between rugged human colonists, a ravenous insectoid swarm and an
ancient psionic race: riveted gunmetal command consoles with green readouts, purple organic creep, and gold and blue
crystal. Dark 'Console' by default (gunmetal and green), light 'Psionic' (ivory, gold and blue crystal)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GUN, LCDG, CREEP, CREEP_L, PGOLD, PBLUE, MINERAL, GAS = (66, 74, 80), (90, 230, 110), (90, 40, 100), (150, 70, 160), (220, 180, 80), (70, 150, 240), (110, 190, 250), (80, 210, 120)

CON = variant('Swarm', 'console', 'Console (dark)', True,
    win=(20, 24, 26), view=(10, 13, 14), surf=(32, 38, 40), text=(214, 230, 218), muted=(126, 148, 134),
    accent=LCDG, selbg=(40, 90, 50), link=(120, 200, 240), visited=(200, 140, 220), pos=LCDG, neu=(240, 200, 80), neg=(240, 80, 60),
    line=(0, 0, 0), solid='#161c1e', title_on=(214, 240, 220), title_off=(96, 112, 104), shadow=(0, 0, 0), band=(34, 40, 44), led=LCDG, plate=GUN)
PSI = variant('Swarm', 'psionic', 'Psionic (light)', False,
    win=(236, 232, 220), view=(246, 244, 236), surf=(224, 218, 200), text=(30, 34, 50), muted=(110, 110, 120),
    accent=(30, 100, 200), selbg=(40, 100, 190), link=(30, 90, 190), visited=(130, 60, 150), pos=(60, 130, 70), neu=(180, 130, 20), neg=(190, 50, 40),
    line=(196, 186, 160), solid='#c8b278', title_on=(30, 34, 50), title_off=(160, 156, 146), shadow=(40, 30, 10), band=(230, 222, 200), led=PBLUE, plate=PGOLD)
V = (CON, PSI)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a console bezel along the foot: a bevelled plate with a notch and a status LED every 24 px, and a tendril of creep
    curling over it"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 6
    out = [band_rect(n, bx0, by0, bw, y, 5, hexp(P['plate'], 0.9 * a)), band_rect(n, bx0, by0, bw, y, 1, hexp(mix(P['plate'], WHITE, 0.4), 0.7 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        if base + 4 >= x0 and base + 7 <= x1: out.append(rect(base + 4, y + 2, 3, 2, hexp(P['led'], a)))
        if base + 16 >= x0 and base + 18 <= x1: out.append(rect(base + 16, y + 1, 2, 4, hexp((0, 0, 0), 0.35 * a)))
    return out

def btn(P, kind, st, bw, bh):
    """command-card buttons: bevelled square keys with a lit glyph; close is lit swarm purple"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    lit = CREEP_L if kind == 'close' else P['led']
    if hov: lit = mix(lit, WHITE, 0.3)
    base = (24, 28, 30) if P['dark'] else (60, 64, 80)
    out = [rect(cx - 9, cy - 9, 18, 18, hexp(P['plate'], op)), rect(cx - 7.6, cy - 7.6, 15.2, 15.2, hexp(base, op)),
           rect(cx - 9, cy - 9, 18, 1.2, hexp(WHITE, op * 0.35)), rect(cx - 9, cy + 7.8, 18, 1.2, hexp((0, 0, 0), op * 0.4))]
    if hov or prs: out.append(rect(cx - 7.6, cy - 7.6, 15.2, 15.2, hexp(lit, op * 0.2)))
    out.append(glyph(kind, cx, cy, 2.2, lit, op, 1.7))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a creep tendril curling in at the bottom-left corner of popups"""
    if n != 'bottomleft': return []
    return [pth(f'M{x + 2:.2f},{y + h_ - 22:.2f} Q{x + 8:.2f},{y + h_ - 8:.2f} {x + 24:.2f},{y + h_ - 4:.2f}', stroke=CREEP_L, sw=2.4, sop=0.7),
            circ(x + 10, y + h_ - 10, 2.6, CREEP_L, 0.6)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 4 if n == 'topleft' else 0; i1 = 4 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 3, hexp(P['plate'], 0.95)), rect(x + i0, y + 4, w_ - i0 - i1, 1, hexp(P['led'], 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 6, 6), r=1, fill=hexp(P['led'], 0.14), extra=pill_extra(side, hexp(P['led']), 3, 0))
    return None

S = dict(name='Swarm', slug='swarm', default='console', aliases='dark=console light=psionic', variants=V,
         widget=('org.kde.swarm.console', 'Console', '120,100,480,420'),
         font=('Jura', 600, 14, 'jura', 'Jura[wght].ttf'),
         wm_font='Jura,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Riveted gunmetal consoles with green readouts, purple organic creep, and gold and blue crystal.',
         deco_desc='A gunmetal title band over a bevelled console strip with status LEDs every 24 px; bevelled command-card keys',
         lnf_desc='A three-way war at the edge of the galaxy: command consoles, creeping swarm and psionic crystal.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='swarm', sub='the hive stirs', style='bar', letter=12, weight='Font.DemiBold', size=66),
         icon_cols=[LCDG, CREEP_L, PGOLD, MINERAL])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
