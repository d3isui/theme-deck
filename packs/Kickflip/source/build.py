"""Kickflip — a late-nineties skate video come to life: poured concrete parks and empty pools, grip tape, sticker-bombed
everything in hot punk colours, a combo counter that keeps climbing and a special meter that catches fire.
Light 'Concrete' by default (sun-bleached grey park), dark 'Nightsession' (sodium-lit parking garage)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GRIP, HOTPINK, LIME, SKYK, FLAME, SODIUM = (34, 34, 36), (240, 60, 140), (170, 230, 40), (60, 170, 240), (250, 120, 20), (240, 170, 70)
STICKERS = [HOTPINK, LIME, SKYK, FLAME, (250, 230, 60)]

CONC = variant('Kickflip', 'concrete', 'Concrete (light)', False,
    win=(214, 214, 210), view=(232, 232, 228), surf=(198, 198, 194), text=(22, 22, 24), muted=(96, 96, 100),
    accent=HOTPINK, selbg=(40, 40, 44), link=(30, 110, 200), visited=(160, 50, 140), pos=(80, 150, 30), neu=(210, 150, 0), neg=(220, 40, 60),
    line=(160, 160, 156), solid='#a8a8a2', title_on=(22, 22, 24), title_off=(146, 146, 142), shadow=(10, 10, 10), band=(204, 204, 200))
NIGHT = variant('Kickflip', 'nightsession', 'Nightsession (dark)', True,
    win=(24, 22, 20), view=(14, 13, 12), surf=(36, 34, 32), text=(236, 230, 220), muted=(146, 136, 124),
    accent=LIME, selbg=(90, 30, 70), link=(120, 200, 250), visited=(240, 130, 200), pos=LIME, neu=SODIUM, neg=(240, 70, 90),
    line=(0, 0, 0), solid='#1c1a18', title_on=(244, 236, 222), title_off=(116, 108, 98), shadow=(0, 0, 0), band=(32, 30, 28))
V = (CONC, NIGHT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of black grip tape along the foot, sticker-bombed: a tilted sticker of a different colour every 12 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 6
    out = [band_rect(n, bx0, by0, bw, y, 6, hexp(GRIP, a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 12) * 12 + origin
    for base in range(int(k0), int(x1) + 12, 12):
        if base + 2 < x0 or base + 10 > x1: continue
        i = int(round((base - origin) / 12))
        col = STICKERS[i % 5]
        tilt = (-12, 8, -4, 14, -8)[i % 5]
        cx, cy = base + 6, y + 2.6
        out.append(f'<rect x="{cx - 3.4:.2f}" y="{cy - 2:.2f}" width="6.8" height="4" rx="1" transform="rotate({tilt} {cx:.2f} {cy:.2f})" style="fill:{hx(col)};fill-opacity:{a:.2f}"/>')
    return out

def btn(P, kind, st, bw, bh):
    """die-cut stickers, slightly tilted with a white border: sky minimises, lime maximises, hot pink closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'minimize': SKYK, 'maximize': LIME, 'restore': LIME}.get(kind, HOTPINK)
    if hov: col = mix(col, WHITE, 0.25)
    tilt = {'minimize': -6, 'maximize': 5}.get(kind, -3)
    return (f'<g transform="rotate({tilt} {cx:.2f} {cy:.2f})">'
            f'<rect x="{cx - 8.6:.2f}" y="{cy - 7.6:.2f}" width="17.2" height="15.2" rx="3.4" style="fill:#ffffff;fill-opacity:{op:.2f}"/>'
            f'<rect x="{cx - 7.2:.2f}" y="{cy - 6.2:.2f}" width="14.4" height="12.4" rx="2.4" style="fill:{hx(col)};fill-opacity:{op:.2f}"/>'
            + glyph(kind, cx, cy, 2.0, GRIP, op, 1.8) + '</g>')

def pop_ex(P, n, x, y, w_, h_):
    """a peeling sticker on the top-right corner of popups"""
    if n != 'topright': return []
    return [f'<rect x="{x + w_ - 26:.2f}" y="{y + 4:.2f}" width="20" height="10" rx="2" transform="rotate(10 {x + w_ - 16:.2f} {y + 9:.2f})" style="fill:{hx(LIME)};fill-opacity:0.85"/>']

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 4, hexp(GRIP, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(HOTPINK, 0.16), extra=pill_extra(side, hexp(HOTPINK if not P['dark'] else LIME), 3, 2))
    return None

S = dict(name='Kickflip', slug='kickflip', default='concrete', aliases='light=concrete dark=nightsession', variants=V,
         widget=('org.kde.kickflip.combo', 'Combo', '120,100,480,420'),
         font=('Sedgwick Ave Display', 400, 15, 'sedgwick', 'SedgwickAveDisplay-Regular.ttf'),
         wm_font='Sedgwick Ave Display,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Poured concrete and empty pools, grip tape, sticker-bombing in hot punk colours, and fire.',
         deco_desc='A concrete title band over a strip of sticker-bombed grip tape; tilted die-cut sticker buttons',
         lnf_desc='A late-nineties skate video come to life: concrete, grip tape, stickers and a combo that keeps climbing.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='kickflip', sub='drop in', style='blocks', letter=2, weight='Font.Normal', size=76),
         icon_cols=[HOTPINK, LIME, SKYK, FLAME])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
