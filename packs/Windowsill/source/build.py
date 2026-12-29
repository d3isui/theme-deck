"""Windowsill — a 1971 singer-songwriter album recorded in a warm Laurel Canyon living room: a woman sitting barefoot on a
window seat in soft afternoon light, a tabby cat at her feet, a hand-stitched tapestry on her knee, an upright piano,
macramé, potted ferns and denim. Light 'Afternoon' by default (warm cream, rust and olive), dark 'Lamplight' (the same
room in the evening)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
RUST, OLIVEW, MUSTW, DENIM, OAKW = (180, 90, 50), (120, 120, 60), (210, 160, 60), (80, 100, 140), (150, 110, 70)

AFT = variant('Windowsill', 'afternoon', 'Afternoon (light)', False,
    win=(246, 238, 222), view=(252, 248, 238), surf=(236, 224, 202), text=(52, 36, 24), muted=(128, 108, 88),
    accent=RUST, selbg=(130, 70, 40), link=(70, 90, 130), visited=(120, 70, 90), pos=(90, 120, 50), neu=(200, 140, 40), neg=(180, 60, 40),
    line=(232, 220, 198), solid='#f2e6d0', title_on=(52, 36, 24), title_off=(172, 156, 134), shadow=(80, 50, 20), band=(244, 232, 210))
LAMP = variant('Windowsill', 'lamplight', 'Lamplight (dark)', True,
    win=(38, 28, 22), view=(24, 18, 14), surf=(52, 40, 32), text=(244, 232, 214), muted=(170, 146, 120),
    accent=MUSTW, selbg=(110, 70, 40), link=(220, 200, 160), visited=(210, 170, 170), pos=(170, 190, 120), neu=MUSTW, neg=(230, 110, 80),
    line=(0, 0, 0), solid='#241a14', title_on=(248, 236, 218), title_off=(120, 100, 84), shadow=(0, 0, 0), band=(46, 34, 27))
V = (AFT, LAMP)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a woven tapestry band along the foot of the band: a rust zigzag over an olive one, between two mustard threads"""
    nn, x0, x1, bases = cells(n, bx0, bw, 8)
    a = 1 if active else 0.35
    yb = by0 + TT - 3
    out = []
    if nn in ('topleft', 'top', 'topright'):
        out += [band_rect(n, bx0, by0, bw, yb - 9, 0.8, hexp(MUSTW, 0.9 * a)), band_rect(n, bx0, by0, bw, yb, 0.8, hexp(MUSTW, 0.9 * a))]
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb - 3:.2f} L{b + 4:.2f},{yb - 7:.2f} L{b + 8:.2f},{yb - 3:.2f}', stroke=RUST, sw=1.4, sop=a))
        out.append(pth(f'M{b:.2f},{yb - 1.4:.2f} L{b + 4:.2f},{yb - 5:.2f} L{b + 8:.2f},{yb - 1.4:.2f}', stroke=OLIVEW, sw=1, sop=0.8 * a))
    return out

def btn(P, kind, st, bw, bh):
    """macramé rings: a wooden hoop wrapped in knotted cord; close is wrapped in rust"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    cord = RUST if kind == 'close' else ((230, 214, 186) if not P['dark'] else (200, 180, 150))
    if hov: cord = mix(cord, WHITE, 0.3)
    knots = ''.join(circ(cx + 6.4 * math.cos(k * math.pi / 5), cy + 6.4 * math.sin(k * math.pi / 5), 1.3, cord, op) for k in range(10))
    return circ(cx, cy, 6.4, None, op, stroke=OAKW, sw=2.4, sop=op) + knots + glyph(kind, cx, cy, 1.8, P['text'], op, 1.3)

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    return [pth(f'M{x + w_ - 18 + k * 4:.2f},{y + 4:.2f} L{x + w_ - 18 + k * 4:.2f},{y + 14:.2f}', stroke=(RUST, OLIVEW, MUSTW)[k], sw=1.6, sop=0.9) for k in range(3)]

S = dict(name='Windowsill', slug='windowsill', default='afternoon', aliases='light=afternoon dark=lamplight', variants=V,
         widget=('org.kde.windowsill.sill', 'Sill', '120,100,460,440'),
         font=('Delius', 400, 14, 'delius', 'Delius-Regular.ttf'),
         wm_font='Delius,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A warm canyon living room in afternoon light: a window seat, a tabby cat, a hand-stitched tapestry and potted ferns.',
         deco_desc='A warm cream title band with a woven tapestry zigzag in rust and olive along its foot; macramé-ring buttons',
         lnf_desc='A 1971 singer-songwriter album from a warm living room: window light, a tabby cat and a tapestry.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(RUST, 2, 0.9), (OLIVEW, 1, 0.8), (MUSTW, 1, 0.8)]),
         task=focus_task(RUST, MUSTW, r=8), pop_r=8, panel_r=8,
         splash=dict(title='windowsill', sub='the afternoon light comes through', style='dots', letter=2, weight='Font.Normal', size=62),
         icon_cols=[RUST, OLIVEW, MUSTW, DENIM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
