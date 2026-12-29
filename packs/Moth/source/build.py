"""Moth — a grieving young woman crossing a flooded, overgrown city in endless rain, with a guitar on her back and a
tattoo of a moth on a fern climbing her arm: wet slate and moss, fine black ink linework, pale wing dust and one hard
streak of red. Dark 'Rain' by default, light 'Fern' (pale sage and paper)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SLATEM, MOSS, INKM, WING, REDM, WOOD = (60, 70, 70), (100, 130, 90), (24, 26, 26), (220, 214, 196), (170, 30, 30), (150, 100, 60)

RAIN = variant('Moth', 'rain', 'Rain (dark)', True,
    win=(26, 30, 30), view=(16, 19, 19), surf=(38, 44, 44), text=(220, 224, 218), muted=(132, 142, 136),
    accent=(150, 180, 130), selbg=(60, 80, 60), link=(160, 200, 190), visited=(210, 160, 150), pos=(140, 190, 120), neu=(210, 180, 100), neg=(220, 70, 60),
    line=(0, 0, 0), solid='#1c2222', title_on=(228, 232, 226), title_off=(104, 112, 108), shadow=(0, 0, 0), band=(32, 38, 38), fern=MOSS)
FERN = variant('Moth', 'fern', 'Fern (light)', False,
    win=(228, 232, 222), view=(240, 242, 236), surf=(214, 220, 206), text=INKM, muted=(100, 108, 100),
    accent=(70, 100, 60), selbg=(70, 96, 64), link=(50, 90, 90), visited=(130, 60, 50), pos=(60, 110, 50), neu=(160, 120, 40), neg=REDM,
    line=(176, 184, 170), solid='#9aa88e', title_on=INKM, title_off=(150, 156, 146), shadow=(20, 30, 20), band=(220, 226, 214), fern=(70, 100, 60))
V = (RAIN, FERN)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a fern frond in fine linework along the foot: a stem with a pair of leaflets every 6 px"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 4
    out = [band_rect(n, bx0, by0, bw, y, 0.8, hexp(P['fern'], 0.9 * a))]
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 5 > x1: continue
        out.append(pth(f'M{t:.2f},{y:.2f} Q{t + 2:.2f},{y - 3.6:.2f} {t + 5:.2f},{y - 3:.2f} M{t:.2f},{y + 0.8:.2f} Q{t + 2:.2f},{y + 3.6:.2f} {t + 5:.2f},{y + 3:.2f}',
                       stroke=P['fern'], sw=0.8, sop=0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """guitar picks in worn wood; the close pick is red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = REDM if kind == 'close' else (WOOD if P['dark'] else (120, 86, 56))
    if hov: col = mix(col, WHITE, 0.25)
    pick = f'M{cx - 7.6:.2f},{cy - 5:.2f} Q{cx:.2f},{cy - 10:.2f} {cx + 7.6:.2f},{cy - 5:.2f} Q{cx + 6:.2f},{cy + 3:.2f} {cx:.2f},{cy + 8.6:.2f} Q{cx - 6:.2f},{cy + 3:.2f} {cx - 7.6:.2f},{cy - 5:.2f} Z'
    out = [pth(pick, fill=col, op=op), pth(f'M{cx - 4:.2f},{cy - 5:.2f} Q{cx:.2f},{cy - 7:.2f} {cx + 3:.2f},{cy - 5.6:.2f}', stroke=WHITE, sw=0.8, sop=op * 0.4)]
    out.append(glyph(kind, cx, cy - 1, 1.9, (240, 236, 224), op, 1.4))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a small inked moth in the top-right corner of popups"""
    if n != 'topright': return []
    cx, cy = x + w_ - 16, y + 12
    return [pth(f'M{cx:.2f},{cy:.2f} Q{cx - 9:.2f},{cy - 8:.2f} {cx - 10:.2f},{cy + 1:.2f} Q{cx - 6:.2f},{cy + 5:.2f} {cx:.2f},{cy:.2f} Q{cx + 6:.2f},{cy + 5:.2f} {cx + 10:.2f},{cy + 1:.2f} Q{cx + 9:.2f},{cy - 8:.2f} {cx:.2f},{cy:.2f}',
                stroke=P['text'], sw=0.8, sop=0.7), rect(cx - 0.6, cy - 3, 1.2, 7, hexp(P['text'], 0.7))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 1, hexp(P['fern'], 0.9))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(MOSS, 0.16), extra=pill_extra(side, hexp(REDM), 2, 1))
    return None

S = dict(name='Moth', slug='moth', default='rain', aliases='dark=rain light=fern', variants=V,
         widget=('org.kde.moth.tattoo', 'Tattoo', '120,100,460,440'),
         font=('Work Sans', 300, 14, 'worksans', 'WorkSans[wght].ttf'),
         wm_font='Work Sans,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Wet slate and moss, fine black ink linework, pale wing dust and one hard streak of red.',
         deco_desc='A slate title band over a fern frond in fine linework; worn wooden guitar-pick buttons, the close one red',
         lnf_desc='A flooded, overgrown city in endless rain, a guitar, and a tattoo of a moth on a fern.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=15),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='moth', sub='keep moving', style='bar', letter=18, weight='Font.Light', size=64),
         icon_cols=[MOSS, WING, REDM, SLATEM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
