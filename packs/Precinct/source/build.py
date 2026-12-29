"""Precinct — a ruined harbour city and a detective who wakes up remembering nothing, with a head full of arguing voices:
thick expressionist oil paint, teal and ochre, the smudged violet of a hangover, and four colours for the parts of the
mind — cold intellect blue, moody psyche violet, raw physique red and quick motorics yellow.
Light 'Harbour' by default, dark 'Hangover'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
INT_, PSY, PHY, MOT, TEALP, OCHRE = (70, 160, 200), (120, 90, 180), (200, 70, 80), (220, 180, 60), (60, 120, 120), (200, 150, 80)
SKILLS = [INT_, PSY, PHY, MOT]

HARB = variant('Precinct', 'harbour', 'Harbour (light)', False,
    win=(232, 226, 210), view=(242, 238, 226), surf=(218, 210, 190), text=(36, 32, 30), muted=(112, 104, 94),
    accent=(170, 60, 60), selbg=(60, 110, 110), link=(40, 100, 130), visited=(110, 70, 140), pos=(70, 120, 70), neu=(180, 130, 40), neg=(180, 50, 50),
    line=(190, 180, 160), solid='#7c9a90', title_on=(36, 32, 30), title_off=(156, 148, 136), shadow=(40, 30, 20), band=(224, 216, 198))
HANG = variant('Precinct', 'hangover', 'Hangover (dark)', True,
    win=(30, 26, 36), view=(20, 17, 24), surf=(44, 38, 52), text=(232, 222, 214), muted=(150, 138, 150),
    accent=MOT, selbg=(80, 60, 110), link=(130, 190, 220), visited=(220, 150, 170), pos=(140, 190, 120), neu=MOT, neg=(230, 100, 100),
    line=(0, 0, 0), solid='#241e2c', title_on=(240, 228, 216), title_off=(116, 104, 118), shadow=(0, 0, 0), band=(40, 34, 48))
V = (HARB, HANG)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """thick daubs of oil paint along the foot, one per 6 px, cycling through the four colours of the mind"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    y = by0 + TT - 5
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 6) * 6 + origin
    out = []
    for t in range(int(k0), int(x1) + 6, 6):
        if t < x0 or t + 6 > x1: continue
        i = int(round((t - origin) / 6)) % 4
        j = int(round((t - origin) / 6)) % 3
        out.append(pth(f'M{t:.2f},{y + 0.5 + j * 0.4:.2f} Q{t + 3:.2f},{y - 2.6 + j * 0.6:.2f} {t + 6.4:.2f},{y + 0.2:.2f} L{t + 6:.2f},{y + 3.6:.2f} Q{t + 3:.2f},{y + 4.6 - j * 0.4:.2f} {t + 0.3:.2f},{y + 3.2:.2f} Z',
                       fill=SKILLS[i], op=0.9 * a))
    return out

def btn(P, kind, st, bw, bh):
    """blobs of wet paint: intellect blue minimises, motorics yellow maximises, physique red closes"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = {'minimize': INT_, 'maximize': MOT, 'restore': MOT}.get(kind, PHY)
    if hov: col = mix(col, WHITE, 0.25)
    blob = (f'M{cx - 7.6:.2f},{cy - 1:.2f} Q{cx - 8:.2f},{cy - 8:.2f} {cx:.2f},{cy - 7.8:.2f} Q{cx + 8.6:.2f},{cy - 7:.2f} {cx + 7.8:.2f},{cy + 1:.2f} '
            f'Q{cx + 7:.2f},{cy + 8.4:.2f} {cx - 0.6:.2f},{cy + 7.6:.2f} Q{cx - 7.2:.2f},{cy + 7:.2f} {cx - 7.6:.2f},{cy - 1:.2f} Z')
    out = [pth(blob, fill=col, op=op), pth(f'M{cx - 4:.2f},{cy - 4:.2f} Q{cx:.2f},{cy - 6:.2f} {cx + 3:.2f},{cy - 4.6:.2f}', stroke=WHITE, sw=1.2, sop=op * 0.6)]
    out.append(glyph(kind, cx, cy, 2.0, (30, 26, 24), op, 1.6))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a smear of violet paint along the top-left of popups"""
    if n != 'topleft': return []
    return [pth(f'M{x + 6:.2f},{y + 6:.2f} Q{x + 18:.2f},{y + 3:.2f} {x + 34:.2f},{y + 6:.2f} L{x + 32:.2f},{y + 9:.2f} Q{x + 18:.2f},{y + 7:.2f} {x + 7:.2f},{y + 10:.2f} Z', fill=PSY, op=0.7)]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        w = (w_ - i0 - i1) / 4
        return [rect(x + i0 + k * w, y + 1, w, 3, hexp(SKILLS[k], 0.9)) for k in range(4)]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=3, fill=hexp(OCHRE, 0.2), extra=pill_extra(side, hexp(PHY), 3, 2))
    return None

S = dict(name='Precinct', slug='precinct', default='harbour', aliases='light=harbour dark=hangover', variants=V,
         widget=('org.kde.precinct.thought', 'Thought', '120,100,480,440'),
         font=('Libre Baskerville', 400, 13, 'librebaskerville', 'LibreBaskerville[wght].ttf'),
         wm_font='Libre Baskerville,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Thick expressionist oil paint, teal and ochre, and four colours for the parts of the mind.',
         deco_desc='A paper title band over thick daubs of oil paint in four colours; wet paint-blob buttons',
         lnf_desc='A ruined harbour city, an amnesiac detective and a head full of arguing voices, in thick oil paint.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=14),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='precinct', sub='you wake up', style='dots', letter=4, weight='Font.Normal', size=60),
         icon_cols=[INT_, PSY, PHY, MOT])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
