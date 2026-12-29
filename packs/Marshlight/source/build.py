"""Marshlight — an 1861 coming-of-age novel: a blacksmith's boy on the cold Kent marshes, fog off the estuary, a convict
in irons among the gravestones, a decaying house where every clock was stopped at the moment a bride was jilted and the
wedding feast left to rot under cobwebs, then gaslit London and great expectations. Light 'Fogmarsh' by default (fog
grey-green and iron), dark 'Stoppedclocks' (yellowed lace, cobweb and candle in a shuttered room)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
FOGM, IRONM, LACE, CANDLEM, MOULD = (176, 184, 176), (60, 62, 64), (226, 214, 180), (240, 200, 120), (140, 150, 110)

FOGV = variant('Marshlight', 'fogmarsh', 'Fogmarsh (light)', False,
    win=(224, 228, 222), view=(238, 240, 236), surf=(208, 214, 206), text=(30, 34, 32), muted=(104, 110, 104),
    accent=(80, 96, 80), selbg=(60, 66, 60), link=(60, 80, 100), visited=(110, 70, 80), pos=(80, 110, 70), neu=(170, 130, 50), neg=(160, 60, 50),
    line=(206, 212, 204), solid='#dce0da', title_on=(30, 34, 32), title_off=(148, 154, 146), shadow=(20, 30, 20), band=(216, 222, 214), web=(140, 146, 140))
STOP = variant('Marshlight', 'stoppedclocks', 'Stoppedclocks (dark)', True,
    win=(34, 30, 24), view=(22, 19, 15), surf=(46, 41, 33), text=(236, 226, 200), muted=(156, 144, 116),
    accent=CANDLEM, selbg=(90, 74, 44), link=(220, 206, 170), visited=(210, 180, 170), pos=(170, 190, 130), neu=CANDLEM, neg=(220, 110, 80),
    line=(0, 0, 0), solid='#1e1b16', title_on=(240, 230, 206), title_off=(110, 100, 80), shadow=(0, 0, 0), band=(40, 35, 28), web=(200, 190, 160))
V = (FOGV, STOP)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """cobweb threads sagging along the foot of the band from pin to pin, a bead of dew hanging in each"""
    nn, x0, x1, bases = cells(n, bx0, bw)
    a = 1 if active else 0.35
    yb = by0 + TT - 8
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} Q{b + 12:.2f},{yb + 7:.2f} {b + 24:.2f},{yb:.2f}', stroke=P['web'], sw=0.6, sop=0.8 * a))
        out.append(pth(f'M{b:.2f},{yb + 2:.2f} Q{b + 12:.2f},{yb + 5:.2f} {b + 24:.2f},{yb + 2:.2f}', stroke=P['web'], sw=0.4, sop=0.5 * a))
        out.append(pth(f'M{b + 8:.2f},{yb + 3:.2f} L{b + 9:.2f},{yb + 5:.2f} M{b + 16:.2f},{yb + 3:.2f} L{b + 15:.2f},{yb + 5:.2f}', stroke=P['web'], sw=0.4, sop=0.6 * a))
        out.append(circ(b + 12, yb + 4.4, 0.9, P['web'], a))
    return out

def btn(P, kind, st, bw, bh):
    """round iron rivets gone dull with age; close is a lump of red sealing wax"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = (150, 40, 34) if kind == 'close' else IRONM
    if hov: col = mix(col, WHITE, 0.3)
    return (circ(cx + 0.6, cy + 0.8, 7.6, (0, 0, 0), op * 0.25) + circ(cx, cy, 7.4, col, op) + circ(cx - 1.6, cy - 2, 3, mix(col, WHITE, 0.25), op * 0.5)
            + glyph(kind, cx, cy, 2, (226, 220, 206), op, 1.3))

def pop_ex(P, n, x, y, w_, h_):
    if n != 'topright': return []
    cx, cy = x + w_ - 4, y + 4
    return [pth(' '.join(f'M{cx:.2f},{cy:.2f} L{cx - 12 * math.cos(k * math.pi / 8):.2f},{cy + 12 * math.sin(k * math.pi / 8):.2f}' for k in range(5)), stroke=P['web'], sw=0.5, sop=0.7),
            pth(f'M{cx - 5:.2f},{cy:.2f} A5,5 0 0,0 {cx:.2f},{cy + 5:.2f} M{cx - 9:.2f},{cy:.2f} A9,9 0 0,0 {cx:.2f},{cy + 9:.2f}', stroke=P['web'], sw=0.5, sop=0.6)]

S = dict(name='Marshlight', slug='marshlight', default='fogmarsh', aliases='light=fogmarsh dark=stoppedclocks', variants=V,
         widget=('org.kde.marshlight.banquet', 'Banquet', '120,100,460,440'),
         font=('Libre Caslon Display', 400, 16, 'librecaslondisplay', 'LibreCaslonDisplay-Regular.ttf'),
         wm_font='Libre Caslon Display,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Fog off the Kent marshes, a convict among gravestones and a shuttered room where every clock was stopped.',
         deco_desc='A fog-grey title band with cobweb threads sagging along its foot, a bead of dew in each; dull iron-rivet buttons',
         lnf_desc='An 1861 coming-of-age novel: marsh fog, iron, and a decaying room of stopped clocks and cobwebs.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=2, title_size=17),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([('web', 1, 0.8), (IRONM, 1, 0.7)]),
         task=focus_task('web', CANDLEM, r=2), pop_r=2, panel_r=2,
         splash=dict(title='Marshlight', sub='fog coming in off the river', style='bar', letter=3, weight='Font.Normal', size=70),
         icon_cols=[FOGM, IRONM, LACE, CANDLEM])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
