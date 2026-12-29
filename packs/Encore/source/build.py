"""Encore — a garage band playing its way up to sold-out arenas on plastic instruments: a scrolling note highway with
five coloured gems, a crowd meter swinging between red and green, a glowing blue overdrive, stage lights and gaffer tape.
Dark 'Arena' by default, light 'Soundcheck' (house lights up, bare stage and grey gaffer tape)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
GEMS = [(60, 200, 80), (230, 50, 50), (250, 210, 40), (50, 120, 240), (250, 140, 30)]
DRIVE, TAPE, STAGE = (90, 200, 255), (150, 150, 146), (30, 28, 32)

ARENA = variant('Encore', 'arena', 'Arena (dark)', True,
    win=(18, 16, 22), view=(10, 9, 13), surf=(30, 28, 36), text=(236, 232, 240), muted=(140, 136, 150),
    accent=DRIVE, selbg=(60, 40, 110), link=(140, 200, 255), visited=(240, 150, 220), pos=GEMS[0], neu=GEMS[2], neg=GEMS[1],
    line=(0, 0, 0), solid='#141218', title_on=(244, 240, 250), title_off=(110, 106, 120), shadow=(0, 0, 0), band=(26, 24, 30))
SOUND = variant('Encore', 'soundcheck', 'Soundcheck (light)', False,
    win=(226, 226, 222), view=(240, 240, 236), surf=(210, 210, 204), text=(24, 22, 26), muted=(104, 102, 108),
    accent=(40, 100, 210), selbg=(50, 50, 60), link=(30, 90, 200), visited=(150, 60, 140), pos=(40, 140, 60), neu=(190, 140, 10), neg=(200, 40, 40),
    line=(170, 170, 166), solid='#8e8e8a', title_on=(24, 22, 26), title_off=(150, 150, 146), shadow=(10, 10, 14), band=(216, 216, 212))
V = (ARENA, SOUND)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a strip of gaffer tape along the foot with the five note gems set into it, one every 4.8 px of each 24"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 6
    out = [band_rect(n, bx0, by0, bw, y, 6, hexp(TAPE if not P['dark'] else (46, 44, 50), 0.9 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    for base in range(int(k0), int(x1) + 24, 24):
        for i, col in enumerate(GEMS):
            gx = base + 2.4 + i * 4.8
            if gx - 1.6 < x0 or gx + 1.6 > x1: continue
            out.append(f'<ellipse cx="{gx:.2f}" cy="{y + 3:.2f}" rx="1.7" ry="1.2" style="fill:{hx(col)};fill-opacity:{a:.2f}"/>')
    return out

def btn(P, kind, st, bw, bh):
    """fret buttons: chunky coloured keys with a lighter top — blue minimises, orange maximises, red closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'minimize': GEMS[3], 'maximize': GEMS[4], 'restore': GEMS[4]}.get(kind, GEMS[1])
    if hov: col = mix(col, WHITE, 0.3)
    dy = 1.2 if prs else 0
    out = [rr(cx - 8.4, cy - 8 + 2, 16.8, 16, 4, (10, 10, 12), op * 0.7), rr(cx - 8.4, cy - 8 + dy, 16.8, 16, 4, mix(col, (0, 0, 0), 0.3), op),
           rr(cx - 7.4, cy - 7.4 + dy, 14.8, 11.6, 3.4, col, op)]
    out.append(glyph(kind, cx, cy - 1.6 + dy, 1.9, (255, 255, 255), op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a crossed strip of gaffer tape over the top-left corner of popups"""
    if n != 'topleft': return []
    return [pth(f'M{x + 2:.2f},{y + 14:.2f} L{x + 14:.2f},{y + 2:.2f} L{x + 22:.2f},{y + 2:.2f} L{x + 2:.2f},{y + 22:.2f} Z', fill=TAPE, op=0.7)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        w = (w_ - i0 - i1) / 5
        return [rect(x + i0 + k * w, y + 1, w, 2.4, hexp(GEMS[k], 0.95)) for k in range(5)]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=4, fill=hexp(DRIVE, 0.16), extra=pill_extra(side, hexp(DRIVE), 3, 2))
    return None

S = dict(name='Encore', slug='encore', default='arena', aliases='dark=arena light=soundcheck', variants=V,
         widget=('org.kde.encore.highway', 'Highway', '120,100,460,440'),
         font=('Staatliches', 400, 15, 'staatliches', 'Staatliches-Regular.ttf'),
         wm_font='Staatliches,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A scrolling note highway with five gems, a crowd meter, blue overdrive, stage lights and gaffer tape.',
         deco_desc='A dark title band over a strip of gaffer tape with the five note gems set in it; chunky fret-button keys',
         lnf_desc='A garage band playing its way to sold-out arenas: note highway, crowd meter, overdrive and stage lights.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=4, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=4, panel_r=4,
         splash=dict(title='encore', sub='one more song', style='blocks', letter=8, weight='Font.Normal', size=78),
         icon_cols=[GEMS[0], GEMS[1], GEMS[2], GEMS[3]])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
