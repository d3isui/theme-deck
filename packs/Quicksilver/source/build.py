"""Quicksilver — an early-90s sci-fi chase sequel: a machine of liquid chrome that pours, splits and flows back together,
a hulking protector in shades on a motorbike, a red machine-vision overlay scanning everything, a storm-drain truck chase
and a steel mill glowing with molten metal at the end. Light 'Chrome' by default (mirror silver and steel blue), dark
'Foundry' (black iron and molten orange)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SILV, STEELQ, MOLTEN, HUDR, IRON = (206, 212, 220), (80, 100, 130), (255, 130, 30), (230, 30, 30), (30, 30, 34)

CHROME = variant('Quicksilver', 'chrome', 'Chrome (light)', False,
    win=(222, 226, 232), view=(238, 240, 244), surf=(204, 210, 218), text=(22, 28, 38), muted=(96, 106, 122),
    accent=STEELQ, selbg=(60, 76, 100), link=(50, 90, 150), visited=(110, 70, 110), pos=(60, 120, 90), neu=(180, 130, 30), neg=HUDR,
    line=(196, 202, 212), solid='#d6dae2', title_on=(22, 28, 38), title_off=(140, 148, 162), shadow=(20, 30, 50), band=(216, 222, 230), drop=(150, 160, 176))
FOUND = variant('Quicksilver', 'foundry', 'Foundry (dark)', True,
    win=(22, 20, 20), view=(12, 11, 11), surf=(34, 31, 30), text=(240, 228, 216), muted=(150, 136, 126),
    accent=MOLTEN, selbg=(120, 50, 16), link=(255, 180, 110), visited=(220, 160, 180), pos=(160, 200, 150), neu=(250, 200, 90), neg=(255, 80, 60),
    line=(0, 0, 0), solid='#141212', title_on=(250, 236, 222), title_off=(110, 98, 90), shadow=(0, 0, 0), band=(26, 24, 24), drop=MOLTEN)
V = (CHROME, FOUND)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """liquid metal pooling along the foot of the band: a thin bright line with drops beading up and merging into it"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 2
    out = [band_rect(n, bx0, by0, bw, yb, 2, hexp(P['drop'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(pth(f'M{b + 4:.2f},{yb:.2f} Q{b + 7:.2f},{yb - 5:.2f} {b + 10:.2f},{yb:.2f} Z', fill=P['drop'], op=a))
        out.append(circ(b + 7, yb - 5.4, 1.4, P['drop'], a))
        out.append(circ(b + 17, yb - 2.4, 2.4, P['drop'], a))
        out.append(circ(b + 16.4, yb - 3.2, 0.7, WHITE, 0.7 * a))
    return out

def btn(P, kind, st, bw, bh):
    """mirror-chrome beads with a bright highlight; close glows machine-vision red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    if kind == 'close':
        body = HUDR if not hov else (255, 90, 80)
        return (circ(cx, cy, 9.4, HUDR, op * 0.25) + circ(cx, cy, 7.4, body, op) + circ(cx - 2.2, cy - 2.6, 2, WHITE, op * 0.6) + glyph(kind, cx, cy, 2, WHITE, op, 1.4))
    hi = mix(SILV, WHITE, 0.5) if hov else SILV
    return (circ(cx, cy, 7.6, (60, 66, 78), op) + circ(cx, cy - 0.8, 6.8, hi, op) + pth(f'M{cx - 6:.2f},{cy + 1:.2f} Q{cx:.2f},{cy + 4:.2f} {cx + 6:.2f},{cy + 1:.2f}', stroke=(100, 110, 126), sw=1.2, sop=op * 0.7)
            + circ(cx - 2.4, cy - 3, 1.6, WHITE, op * 0.9) + glyph(kind, cx, cy, 2, (40, 46, 58), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topleft': return []
    return [rect(x + 8, y + 6, 10, 1, hexp(HUDR, 0.8)), rect(x + 8, y + 6, 1, 8, hexp(HUDR, 0.8))]

S = dict(name='Quicksilver', slug='quicksilver', default='chrome', aliases='light=chrome dark=foundry', variants=V,
         widget=('org.kde.quicksilver.pour', 'Pour', '120,100,460,440'),
         font=('Goldman', 700, 14, 'goldman', 'Goldman-Bold.ttf'),
         wm_font='Goldman,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Liquid chrome that pours and flows back together, a red machine-vision overlay and a steel mill of molten metal.',
         deco_desc='A silver title band with liquid metal pooling along its foot and drops beading up into it; chrome-bead buttons',
         lnf_desc='An early-90s sci-fi chase: liquid chrome, red machine vision and a steel mill glowing molten.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=6, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('drop', 2, 0.95)]),
         task=focus_task('drop', HUDR, r=6), pop_r=6, panel_r=6,
         splash=dict(title='QUICKSILVER', sub='it always pulls itself back together', style='blocks', letter=6, weight='Font.Bold', size=58),
         icon_cols=[SILV, STEELQ, MOLTEN, HUDR])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
