"""Redstring — a long-running detective-mystery anime mood: a small detective agency above a café, a corkboard of clues
joined with red string, magnifying glasses, train timetables, locked rooms, alibis that don't add up, and a reveal at the
end of every episode. Light 'Agency' by default (cream case paper, navy and string red), dark 'Stakeout' (a night street,
lamplight amber and red)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
STRING, NAVY, CORK, PAPERR, LAMP = (210, 40, 46), (30, 50, 100), (190, 150, 100), (248, 242, 226), (250, 190, 90)

AGENCY = variant('Redstring', 'agency', 'Agency (light)', False,
    win=(244, 240, 228), view=(252, 250, 242), surf=(230, 224, 206), text=(26, 34, 60), muted=(106, 110, 126),
    accent=STRING, selbg=(30, 50, 100), link=(40, 80, 160), visited=(120, 60, 110), pos=(60, 130, 70), neu=(200, 140, 30), neg=STRING,
    line=(228, 222, 206), solid='#f0ebdc', title_on=(26, 34, 60), title_off=(160, 160, 160), shadow=(30, 40, 70), band=(240, 234, 218), pin=NAVY)
STAKE = variant('Redstring', 'stakeout', 'Stakeout (dark)', True,
    win=(20, 24, 36), view=(11, 13, 22), surf=(31, 36, 52), text=(234, 236, 244), muted=(140, 146, 166),
    accent=LAMP, selbg=(120, 34, 40), link=(150, 190, 240), visited=(210, 170, 210), pos=(150, 210, 150), neu=LAMP, neg=(240, 90, 90),
    line=(0, 0, 0), solid='#14182a', title_on=(240, 240, 248), title_off=(98, 104, 126), shadow=(0, 0, 0), band=(26, 30, 46), pin=LAMP)
V = (AGENCY, STAKE)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a length of red string zig-zagging along the foot of the band between push-pins, one pin every 24 px"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 5
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} L{b + 12:.2f},{yb - 4:.2f} L{b + 24:.2f},{yb:.2f}', stroke=STRING, sw=1, sop=0.95 * a))
        out.append(circ(b + 12, yb - 4, 2, P['pin'], a))
        out.append(circ(b + 11.4, yb - 4.6, 0.6, WHITE, 0.7 * a))
    return out

def btn(P, kind, st, bw, bh):
    """big round push-pin heads with a shine; close is string red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = STRING if kind == 'close' else P['pin']
    if hov: col = mix(col, WHITE, 0.3)
    return (circ(cx + 1, cy + 1.2, 7.4, (0, 0, 0), op * 0.25) + circ(cx, cy, 7.4, col, op) + circ(cx, cy, 5, mix(col, WHITE, 0.15), op)
            + circ(cx - 2.6, cy - 2.6, 1.6, WHITE, op * 0.7) + glyph(kind, cx, cy, 1.8, WHITE, op, 1.4))

def pop_ex(P, n, x, y, w_, h_):
    return [pth(f'M{x + w_ - 16:.2f},{y + 12:.2f} L{x + w_ - 10:.2f},{y + 8:.2f}', stroke=STRING, sw=1, sop=0.9), circ(x + w_ - 10, y + 8, 2.4, P['pin'], 0.95)] if n == 'topright' else []

S = dict(name='Redstring', slug='redstring', default='agency', aliases='light=agency dark=stakeout', variants=V,
         widget=('org.kde.redstring.corkboard', 'Corkboard', '120,100,460,440'),
         font=('Kode Mono', 500, 13, 'kodemono', 'KodeMono[ROND,wdth,wght].ttf'),
         wm_font='Kode Mono,10,-1,5,500,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A small detective agency above a café: a corkboard of clues joined with red string, a magnifying glass and a locked room.',
         deco_desc='A case-paper title band with red string zig-zagging along its foot between push-pins; push-pin buttons, the close one red',
         lnf_desc='A long-running detective-mystery mood: case files, red string on a corkboard, a magnifying glass and the reveal.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=3, title_size=13),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(STRING, 2, 0.95), ('pin', 1, 0.8)]),
         task=focus_task(STRING, 'pin', r=3), pop_r=3, panel_r=3,
         splash=dict(title='REDSTRING', sub='every alibi has a crack in it', style='bar', letter=6, weight='Font.Medium', size=54),
         icon_cols=[STRING, NAVY, CORK, PAPERR])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
