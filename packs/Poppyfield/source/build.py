"""Poppyfield — a 1993 novel of love and the Great War, kept to its quiet heart: a hot summer in a French river town before
everything, a red-curtained room, letters carried in a breast pocket, larks singing high over the fields, canaries kept to
test the air, and poppies coming back across the same ground years later. Light 'Summer' by default (meadow green and
poppy red), dark 'Lastlight' (the field at dusk)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
POPPY, MEADOW, WHEATP, SKYP, LARK = (210, 40, 36), (110, 140, 80), (220, 196, 130), (176, 200, 216), (120, 100, 80)

SUMP = variant('Poppyfield', 'summer', 'Summer (light)', False,
    win=(240, 238, 226), view=(248, 247, 238), surf=(226, 226, 208), text=(36, 40, 30), muted=(110, 114, 96),
    accent=POPPY, selbg=(110, 40, 36), link=(60, 90, 120), visited=(110, 60, 80), pos=(80, 120, 60), neu=(180, 140, 40), neg=(180, 40, 36),
    line=(220, 220, 204), solid='#e6e6d4', title_on=(36, 40, 30), title_off=(156, 158, 140), shadow=(30, 40, 20), band=(232, 236, 218), stem=MEADOW)
LAST = variant('Poppyfield', 'lastlight', 'Lastlight (dark)', True,
    win=(32, 30, 28), view=(20, 19, 18), surf=(44, 42, 39), text=(236, 230, 218), muted=(150, 142, 128),
    accent=(230, 80, 66), selbg=(110, 40, 34), link=(210, 200, 180), visited=(210, 170, 170), pos=(160, 190, 130), neu=(220, 190, 110), neg=(240, 90, 80),
    line=(0, 0, 0), solid='#1e1d1b', title_on=(240, 234, 222), title_off=(104, 98, 90), shadow=(0, 0, 0), band=(38, 36, 33), stem=(90, 110, 70))
V = (SUMP, LAST)

def poppy(cx, cy, r, op):
    return (circ(cx - r * 0.45, cy, r * 0.7, POPPY, op) + circ(cx + r * 0.45, cy, r * 0.7, POPPY, op) + circ(cx, cy - r * 0.35, r * 0.7, mix(POPPY, WHITE, 0.1), op)
            + circ(cx, cy, r * 0.28, (20, 16, 16), op))

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """grass along the foot of the band with a red poppy nodding on a thin stem every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = []
    for b in bases:
        for dx in (2, 5, 9, 15, 19, 22): out.append(pth(f'M{b + dx:.2f},{yb:.2f} L{b + dx + 0.6:.2f},{yb - 4:.2f}', stroke=P['stem'], sw=0.8, sop=0.8 * a))
        out.append(pth(f'M{b + 12:.2f},{yb:.2f} Q{b + 11:.2f},{yb - 5:.2f} {b + 12.6:.2f},{yb - 9:.2f}', stroke=P['stem'], sw=0.8, sop=a))
        out.append(poppy(b + 12.6, yb - 10.4, 2.8, a))
    return out

def btn(P, kind, st, bw, bh):
    """poppy heads: four soft red petals round a dark centre; minimise and maximise are paler field poppies"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = POPPY if kind == 'close' else (WHEATP if kind == 'minimize' else (226, 120, 100))
    if hov: col = mix(col, WHITE, 0.25)
    pet = ''.join(circ(cx + 3.6 * math.cos(k * math.pi / 2 + 0.4), cy + 3.6 * math.sin(k * math.pi / 2 + 0.4), 4.4, col, op) for k in range(4))
    return pet + circ(cx, cy, 2.8, (24, 20, 20), op) + glyph(kind, cx, cy, 1.2, (240, 236, 226), op, 1)

def pop_ex(P, n, x, y, w_, h_):
    return [poppy(x + w_ - 10, y + 9, 3.4, 0.9)] if n == 'topright' else []

S = dict(name='Poppyfield', slug='poppyfield', default='summer', aliases='light=summer dark=lastlight', variants=V,
         widget=('org.kde.poppyfield.meadow', 'Meadow', '120,100,460,440'),
         font=('Arapey', 400, 16, 'arapey', 'Arapey-Regular.ttf'),
         wm_font='Arapey,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A hot summer in a French river town, letters carried in a breast pocket, larks over the fields and poppies returning.',
         deco_desc='A meadow-pale title band with grass along its foot and a red poppy nodding on a thin stem every 24 px; poppy-head buttons',
         lnf_desc='A novel of love and the Great War, kept to its quiet heart: meadow green, poppy red and larks over the fields.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=4, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('stem', 2, 0.9), (POPPY, 1, 0.85)]),
         task=focus_task('stem', POPPY, r=4), pop_r=4, panel_r=4,
         splash=dict(title='Poppyfield', sub='larks high over the fields', style='dots', letter=3, weight='Font.Normal', size=72),
         icon_cols=[POPPY, MEADOW, WHEATP, SKYP])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
