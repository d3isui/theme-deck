"""Doublewide — three tough sisters from the trailer park: mustard-yellow siding, a patch of lawn green, red polka dots on
white, a powder-blue crop top, brown belts with big square buckles, freckles, and hair in blonde, curly red and
electric blue. Light 'Siding' and dark 'Porchlight'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
MUST, LAWN, DOT, WHITE, POWDER, DENIM = (232, 194, 74), (60, 138, 58), (216, 57, 44), (255, 252, 246), (183, 208, 236), (46, 63, 138)
BLONDE, CURL, ELEC, BELT, BUCKLE, INK = (240, 208, 64), (226, 85, 42), (46, 94, 224), (112, 72, 40), (214, 214, 204), (28, 22, 18)
SIDING = dict(key='siding', label='Siding (light)', id='DoublewideSiding', name='Doublewide Siding', plasma='DoublewideSiding',
    win=(255, 250, 236), view=(255, 255, 250), surf=(246, 236, 206), header=(252, 244, 222), text=(36, 28, 24), muted=(120, 108, 96),
    accent=(200, 46, 36), selbg=DENIM, seltext=(255, 255, 255), link=(40, 84, 210), visited=(150, 60, 140), pos=LAWN,
    neu=(196, 140, 0), neg=(200, 46, 36), hover=DENIM, comp_bg=(30, 50, 36), comp_text=(255, 250, 236), icons='breeze',
    solid='#4f9a4a', line=INK)
PORCH = dict(key='porchlight', label='Porchlight (dark)', id='DoublewidePorchlight', name='Doublewide Porchlight', plasma='DoublewidePorchlight',
    win=(28, 44, 32), view=(20, 32, 24), surf=(42, 62, 46), header=(36, 54, 40), text=(250, 244, 228), muted=(180, 196, 176),
    accent=BLONDE, selbg=(70, 100, 200), seltext=(255, 255, 255), link=(140, 180, 250), visited=(240, 170, 200), pos=(130, 210, 110),
    neu=BLONDE, neg=(255, 100, 80), hover=(70, 100, 200), comp_bg=(255, 250, 236), comp_text=(36, 28, 24), icons='breeze-dark',
    solid='#2e2614', line=(10, 18, 12))
VARIANTS = (SIDING, PORCH)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PORCH:
        ansi = [((58, 80, 62), (130, 150, 132)), ((255, 100, 80), (255, 156, 140)), ((130, 210, 110), (180, 236, 166)), ((240, 208, 64), (250, 230, 150)),
                ((120, 160, 250), (176, 200, 255)), ((236, 140, 190), (248, 190, 220)), ((100, 210, 200), (166, 236, 228)), ((226, 230, 220), (255, 255, 255))]
    else:
        ansi = [((36, 28, 24), (120, 108, 96)), ((200, 46, 36), (226, 86, 72)), ((50, 126, 48), (70, 150, 66)), ((176, 124, 0), (204, 154, 20)),
                ((40, 84, 210), (70, 114, 230)), ((150, 60, 140), (178, 90, 170)), ((0, 128, 128), (20, 154, 154)), ((196, 190, 176), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def hair(x, y, w_, band, a=1.0):
    """three stripes, one for each sister: blonde, curly red, electric blue"""
    return [rect(x, y + i * band, w_, band, hexp(c, a)) for i, c in enumerate((BLONDE, CURL, ELEC))]
def strap(x, y, w_, a=1.0, holes=True, period=24):
    out = [rect(x, y, w_, 8, hexp(BELT, a)), rect(x, y + 1.5, w_, 0.8, hexp((170, 120, 76), a)), rect(x, y + 5.7, w_, 0.8, hexp((170, 120, 76), a))]
    if holes:
        k = x + 6
        while k < x + w_ - 2:
            out.append(f'<circle cx="{k:.2f}" cy="{y + 4}" r="1.5" style="fill:{hx(INK)};fill-opacity:{a}"/>')
            k += period / 2
    return out
def buckle(x, y, s, a=1.0, col=BUCKLE):
    """a big square buckle with a prong"""
    return [path(f'M{x},{y} L{x + 12 * s},{y} L{x + 12 * s},{y + 12 * s} L{x},{y + 12 * s} Z M{x + 2.6 * s},{y + 2.6 * s} L{x + 2.6 * s},{y + 9.4 * s} L{x + 9.4 * s},{y + 9.4 * s} L{x + 9.4 * s},{y + 2.6 * s} Z', hexp(col, a), evenodd=True),
            rect(x + 1.2 * s, y + 5.4 * s, 9.6 * s, 1.2 * s, hexp(col, a))]
def dots(cx, cy, a=1.0):
    return [f'<circle cx="{cx + dx}" cy="{cy + dy}" r="{r}" style="fill:{hx(DOT)};fill-opacity:{a}"/>' for dx, dy, r in ((0, 0, 3), (7, 5, 2.4), (-1, 9, 2))]
def heart(cx, cy, r):
    return (f'M{cx},{cy + r * 0.95} C{cx - r * 0.3},{cy + r * 0.65} {cx - r * 1.05},{cy + r * 0.2} {cx - r * 1.05},{cy - r * 0.3} '
            f'C{cx - r * 1.05},{cy - r * 0.95} {cx - r * 0.2},{cy - r * 1.1} {cx},{cy - r * 0.45} C{cx + r * 0.2},{cy - r * 1.1} {cx + r * 1.05},{cy - r * 0.95} {cx + r * 1.05},{cy - r * 0.3} '
            f'C{cx + r * 1.05},{cy + r * 0.2} {cx + r * 0.3},{cy + r * 0.65} {cx},{cy + r * 0.95} Z')

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is PORCH
    L = hexp(INK if not dark else (10, 18, 12), 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += hair(x, y + 4, w_, 3)
        if n == 'topleft': out += hair(x + 12, y + 4, w_ - 12, 3)
        if n == 'topright': out += hair(x, y + 4, w_ - 12, 3) + dots(x + 7, y + 13)
        if n == 'bottom': out += strap(x, y + h_ - 14, w_)
        if n == 'bottomleft': out += strap(x + 12, y + h_ - 14, w_ - 12, holes=False) + buckle(x + 6, y + h_ - 18, 1.35)
        if n == 'bottomright': out += strap(x, y + h_ - 14, w_ - 12, holes=False)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.98), line=L, lw=2.5, margins=m, extra=ex,
                               shadow=(14, r, 0.55 if dark else 0.24, 5, (30, 30, 20)))
    return dict(
        dialog=box(12, 26, (24, 26, 24, 28)),
        header=dict(header=dict(borders=(16, 20, 16, 3), C=24, r=(12, 12, 0, 0), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else [], margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 22), C=24, r=(0, 0, 12, 12), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('bottom') else [], margins=(18, 14, 18, 24))),
        panel=dict(borders=(18, 12, 18, 12), r=12, fill=cls('Background', 0.96), line=L, lw=2.5, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: hair(x, y + 3, w_, 2) if n == 'top' else [], shadow=(12, 12, 0.5 if dark else 0.2, 3, (30, 30, 20))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(14, 28, (28, 28, 28, 30)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.18)), focus=dict(r=6, line=hexp(DOT), lw=2),
                      selected=dict(r=6, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a powder-blue patch with a red polka-dot underline
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(POWDER if not dark else DENIM, 0.6), line=hexp(INK if not dark else POWDER), lw=2, extra=pill_extra(side, hexp(DOT), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(POWDER, 0.3)),
            'attention': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(CURL, 0.5)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(BLONDE, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Three hair-colour stripes, polka dots and a studded belt with a square buckle.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = INK, (110, 96, 70)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is PORCH
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 14, BH=32 + 2 + 12, rtop=12,
             shadow=(20, 0.55 if dark else 0.26, 0.08, 6, (30, 30, 20)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (12 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (12 if nn == 'topright' and not mx_ else 0)
            for k in range(3): out.append(rect(x0, by0 + 6 + k * 7, x1 - x0, 1, hexp((196, 156, 44), 0.7 * a)))
            out += strap(x0, by0 + TT - 9, x1 - x0, a, holes=False)
        if nn == 'topleft':
            out += buckle(bx0 + 14, by0 + TT - 14.5, 1.1, a) + dots(bx0 + 40, by0 + 8, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, dark=dark: hexp(INK if not dark else (10, 18, 12), 1 if act else 0.45), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp(MUST if active else (226, 214, 172))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        r = 8.6 if (hov or prs) else 7.6
        col = DOT if kind == 'close' else (BLONDE if kind in ('maximize', 'restore') else ELEC)
        out = [f'<path d="{heart(cx, cy + 0.5, r)}" style="fill:{hx(col)};fill-opacity:{op};stroke:{hx(INK)};stroke-opacity:{op};stroke-width:1.8;stroke-linejoin:round"/>']
        if hov or prs: out.append(f'<circle cx="{cx - r * 0.45:.2f}" cy="{cy - r * 0.25:.2f}" r="{r * 0.18:.2f}" style="fill:#ffffff;fill-opacity:{0.8 * op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (62, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A mustard-siding title bar with a studded belt, a square buckle and polka dots; heart buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.doublewide.{P['key']}.desktop", P['name'], 'Mustard siding, lawn green, red polka dots, studded belts and three hair colours.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(INK if P is SIDING else BLONDE), hx(DOT), 'Doublewide', 'out back by the trailers', 'Pacifico', 'bar', letter=1, size=72))

install_widget(HERE, PKG, 'org.kde.doublewide.belts')
write_env(ROOT, 'Doublewide', 'doublewide', VARIANTS, 'siding', 'light=siding dark=porchlight',
          lambda P: P['plasma'], widgets='org.kde.doublewide.belts@120,100,460,460',
          extra={'WM_FONT': 'Pacifico,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
