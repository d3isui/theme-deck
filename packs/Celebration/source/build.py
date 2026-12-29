"""Celebration — a 2015 jazz-funk-rap epic with a black-and-white sleeve of a crowd celebrating outdoors, bottles raised and
cash fanned out, grins and bare chests, in sharp grainy monochrome; live horns, upright bass, spoken word and a long poem
read out a line at a time. Dark 'Monochrome' by default (grainy black and white), light 'Newsprint' (pale grey print)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
SILC, GREYC, BRASSC, VINYL, SPARK = (230, 230, 226), (130, 130, 128), (200, 170, 90), (20, 20, 20), (250, 250, 246)

MONO = variant('Celebration', 'monochrome', 'Monochrome (dark)', True,
    win=(22, 22, 22), view=(12, 12, 12), surf=(34, 34, 34), text=(236, 236, 232), muted=(140, 140, 136),
    accent=(220, 220, 216), selbg=(80, 80, 80), link=(210, 210, 206), visited=(180, 176, 180), pos=(180, 200, 180), neu=BRASSC, neg=(220, 110, 100),
    line=(0, 0, 0), solid='#161616', title_on=(240, 240, 236), title_off=(96, 96, 94), shadow=(0, 0, 0), band=(18, 18, 18), crowd=(70, 70, 68))
NEWS = variant('Celebration', 'newsprint', 'Newsprint (light)', False,
    win=(226, 226, 222), view=(240, 240, 236), surf=(210, 210, 206), text=(18, 18, 18), muted=(100, 100, 96),
    accent=(40, 40, 40), selbg=(50, 50, 50), link=(50, 50, 70), visited=(90, 70, 80), pos=(70, 100, 70), neu=(150, 120, 50), neg=(160, 50, 50),
    line=(206, 206, 202), solid='#dededa', title_on=(18, 18, 18), title_off=(146, 146, 142), shadow=(20, 20, 20), band=(218, 218, 214), crowd=(150, 150, 146))
V = (MONO, NEWS)

ARMS = ((3, 9, -1), (8, 12, 1), (13, 10, 0), (18, 13, -1), (22, 9, 1))
def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a crowd in silhouette along the foot of the band, heads and raised arms, five to every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT
    out = [band_rect(n, bx0, by0, bw, yb - 3, 3, hexp(P['crowd'], a))] if nn in ('topleft', 'top', 'topright') else []
    for b in bases:
        for dx, h, lean in ARMS:
            out.append(circ(b + dx, yb - 4.4, 1.7, P['crowd'], a))
            out.append(pth(f'M{b + dx + 1:.2f},{yb - 4:.2f} L{b + dx + 1.6 + lean:.2f},{yb - h:.2f}', stroke=P['crowd'], sw=0.9, sop=a))
    return out

def btn(P, kind, st, bw, bh):
    """little vinyl records with a pale label; close has a brass label"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    lab = BRASSC if kind == 'close' else (SILC if not hov else (255, 255, 255))
    return (circ(cx, cy, 8.2, VINYL, op) + circ(cx, cy, 6.6, None, op, stroke=(60, 60, 60), sw=0.5, sop=op) + circ(cx, cy, 5.2, None, op, stroke=(60, 60, 60), sw=0.5, sop=op)
            + circ(cx, cy, 3.6, lab, op) + glyph(kind, cx, cy, 1.4, VINYL, op, 1.1))

def pop_ex(P, n, x, y, w_, h_):
    return [circ(x + w_ - 10, y + 10, 4.6, VINYL, 0.9), circ(x + w_ - 10, y + 10, 1.6, SILC, 0.9)] if n == 'topright' else []

S = dict(name='Celebration', slug='celebration', default='monochrome', aliases='dark=monochrome light=newsprint', variants=V,
         widget=('org.kde.celebration.records', 'Records', '120,100,460,440'),
         font=('Onest', 700, 14, 'onest', 'Onest[wght].ttf'),
         wm_font='Onest,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A grainy black-and-white crowd celebrating outdoors, bottles raised, and live horns, upright bass and spoken word.',
         deco_desc='A black title band with a crowd in silhouette along its foot, heads and raised arms; little vinyl-record buttons',
         lnf_desc='A 2015 jazz-funk-rap epic: a grainy black-and-white crowd celebrating, horns, bass and spoken word.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=0, title_size=14),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('crowd', 2, 0.95), (BRASSC, 1, 0.7)]),
         task=focus_task('crowd', BRASSC, r=0), pop_r=0, panel_r=0,
         splash=dict(title='CELEBRATION', sub='everybody out on the lawn', style='bar', letter=6, weight='Font.Bold', size=54),
         icon_cols=[SILC, GREYC, BRASSC, VINYL])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
