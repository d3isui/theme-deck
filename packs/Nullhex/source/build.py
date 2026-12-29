"""Nullhex — an esports badge: acid green and jet black, angular hexagons, slashed stencil cuts and hard offset
blocks, all edges and no curves. Dark 'Jet' and light 'Chalk'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ACID, ACIDD, JET = (76, 240, 40), (40, 186, 50), (22, 24, 24)
JETV = dict(key='jet', label='Jet (dark)', id='NullhexJet', name='Nullhex Jet', plasma='NullhexJet',
    win=(20, 22, 22), view=(12, 14, 14), surf=(34, 38, 38), header=(26, 30, 30), text=(240, 246, 240), muted=(150, 166, 150),
    accent=ACID, selbg=ACIDD, seltext=JET, link=ACID, visited=(190, 200, 170), pos=ACID,
    neu=(240, 220, 60), neg=(255, 80, 70), hover=ACIDD, comp_bg=(246, 248, 244), comp_text=JET, icons='breeze-dark',
    solid='#141616', line=(60, 70, 64))
CHALK = dict(key='chalk', label='Chalk (light)', id='NullhexChalk', name='Nullhex Chalk', plasma='NullhexChalk',
    win=(246, 248, 244), view=(255, 255, 255), surf=(228, 234, 226), header=(236, 240, 234), text=JET, muted=(90, 100, 92),
    accent=(30, 150, 30), selbg=JET, seltext=ACID, link=(20, 130, 30), visited=(80, 90, 70), pos=(20, 130, 30),
    neu=(160, 120, 0), neg=(200, 30, 30), hover=JET, comp_bg=(20, 22, 22), comp_text=(240, 246, 240), icons='breeze',
    solid='#cfd8cc', line=JET)
VARIANTS = (JETV, CHALK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is JETV:
        ansi = [((50, 56, 54), (120, 130, 124)), ((255, 90, 80), (255, 146, 136)), ((76, 240, 40), (160, 250, 130)), ((240, 220, 60), (250, 236, 150)),
                ((90, 160, 250), (156, 200, 255)), ((200, 120, 230), (226, 176, 244)), ((60, 220, 200), (150, 240, 226)), ((220, 228, 220), (255, 255, 255))]
    else:
        ansi = [((22, 24, 24), (90, 100, 92)), ((200, 30, 30), (226, 60, 56)), ((20, 130, 30), (40, 156, 50)), ((160, 120, 0), (190, 150, 10)),
                ((30, 70, 170), (56, 96, 200)), ((120, 50, 140), (150, 80, 170)), ((0, 120, 110), (20, 146, 136)), ((186, 194, 186), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def hexa(cx, cy, r, fill=None, stroke=None, a=1.0, sw=2, rot=30):
    pts = ' '.join(f'{cx + r * math.cos(math.radians(rot + 60 * i)):.2f},{cy + r * math.sin(math.radians(rot + 60 * i)):.2f}' for i in range(6))
    return f'<polygon points="{pts}" style="fill:{hx(fill) if fill else "none"};fill-opacity:{a};stroke:{hx(stroke) if stroke else "none"};stroke-opacity:{a};stroke-width:{sw};stroke-linejoin:miter"/>'
def slash(x, y, w_, h, col, a=1.0):
    """a stencil slash: a sharp diagonal sliver"""
    return path(f'M{x + w_ * 0.6},{y} L{x + w_},{y} L{x + w_ * 0.4},{y + h} L{x},{y + h} Z', hexp(col, a))

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is JETV
    L = hexp(P['line'], 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'topleft': out += [path(f'M{x + 3},{y + 3} L{x + w_},{y + 3} L{x + w_},{y + 7} L{x + 7},{y + 7} L{x + 7},{y + h_} L{x + 3},{y + h_} Z', hexp(ACID))]
        if n == 'top': out.append(rect(x, y + 3, w_, 4, hexp(ACID)))
        if n == 'left': out.append(rect(x + 3, y, 4, h_, hexp(ACID)))
        if n == 'topright': out += [rect(x, y + 3, w_ - 14, 4, hexp(ACID)), slash(x + w_ - 14, y + 3, 9, 4, ACID)]
        if n == 'bottomright': out += [hexa(x + w_ - 12, y + h_ - 12, 5, ACID if dark else JET, None)]
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.98), line=L, lw=1.5, margins=m, extra=ex,
                               shadow=(6, r, 0.7 if dark else 0.35, 6, (0, 0, 0)))
    return dict(
        dialog=box(0, 20, (24, 24, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=0, fill=cls('Background', 0.97), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') or n == 'left' else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(ACID))] if n.startswith('bottom') else []), margins=(20, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=0, fill=cls('Background', 0.97), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, hexp(ACID))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n in ('left', 'bottomright') else []), margins=(20, 14, 18, 18))),
        panel=dict(borders=(12, 10, 12, 10), r=0, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 4, 12, 4),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 2, w_, 2, hexp(ACID))] if n == 'top' else [], shadow=(4, 0, 0.6 if dark else 0.3, 3, (0, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.98), line=hexp(ACID), lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(0, 22, (26, 26, 24, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, fill=cls('Highlight', 0.18)), focus=dict(r=0, line=hexp(ACID), lw=1.5),
                      selected=dict(r=0, fill=hexp(ACID, 0.45 if dark else 0.6)), **{'selected+hover': dict(r=0, fill=hexp(ACID, 0.55 if dark else 0.7))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app gets an acid slab
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(ACID, 0.25 if dark else 0.4), extra=pill_extra(side, hexp(ACID if dark else JET), 4, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(ACID, 0.12 if dark else 0.22)),
            'attention': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp((240, 220, 60), 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(ACIDD, 0.6), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'An acid-green L bracket, a slash cut and a hex badge.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is JETV
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 44, TRW=24 + 26, BH=32 + 1 + 12, rtop=0,
             shadow=(10, 0.7 if dark else 0.35, 0.0, 8, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 3, bw, 3, hexp(ACID, a)))
        if nn == 'topleft':
            out += [hexa(bx0 + 22, by0 + TT / 2 - 1, 11, ACID, None, a), hexa(bx0 + 22, by0 + TT / 2 - 1, 6.5, JET, None, a), slash(bx0 + 15, by0 + 9, 12, 14, (255, 255, 255), 0.9 * a)]
        if nn == 'topright':
            out += [slash(bx0 + bw - 40, by0 + 8, 10, 16, ACID, a), slash(bx0 + bw - 30, by0 + 8, 10, 16, ACID, 0.5 * a)]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        lit = hov or prs
        edge = (255, 90, 80) if kind == 'close' else (ACID if dark else JET)
        out = [hexa(cx, cy, 7.5, (edge if lit else None), edge, op, 2)]
        if lit: out.append(slash(cx - 4, cy - 4, 8, 8, JET if kind != 'close' else (255, 255, 255), 0.9))
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 3, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A slashed hex badge by the title over an acid rule; hexagon buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.nullhex.{P['key']}.desktop", P['name'], 'Acid green and jet black, hex badges and slashed stencil cuts.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(ACID if P is JETV else JET), hx(ACID if P is JETV else (255, 255, 255)), 'NULLHEX', 'match starting', 'Chakra Petch', 'bar', letter=6, weight='Font.Bold', size=72))

install_widget(HERE, PKG, 'org.kde.nullhex.hud')
write_env(ROOT, 'Nullhex', 'nullhex', VARIANTS, 'jet', 'dark=jet light=chalk',
          lambda P: P['plasma'], widgets='org.kde.nullhex.hud@120,100,460,420',
          extra={'WM_FONT': 'Chakra Petch,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
