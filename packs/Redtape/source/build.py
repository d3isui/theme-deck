"""Redtape — a 1961 satirical war novel set on a small Mediterranean island air base: endless forms, rules that loop
back on themselves, a mess officer trading everything with everyone, a mail clerk forging letters, a bombardier who just
wants to be grounded, and bright Italian sun on olive drab. Light 'Dispatch' by default (manila folders, rubber-stamp red),
dark 'Briefing' (olive drab in the briefing hut)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
STAMP, MANILA, OLIVER, SKYR, TAPE = (200, 40, 40), (226, 206, 150), (90, 90, 56), (120, 180, 220), (210, 50, 50)

DISP = variant('Redtape', 'dispatch', 'Dispatch (light)', False,
    win=(240, 230, 204), view=(248, 242, 224), surf=(228, 214, 180), text=(40, 34, 24), muted=(120, 106, 80),
    accent=STAMP, selbg=(120, 50, 40), link=(50, 80, 120), visited=(110, 60, 80), pos=(80, 110, 60), neu=(180, 130, 30), neg=STAMP,
    line=(224, 210, 176), solid='#ecdcb4', title_on=(40, 34, 24), title_off=(168, 152, 120), shadow=(60, 40, 20), band=(234, 216, 168), tape=TAPE)
BRIEF = variant('Redtape', 'briefing', 'Briefing (dark)', True,
    win=(34, 34, 24), view=(22, 22, 15), surf=(46, 46, 33), text=(232, 228, 206), muted=(150, 146, 116),
    accent=(230, 90, 70), selbg=(110, 40, 34), link=(200, 200, 160), visited=(200, 170, 160), pos=(160, 190, 120), neu=(220, 190, 100), neg=(240, 90, 70),
    line=(0, 0, 0), solid='#222218', title_on=(236, 232, 210), title_off=(104, 102, 82), shadow=(0, 0, 0), band=(40, 40, 28), tape=(200, 60, 50))
V = (DISP, BRIEF)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a length of red tape running along the foot of the band and looping back on itself every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 4
    out = [band_rect(n, bx0, by0, bw, yb, 1.6, hexp(P['tape'], 0.9 * a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        out.append(pth(f'M{b + 6:.2f},{yb + 0.8:.2f} C{b + 6:.2f},{yb - 10:.2f} {b + 18:.2f},{yb - 10:.2f} {b + 18:.2f},{yb + 0.8:.2f} C{b + 18:.2f},{yb - 6:.2f} {b + 10:.2f},{yb - 6:.2f} {b + 12:.2f},{yb + 0.8:.2f}', stroke=P['tape'], sw=1.2, sop=0.85 * a))
    return out

def btn(P, kind, st, bw, bh):
    """round rubber-stamp impressions in red ink, a double ring with a mark; close is solid red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = STAMP if not hov else (230, 70, 60)
    if kind == 'close':
        return circ(cx, cy, 8, col, op) + circ(cx, cy, 6, None, op, stroke=MANILA, sw=0.6, sop=op) + glyph(kind, cx, cy, 2, MANILA, op, 1.4)
    return (circ(cx, cy, 7.8, None, op, stroke=col, sw=1.4, sop=op) + circ(cx, cy, 5.6, None, op, stroke=col, sw=0.6, sop=op)
            + glyph(kind, cx, cy, 2, col, op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 12, y + 10, 4.4, None, 0.8, stroke=STAMP, sw=1, sop=0.8)] if n == 'topright' else []

S = dict(name='Redtape', slug='redtape', default='dispatch', aliases='light=dispatch dark=briefing', variants=V,
         widget=('org.kde.redtape.forms', 'Forms', '120,100,460,440'),
         font=('Wallpoet', 400, 13, 'wallpoet', 'Wallpoet-Regular.ttf'),
         wm_font='Wallpoet,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Endless forms on a sunny island air base, rules that loop back on themselves and red rubber stamps on manila.',
         deco_desc='A manila title band with red tape running along its foot and looping back on itself; rubber-stamp buttons',
         lnf_desc='A 1961 satire of war and paperwork: manila folders, red stamps, olive drab and rules that go in circles.',
         geo=dict(title_edge=(5, 12), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('tape', 2, 0.9), (OLIVER, 1, 0.8)]),
         task=focus_task('tape', 'tape', r=2), pop_r=2, panel_r=2,
         splash=dict(title='REDTAPE', sub='please fill this in to request the form', style='bar', letter=6, weight='Font.Normal', size=56),
         icon_cols=[STAMP, MANILA, OLIVER, SKYR])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
