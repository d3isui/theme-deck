"""Promqueen — a 1994 alt-rock record of fury and grief behind a beauty-pageant sleeve: a rhinestone tiara, a bouquet of
red roses, a satin sash, mascara running, flashbulbs, and loud-quiet-loud guitars tearing the sweetness open. Light
'Corsage' by default (pale pink, rose and gold), dark 'Afterparty' (smudged black, hot pink and rhinestone)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *
from kmovie import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
ROSEP, BLUSHP, TIARA, MASCARA, RHINE = (190, 30, 60), (246, 200, 210), (214, 180, 90), (30, 24, 30), (230, 236, 250)

CORS = variant('Promqueen', 'corsage', 'Corsage (light)', False,
    win=(250, 240, 242), view=(255, 250, 251), surf=(240, 224, 228), text=(44, 22, 32), muted=(130, 100, 112),
    accent=ROSEP, selbg=(150, 40, 70), link=(110, 60, 140), visited=(140, 60, 110), pos=(70, 130, 80), neu=(200, 140, 40), neg=ROSEP,
    line=(238, 222, 226), solid='#f8eaee', title_on=(44, 22, 32), title_off=(176, 152, 160), shadow=(80, 30, 50), band=(250, 232, 238), gem=(230, 120, 160))
AFTER = variant('Promqueen', 'afterparty', 'Afterparty (dark)', True,
    win=(28, 20, 26), view=(16, 11, 15), surf=(42, 30, 38), text=(248, 230, 238), muted=(170, 136, 152),
    accent=(250, 90, 150), selbg=(120, 30, 70), link=(240, 170, 210), visited=(220, 170, 220), pos=(160, 210, 160), neu=TIARA, neg=(250, 80, 100),
    line=(0, 0, 0), solid='#1a1218', title_on=(252, 236, 244), title_off=(110, 84, 98), shadow=(0, 0, 0), band=(36, 25, 33), gem=(250, 110, 170))
V = (CORS, AFTER)

def gem(cx, cy, r, col, op):
    return (pth(f'M{cx:.2f},{cy - r:.2f} L{cx + r * 0.8:.2f},{cy - r * 0.2:.2f} L{cx:.2f},{cy + r:.2f} L{cx - r * 0.8:.2f},{cy - r * 0.2:.2f} Z', fill=col, op=op)
            + pth(f'M{cx - r * 0.8:.2f},{cy - r * 0.2:.2f} L{cx + r * 0.8:.2f},{cy - r * 0.2:.2f} M{cx:.2f},{cy - r:.2f} L{cx:.2f},{cy + r:.2f}', stroke=WHITE, sw=0.4, sop=op * 0.6))

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """a tiara band along the foot of the band: a gold line rising to small points, a rhinestone at the tip of each"""
    nn, x0, x1, bases = cells(n, bx0, bw, 12)
    a = 1 if active else 0.35
    yb = by0 + TT - 3
    out = []
    for b in bases:
        out.append(pth(f'M{b:.2f},{yb:.2f} L{b + 4:.2f},{yb - 2:.2f} L{b + 6:.2f},{yb - 7:.2f} L{b + 8:.2f},{yb - 2:.2f} L{b + 12:.2f},{yb:.2f}', stroke=TIARA, sw=0.9, sop=a))
        out.append(gem(b + 6, yb - 8.6, 1.8, P['gem'], a))
    return out

def btn(P, kind, st, bw, bh):
    """faceted rhinestones in a gold collet; the close stone is rose red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    col = ROSEP if kind == 'close' else (P['gem'] if kind == 'minimize' else RHINE)
    if hov: col = mix(col, WHITE, 0.3)
    return circ(cx, cy, 8.2, TIARA, op) + gem(cx, cy, 6.6, col, op) + glyph(kind, cx, cy + 0.4, 1.6, MASCARA, op, 1.2)

def pop_ex(P, n, x, y, w_, h_):
    return [gem(x + w_ - 10, y + 10, 3.6, P['gem'], 0.9)] if n == 'topright' else []

S = dict(name='Promqueen', slug='promqueen', default='corsage', aliases='light=corsage dark=afterparty', variants=V,
         widget=('org.kde.promqueen.tiara', 'Tiara', '120,100,460,440'),
         font=('Courgette', 400, 15, 'courgette', 'Courgette-Regular.ttf'),
         wm_font='Courgette,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='A beauty-pageant sleeve torn open: a rhinestone tiara, red roses, a satin sash, flashbulbs and mascara running.',
         deco_desc='A blush-pink title band with a gold tiara line along its foot and a rhinestone at every point; rhinestone buttons',
         lnf_desc='A 1994 alt-rock record of fury and grief behind a pageant sleeve: tiara, roses and running mascara.',
         geo=dict(title_edge=(5, 13), edges=(14, 22), bw=22, spacing=4, rtop=8, title_size=15),
         band=std_band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=top_rule([(TIARA, 1, 0.95), ('gem', 2, 0.9)]),
         task=focus_task('gem', TIARA, r=8), pop_r=8, panel_r=8,
         splash=dict(title='Promqueen', sub='flashbulbs, then the guitars', style='dots', letter=2, weight='Font.Normal', size=70),
         icon_cols=[ROSEP, BLUSHP, TIARA, MASCARA])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
