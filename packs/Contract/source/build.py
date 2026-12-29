"""Contract — a monster hunter's life on the road: contracts nailed to a village notice board, aged parchment and iron
ink, a silver blade and a steel one, a blood-red vitality bar in a silver frame and the cold moonlight of a haunted
crossroads. Light 'Notice' (parchment) by default, dark 'Moonlit'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
BLOOD, BLOOD_D, SILVER, IRON, PARCH = (168, 34, 30), (96, 16, 14), (196, 200, 208), (70, 66, 62), (232, 220, 196)

NOTICE = variant('Contract', 'notice', 'Notice (light)', False,
    win=PARCH, view=(242, 234, 214), surf=(216, 202, 174), text=(44, 32, 24), muted=(120, 100, 80),
    accent=BLOOD, selbg=BLOOD, link=(110, 40, 30), visited=(90, 80, 40), pos=(70, 110, 50), neu=(160, 110, 30), neg=(170, 40, 30),
    line=(120, 96, 70), solid='#4a3626', title_on=(46, 32, 22), title_off=(150, 132, 110), shadow=(40, 24, 10), band=(222, 208, 180),
    frame=(120, 110, 100))
MOONLIT = variant('Contract', 'moonlit', 'Moonlit (dark)', True,
    win=(24, 24, 26), view=(14, 14, 16), surf=(38, 38, 42), text=(228, 226, 220), muted=(150, 146, 140),
    accent=(196, 44, 40), selbg=(130, 26, 26), link=SILVER, visited=(210, 160, 140), pos=(130, 180, 110), neu=(220, 180, 90), neg=(230, 80, 70),
    line=(0, 0, 0), solid='#16181c', title_on=(230, 228, 222), title_off=(112, 110, 106), shadow=(0, 0, 0), band=(30, 30, 33), frame=SILVER)
V = (NOTICE, MOONLIT)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """the vitality bar along the foot: blood red in a fine silver frame"""
    nn, mx, x0, x1 = span(n, bx0, bw, 1)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.35
    return [band_rect(n, bx0, by0, bw, by0 + TT - 7, 1, hexp(P['frame'], 0.9 * a)),
            band_rect(n, bx0, by0, bw, by0 + TT - 6, 3, hexp(BLOOD, a)), band_rect(n, bx0, by0, bw, by0 + TT - 6, 1, hexp(mix(BLOOD, WHITE, 0.3), 0.7 * a)),
            band_rect(n, bx0, by0, bw, by0 + TT - 3, 1, hexp(P['frame'], 0.9 * a))]

def btn(P, kind, st, bw, bh):
    """struck silver medallions with an iron mark; the close one is enamelled blood red"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 2
    face = BLOOD if kind == 'close' else SILVER
    if hov: face = mix(face, WHITE, 0.25)
    mark = WHITE if kind == 'close' else IRON
    return ''.join([circ(cx, cy, 8.0, (60, 58, 56), op), circ(cx, cy, 7.0, face, op), circ(cx, cy, 5.2, None, 1, stroke=mix(face, (0, 0, 0), 0.25), sw=0.8, sop=op),
                    glyph(kind, cx, cy, 2.4, mark, op, 1.7)])

def nail(x, y):
    return [circ(x, y, 3.2, (40, 36, 34)), circ(x - 0.8, y - 0.8, 1.4, (150, 146, 140))]

def pop_ex(P, n, x, y, w_, h_):
    """popups are notices nailed up at their top corners"""
    if n == 'topleft': return nail(x + 11, y + 11)
    if n == 'topright': return nail(x + w_ - 11, y + 11)
    return []

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 8 if n == 'topleft' else 0; i1 = 8 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 1, hexp(P['frame'], 0.8)), rect(x + i0, y + 2.5, w_ - i0 - i1, 1.6, hexp(BLOOD, 0.85))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(BLOOD, 0.14 if P['dark'] else 0.12), extra=pill_extra(side, hexp(BLOOD), 3, 4))
    return None

S = dict(name='Contract', slug='contract', default='notice', aliases='light=notice dark=moonlit', variants=V,
         widget=('org.kde.contract.board', 'Board', '120,100,460,440'),
         font=('Almendra', 700, 16, 'almendra', 'Almendra-Bold.ttf'),
         wm_font='Almendra,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Parchment notices, iron nails, silver and steel, and a blood-red vitality bar.',
         deco_desc='A parchment (or charcoal) title band over a blood-red vitality bar in a fine silver frame; silver medallion buttons',
         lnf_desc='A monster hunter\'s life on the road: parchment contracts, silver, steel and blood red.',
         geo=dict(title_edge=(5, 11), edges=(16, 24), bw=22, spacing=4, rtop=3, title_size=17),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=3, panel_r=3,
         splash=dict(title='contract', sub='coin on delivery', style='bar', letter=3, weight='Font.Bold', size=74),
         icon_cols=[BLOOD, SILVER, IRON, (220, 180, 90)])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
