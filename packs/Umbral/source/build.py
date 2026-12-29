"""Umbral — an imp from the realm of twilight: obsidian and slate blue-grey, glowing teal rune lines in squared
spirals, a carved iron helm, a flame-orange tuft, a single fiery eye, and black squares dissolving upward into the air.
Dark 'Shadow' and light 'Dusk'."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
OBS, SLATE, RUNE, FLAME, EYEC, IRON = (14, 16, 22), (84, 100, 114), (60, 230, 210), (244, 144, 40), (240, 84, 30), (150, 150, 140)
SHADOW = dict(key='shadow', label='Shadow (dark)', id='UmbralShadow', name='Umbral Shadow', plasma='UmbralShadow',
    win=(18, 20, 26), view=(10, 12, 16), surf=(32, 36, 44), header=(24, 28, 34), text=(226, 234, 236), muted=(140, 156, 166),
    accent=RUNE, selbg=(30, 140, 130), seltext=(255, 255, 255), link=RUNE, visited=(190, 170, 230), pos=RUNE,
    neu=FLAME, neg=(250, 90, 60), hover=(30, 140, 130), comp_bg=(226, 232, 234), comp_text=OBS, icons='breeze-dark',
    solid='#0e1016', line=(60, 70, 80))
DUSK = dict(key='dusk', label='Dusk (light)', id='UmbralDusk', name='Umbral Dusk', plasma='UmbralDusk',
    win=(222, 228, 232), view=(236, 240, 242), surf=(204, 212, 218), header=(212, 220, 226), text=OBS, muted=(80, 94, 104),
    accent=(10, 130, 120), selbg=(20, 120, 112), seltext=(255, 255, 255), link=(10, 110, 104), visited=(90, 60, 130), pos=(10, 120, 100),
    neu=(170, 100, 0), neg=(190, 50, 20), hover=(20, 120, 112), comp_bg=(18, 20, 26), comp_text=(226, 234, 236), icons='breeze',
    solid='#54646f', line=(60, 70, 80))
VARIANTS = (SHADOW, DUSK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is SHADOW:
        ansi = [((44, 50, 60), (114, 124, 134)), ((250, 100, 70), (255, 150, 126)), ((60, 230, 210), (150, 244, 232)), ((244, 170, 60), (250, 206, 140)),
                ((100, 150, 230), (160, 192, 244)), ((190, 130, 220), (220, 180, 240)), ((60, 210, 220), (150, 236, 242)), ((214, 222, 226), (255, 255, 255))]
    else:
        ansi = [((14, 16, 22), (80, 94, 104)), ((190, 50, 20), (216, 80, 50)), ((10, 120, 100), (30, 146, 126)), ((170, 100, 0), (200, 130, 20)),
                ((30, 70, 160), (56, 96, 190)), ((110, 60, 150), (140, 90, 180)), ((0, 110, 120), (20, 136, 146)), ((180, 190, 196), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

RP = 16
def runes(x, y, w_, col, a=1.0):
    """a band of glowing squared-spiral runes, one per 16 px"""
    out, k = [], x
    while k < x + w_ - 0.01:
        if k + 14 <= x + w_ + 0.01:
            d = f'M{k + 1},{y + 10} L{k + 1},{y} L{k + 13},{y} L{k + 13},{y + 10} L{k + 4},{y + 10} L{k + 4},{y + 3} L{k + 10},{y + 3} L{k + 10},{y + 7} L{k + 7},{y + 7}'
            out.append(f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a * 0.35};stroke-width:3.2;stroke-linejoin:miter"/>')
            out.append(f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.3;stroke-linejoin:miter"/>')
        k += RP
    return out
SQ = [(0, 0, 4, 1.0), (7, -6, 3, 0.8), (3, -12, 2.4, 0.6), (10, -16, 1.8, 0.45), (5, -21, 1.4, 0.3)]
def dissolve(x, y, col, a=1.0, s=1.0):
    """black squares breaking away and drifting upward"""
    return [rect(x + dx * s, y + dy * s, w_ * s, w_ * s, hexp(col, a * aa)) for dx, dy, w_, aa in SQ]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is SHADOW
    L = hexp(P['line'], 1)
    RC = RUNE if dark else (20, 150, 140)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += runes(x, y + 4, w_, RC, 0.9)
        if n == 'topleft': out += runes(x + 8, y + 4, w_ - 8, RC, 0.9)
        if n == 'topright': out += runes(x, y + 4, w_ - 8, RC, 0.9)
        if n == 'bottomright': out += dissolve(x + w_ - 18, y + h_ - 8, OBS if not dark else (0, 0, 0), 0.9)
        return out
    box = lambda r, b, m: dict(borders=(b + 2, b, b, b), C=RP, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m,
                               extra=chain(ex, lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, hexp(RC, 0.25))),
                               shadow=(20, r, 0.65 if dark else 0.26, 4, (0, 40, 40)))
    return dict(
        dialog=box(3, 20, (22, 26, 22, 22)),
        header=dict(header=dict(borders=(16, 18, 16, 3), C=RP, r=(3, 3, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(RC, 0.8))] if n.startswith('bottom') else []), margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 3, 3), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, hexp(RC, 0.8))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), r=3, fill=cls('Background', 0.96), line=L, lw=1.5, margins=(14, 4, 14, 4),
                   extra=lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, 3, 3, hexp(RC, 0.3)), shadow=(14, 3, 0.6 if dark else 0.22, 2, (0, 40, 40))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(3, 22, (26, 30, 26, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(RC), lw=1.2),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app glows with a teal rune line and an ember
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(RC, 0.16), line=hexp(RC, 0.8), lw=1.2, extra=pill_extra(side, hexp(FLAME), 3, 0, glow=[(0.35, 0, 6)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(RC, 0.1)),
            'attention': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(FLAME, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(SLATE, 0.9), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Glowing teal runes, a faint rune glow and dissolving squares.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is SHADOW
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 46, TRW=24 + 14, BH=32 + 2 + 12, rtop=3,
             shadow=(26, 0.65 if dark else 0.26, 0.14 if dark else 0.06, 4, RUNE if dark else (0, 40, 40)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        RC = RUNE if dark else (20, 150, 140)
        if nn in ('topleft', 'top', 'topright'):
            out += runes(bx0, by0 + TT - 13, bw, RC, 0.5 * a) + [rect(bx0, by0 + TT - 2, bw, 2, hexp(RC, a))]
        if nn == 'topleft':   # a fiery eye with squares breaking away
            out += [path(f'M{bx0 + 12},{by0 + 16} Q{bx0 + 22},{by0 + 6} {bx0 + 32},{by0 + 16} Q{bx0 + 22},{by0 + 24} {bx0 + 12},{by0 + 16} Z', hexp((250, 230, 140), a)),
                    f'<circle cx="{bx0 + 22}" cy="{by0 + 15.5}" r="4.6" style="fill:{hx(EYEC)};fill-opacity:{a}"/>', f'<circle cx="{bx0 + 22}" cy="{by0 + 15.5}" r="2" style="fill:{hx(OBS)};fill-opacity:{a}"/>']
            out += dissolve(bx0 + 36, by0 + 22, OBS if not dark else (200, 220, 224), a * 0.8, 1.2)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=3, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # square rune stones whose spiral lights up (ember-orange for close)
        col = FLAME if kind == 'close' else (RUNE if dark else (20, 150, 140))
        lit = hov or prs
        d = f'M{cx - 4},{cy + 3} L{cx - 4},{cy - 4} L{cx + 4},{cy - 4} L{cx + 4},{cy + 3} L{cx - 1.5},{cy + 3} L{cx - 1.5},{cy - 1.5} L{cx + 1.5},{cy - 1.5} L{cx + 1.5},{cy + 0.8}'
        out = [f'<rect x="{cx - 7.5}" y="{cy - 7.5}" width="15" height="15" rx="1.5" style="fill:{hx(SLATE if not dark else (40, 46, 54))};fill-opacity:{op}"/>',
               f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op if lit else 0.55 * op};stroke-width:1.5"/>']
        if lit: out.insert(0, f'<rect x="{cx - 10}" y="{cy - 10}" width="20" height="20" rx="3" style="fill:{hx(col)};fill-opacity:0.25"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (58, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A fiery eye and dissolving squares by the title over a rune band; rune-stone buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.umbral.{P['key']}.desktop", P['name'], 'Obsidian and slate, glowing teal runes, a fiery eye and dissolving squares.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(RUNE), hx(FLAME), 'UMBRAL', 'stepping out of the twilight', 'Metamorphous', 'bar', letter=8, size=60))

install_widget(HERE, PKG, 'org.kde.umbral.runes')
write_env(ROOT, 'Umbral', 'umbral', VARIANTS, 'shadow', 'dark=shadow light=dusk',
          lambda P: P['plasma'], widgets='org.kde.umbral.runes@120,100,460,420',
          extra={'WM_FONT': 'Metamorphous,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
