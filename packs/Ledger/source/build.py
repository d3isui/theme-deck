"""Ledger — an outlaw gang's last years, told through one rider's leather-bound journal: cream laid paper, pencil and
ink sketches, a red title card, saddle leather, and three cores (health, stamina and a steady eye) kept beside the map.
Light 'Journal' by default, dark 'Lantern' (the same pages read by lamplight in camp)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PAPER, PENCIL, INK, CARD, LEATHER, LAMP = (238, 230, 210), (110, 104, 96), (34, 30, 28), (168, 26, 22), (100, 64, 40), (236, 176, 90)

JOURNAL = variant('Ledger', 'journal', 'Journal (light)', False,
    win=PAPER, view=(246, 240, 224), surf=(226, 216, 192), text=INK, muted=(118, 110, 98),
    accent=CARD, selbg=(80, 70, 62), link=(60, 70, 90), visited=(120, 60, 50), pos=(70, 100, 50), neu=(160, 120, 40), neg=CARD,
    line=(180, 170, 150), solid='#a8202a', title_on=INK, title_off=(160, 150, 134), shadow=(60, 40, 20), band=(232, 222, 200), pen=PENCIL)
LANTERN = variant('Ledger', 'lantern', 'Lantern (dark)', True,
    win=(30, 24, 20), view=(20, 16, 13), surf=(44, 35, 29), text=(236, 222, 196), muted=(160, 140, 116),
    accent=LAMP, selbg=(120, 40, 30), link=(220, 190, 140), visited=(220, 140, 120), pos=(160, 180, 110), neu=LAMP, neg=(220, 70, 60),
    line=(8, 6, 4), solid='#241c16', title_on=(244, 226, 190), title_off=(120, 104, 88), shadow=(0, 0, 0), band=(40, 32, 26), pen=(170, 150, 124))
V = (JOURNAL, LANTERN)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a hand-ruled pencil line along the foot: a slightly wavering stroke with a short hatch every 24 px, as in a margin"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.4
    y = by0 + TT - 4
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // 24) * 24 + origin
    out = []
    for base in range(int(k0), int(x1) + 24, 24):
        l, r = max(x0, base), min(x1, base + 24)
        if r - l < 1: continue
        def yy(x): return y + 0.5 * math.sin((x - origin) / 24 * 2 * math.pi)
        out.append(pth(f'M{l:.2f},{yy(l):.2f} Q{(l + r) / 2:.2f},{yy((l + r) / 2) + 0.6:.2f} {r:.2f},{yy(r):.2f}', stroke=P['pen'], sw=1.1, sop=0.8 * a))
        hx_ = base + 8
        if x0 <= hx_ and hx_ + 4 <= x1:
            for j in range(3):
                out.append(pth(f'M{hx_ + j * 2:.2f},{y - 4:.2f} L{hx_ + j * 2 + 2:.2f},{y - 1.5:.2f}', stroke=P['pen'], sw=0.8, sop=0.6 * a))
    return out

def btn(P, kind, st, bw, bh):
    """pencil-drawn circles round inked marks; close is circled twice in red ink"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = CARD if kind == 'close' else P['pen']
    if hov: col = mix(col, (0, 0, 0) if not P['dark'] else WHITE, 0.3)
    out = []
    if hov or prs: out.append(circ(cx, cy, 8.4, col, op * 0.15))
    out.append(pth(f'M{cx + 7.6:.2f},{cy - 1:.2f} C{cx + 8:.2f},{cy + 7:.2f} {cx - 8:.2f},{cy + 8:.2f} {cx - 7.8:.2f},{cy:.2f} '
                   f'C{cx - 7.6:.2f},{cy - 8:.2f} {cx + 6:.2f},{cy - 8.4:.2f} {cx + 8.2:.2f},{cy + 1.4:.2f}', stroke=col, sw=1.3, sop=op))
    if kind == 'close':
        out.append(pth(f'M{cx + 6.6:.2f},{cy - 3:.2f} C{cx + 7.4:.2f},{cy + 6:.2f} {cx - 6.6:.2f},{cy + 7.4:.2f} {cx - 7:.2f},{cy - 1:.2f}', stroke=col, sw=0.8, sop=op * 0.7))
    out.append(glyph(kind, cx, cy, 2.2, INK if not P['dark'] else (236, 222, 196), op, 1.5))
    return ''.join(out)

def pop_ex(P, n, x, y, w_, h_):
    """a red title-card stripe across the top-left of popups"""
    if n != 'topleft': return []
    return [rect(x + 8, y + 3, 40, 3, hexp(CARD, 0.9))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 6 if n == 'topleft' else 0; i1 = 6 if n == 'topright' else 0
        return [rect(x + i0, y + 1, w_ - i0 - i1, 2, hexp(LEATHER if not P['dark'] else LAMP, 0.8))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 8, 8), r=2, fill=hexp(CARD, 0.12), extra=pill_extra(side, hexp(CARD if not P['dark'] else LAMP), 2, 1))
    return None

S = dict(name='Ledger', slug='ledger', default='journal', aliases='light=journal dark=lantern', variants=V,
         widget=('org.kde.ledger.journal', 'Journal', '120,100,460,440'),
         font=('Linden Hill', 400, 15, 'lindenhill', 'LindenHill-Regular.ttf'),
         wm_font='Linden Hill,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Laid paper, pencil sketches, a red title card, saddle leather and lamplight.',
         deco_desc='A paper title band over a hand-ruled pencil line with margin hatching; pencil-circled buttons, the close circled in red ink',
         lnf_desc='An outlaw rider\'s journal: laid paper, pencil sketches, red title cards and saddle leather.',
         geo=dict(title_edge=(5, 12), edges=(16, 24), bw=22, spacing=4, rtop=2, title_size=16),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=2, panel_r=2,
         splash=dict(title='ledger', sub='another day on the trail', style='dots', letter=4, weight='Font.Normal', size=72),
         icon_cols=[CARD, LEATHER, PENCIL, LAMP])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
