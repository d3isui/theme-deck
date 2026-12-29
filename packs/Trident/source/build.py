"""Trident — the charcoal cartridge console with the three-handled pad: charcoal and smoke grey, chunky bevelled plastic,
and four bold block colours, red, green, blue and yellow, the yellow of its little arrow keys everywhere. Dark 'Charcoal'
by default, light 'Ice' (the translucent ice-blue edition) on a deep blue desktop."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kconsole import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
RED, GREEN, BLUE, YELLOW = (225, 38, 28), (0, 154, 68), (11, 78, 162), (255, 194, 14)

CHARCOAL = variant('Trident', 'charcoal', 'Charcoal (dark)', True,
    win=(38, 38, 42), view=(26, 26, 29), surf=(52, 52, 57), text=(236, 236, 240), muted=(156, 156, 164),
    accent=YELLOW, selbg=BLUE, link=(90, 150, 240), visited=(230, 140, 220), pos=(60, 190, 110), neu=YELLOW, neg=(240, 80, 70),
    line=(10, 10, 12), solid='#202024', title_on=(240, 240, 244), title_off=(120, 120, 128), shadow=(0, 0, 0),
    band=(48, 48, 53), hi=(84, 84, 92), lo=(18, 18, 20), red=(240, 80, 70), green=(60, 190, 110), blue=(90, 150, 240))
ICE = variant('Trident', 'ice', 'Ice (light)', False,
    win=(214, 234, 242), view=(232, 244, 249), surf=(196, 222, 234), text=(16, 40, 60), muted=(80, 110, 130),
    accent=BLUE, selbg=BLUE, link=BLUE, visited=(120, 40, 150), pos=(0, 130, 60), neu=(170, 120, 0), neg=(200, 40, 30),
    line=(110, 150, 170), solid='#0b4ea2', title_on=(14, 40, 62), title_off=(110, 140, 160), shadow=(10, 40, 80),
    band=(184, 220, 236), hi=(240, 250, 255), lo=(140, 184, 206))
V = (CHARCOAL, ICE)

def band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def title_ex(P, n, active, bx0, by0, bw, bh, TT):
    """chunky bevelled plastic: a light top edge, a dark lip and a yellow line along the foot"""
    nn, mx, x0, x1 = span(n, bx0, bw, 10)
    if nn not in ('topleft', 'top', 'topright'): return []
    a = 1 if active else 0.45
    return [band_rect(n, bx0, by0, bw, by0 + 1, 2, hexp(P['hi'], 0.9 * a)), band_rect(n, bx0, by0, bw, by0 + TT - 5, 3, hexp(YELLOW, a)),
            band_rect(n, bx0, by0, bw, by0 + TT - 2, 2, hexp(P['lo'], a))]

def btn(P, kind, st, bw, bh):
    """chunky round keys with a thick side: red to close, blue to maximise, green to minimise"""
    hov, prs, dim, op = bstate(st)
    cx, cy = bw / 2, bh / 2 - 3
    col = {'close': RED, 'maximize': BLUE, 'restore': BLUE, 'minimize': GREEN}.get(kind, YELLOW)
    if hov: col = mix(col, WHITE, 0.2)
    dy = 1.6 if prs else 0
    return ''.join([circ(cx, cy + 3, 7.4, mix(col, (0, 0, 0), 0.5), op), rect(cx - 7.4, cy + dy, 14.8, 3 - dy, hexp(mix(col, (0, 0, 0), 0.5), op)),
                    circ(cx, cy + dy, 7.4, col, op), circ(cx - 2, cy - 2.4 + dy, 2.2, WHITE, op * 0.35),
                    glyph(kind, cx, cy + dy, 2.6, WHITE, op, 1.9)])

def pop_ex(P, n, x, y, w_, h_):
    """popups stand on a chunky lip: a yellow line and a darker edge along their foot"""
    if n not in ('bottom', 'bottomleft', 'bottomright'): return []
    i0 = 12 if n == 'bottomleft' else 0; i1 = 12 if n == 'bottomright' else 0
    return [rect(x + i0, y + h_ - 10, w_ - i0 - i1, 3, hexp(YELLOW)), rect(x + i0, y + h_ - 7, w_ - i0 - i1, 2, hexp(P['lo'], 0.8))]

def panel_ex(P, n, x, y, w_, h_):
    if n in ('top', 'topleft', 'topright'):
        i0 = 12 if n == 'topleft' else 0; i1 = 12 if n == 'topright' else 0
        return [rect(x + i0, y + 1.5, w_ - i0 - i1, 2, hexp(YELLOW, 0.95))]
    return []

def task(P, name, side):
    if name == 'focus':
        return dict(borders=task_borders(side, 10, 10), r=8, fill=hexp(YELLOW, 0.16 if P['dark'] else 0.3),
                    extra=pill_extra(side, hexp(YELLOW if P['dark'] else BLUE), 4, 4))
    return None

S = dict(name='Trident', slug='trident', default='charcoal', aliases='dark=charcoal light=ice', variants=V,
         widget=('org.kde.trident.blocks', 'Blocks', '120,100,440,400'),
         font=('Rammetto One', 400, 13, 'rammettoone', 'RammettoOne-Regular.ttf'),
         wm_font='Rammetto One,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1',
         style_desc='Charcoal and chunky bevelled plastic with four bold block colours.',
         deco_desc='A charcoal title band with a bevelled edge and a yellow lip; chunky red, blue and green keys',
         lnf_desc='The charcoal console with the three-handled pad: chunky plastic in red, green, blue and yellow.',
         geo=dict(title_edge=(4, 11), edges=(16, 24), bw=22, spacing=5, rtop=10, title_size=13),
         band=band, title_ex=title_ex, btn=btn, pop_ex=pop_ex, panel_ex=panel_ex, task=task, pop_r=10, panel_r=12,
         splash=dict(title='trident', sub='', style='blocks', letter=2, weight='Font.Normal', size=66),
         icon_cols=[RED, GREEN, BLUE, YELLOW])
globals().update(build(HERE, ROOT, S))
print('built', ROOT)
