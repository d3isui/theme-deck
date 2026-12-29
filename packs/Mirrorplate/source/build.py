"""Mirrorplate — a giant robot's armour laid out flat as a perfectly symmetrical graphic: black with solid lilac and
plum plates cut at 45 degrees, flashes of orange, and lime circuit traces with round pads, everything mirrored left to
right. Dark 'Plate' and light 'Paper'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
LIL, PLUM, ORNG, LIME, BLK = (146, 98, 206), (138, 40, 112), (252, 140, 10), (190, 250, 0), (6, 6, 8)
PLATE = dict(key='plate', label='Plate (dark)', id='MirrorplatePlate', name='Mirrorplate Plate', plasma='MirrorplatePlate',
    win=(10, 10, 12), view=(4, 4, 6), surf=(24, 22, 28), header=(16, 16, 20), text=(242, 240, 250), muted=(170, 160, 200),
    accent=LIME, selbg=(110, 70, 170), seltext=(255, 255, 255), link=LIME, visited=(220, 170, 240), pos=LIME,
    neu=ORNG, neg=(255, 70, 90), hover=(110, 70, 170), comp_bg=(242, 240, 250), comp_text=BLK, icons='breeze-dark',
    solid='#060608', line=(60, 50, 80))
LIGHT = dict(key='paper', label='Paper (light)', id='MirrorplatePaper', name='Mirrorplate Paper', plasma='MirrorplatePaper',
    win=(244, 242, 248), view=(252, 250, 255), surf=(228, 222, 240), header=(236, 232, 246), text=BLK, muted=(96, 86, 120),
    accent=(110, 60, 170), selbg=(110, 60, 170), seltext=(255, 255, 255), link=(70, 120, 0), visited=(130, 40, 110), pos=(70, 120, 0),
    neu=(190, 100, 0), neg=(200, 30, 60), hover=(110, 60, 170), comp_bg=(10, 10, 12), comp_text=(242, 240, 250), icons='breeze',
    solid='#8a2870', line=BLK)
VARIANTS = (PLATE, LIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PLATE:
        ansi = [((50, 46, 60), (120, 116, 136)), ((255, 80, 100), (255, 146, 160)), ((190, 250, 0), (220, 252, 120)), ((252, 160, 40), (252, 200, 130)),
                ((120, 130, 250), (176, 182, 255)), ((170, 110, 226), (206, 170, 244)), ((80, 210, 210), (150, 236, 236)), ((226, 222, 236), (255, 255, 255))]
    else:
        ansi = [((6, 6, 8), (96, 86, 120)), ((200, 30, 60), (226, 66, 90)), ((70, 120, 0), (90, 146, 20)), ((190, 100, 0), (216, 130, 20)),
                ((50, 60, 190), (80, 90, 216)), ((110, 60, 170), (140, 90, 200)), ((0, 120, 130), (20, 146, 156)), ((190, 186, 200), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def plate(x, y, s, sx, col, a=1.0):
    """a 45-degree-cut armour plate; sx mirrors it"""
    P_ = lambda dx, dy: f'{x + sx * dx * s:.2f},{y + dy * s:.2f}'
    return path(f'M{P_(0, 0)} L{P_(8, 0)} L{P_(14, 6)} L{P_(14, 10)} L{P_(6, 10)} L{P_(6, 6)} L{P_(0, 6)} Z', hexp(col, a))
def trace(x, y, s, sx, a=1.0, col=LIME):
    """a lime circuit trace with a round pad"""
    P_ = lambda dx, dy: f'{x + sx * dx * s:.2f},{y + dy * s:.2f}'
    return [f'<path d="M{P_(0, 0)} L{P_(6, 0)} L{P_(10, 4)} L{P_(18, 4)}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{1.1 * s:.2f}"/>',
            f'<circle cx="{x + sx * 20 * s:.2f}" cy="{y + 4 * s:.2f}" r="{1.6 * s:.2f}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{0.9 * s:.2f}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is PLATE
    L = hexp(P['line'], 1)
    TC = LIME if dark else (90, 150, 0)
    def ex(n, x, y, w_, h_):   # mirrored plates in the top corners, orange flashes and lime traces below
        out = []
        if n == 'topleft': out += [plate(x + 3, y + 3, 1.3, 1, LIL)] + trace(x + 4, y + 18, 0.8, 1, 0.9, TC)
        if n == 'topright': out += [plate(x + w_ - 3, y + 3, 1.3, -1, LIL)] + trace(x + w_ - 4, y + 18, 0.8, -1, 0.9, TC)
        if n == 'bottomleft': out.append(plate(x + 3, y + h_ - 16, 1.2, 1, ORNG))
        if n == 'bottomright': out.append(plate(x + w_ - 3, y + h_ - 16, 1.2, -1, ORNG))
        if n == 'bottom': out.append(rect(x, y + h_ - 6, w_, 2, hexp(PLUM, 0.9)))
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.98), line=L, lw=1.5, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.22, 4, (40, 0, 60)))
    return dict(
        dialog=box(0, 24, (26, 26, 26, 26)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=0, fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, hexp(TC))] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=0, fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(TC))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(16, 12, 16, 12), r=4, fill=cls('Background', 0.96), line=L, lw=1.5, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: ([rect(x, y + 3, w_, 2, hexp(LIL))] if n == 'top' else []) + ([rect(x, y + h_ - 5, w_, 2, hexp(TC, 0.8))] if n == 'bottom' else []), shadow=(12, 4, 0.55 if dark else 0.2, 3, (40, 0, 60))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.98), line=hexp(LIL), lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(0, 26, (28, 28, 28, 28)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, fill=cls('Highlight', 0.18)), focus=dict(r=0, line=hexp(TC), lw=1.5),
                      selected=dict(r=0, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.6))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a lilac plate with a lime trace
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=4, fill=hexp(LIL, 0.45 if dark else 0.3), extra=pill_extra(side, hexp(TC), 3, 0)),
            'hover': dict(borders=task_borders(side, 12, 10), r=4, fill=hexp(LIL, 0.2)),
            'attention': dict(borders=task_borders(side, 12, 10), r=4, fill=hexp(ORNG, 0.5)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(PLUM, 0.9), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Mirrored lilac and orange plates with lime circuit traces.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is PLATE
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 40, TRW=24 + 40, BH=32 + 1 + 12, rtop=0,
             shadow=(20, 0.6 if dark else 0.24, 0.1 if dark else 0.04, 4, LIL if dark else (40, 0, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):   # a symmetrical title bar: matching plates at each end
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        TC = LIME if dark else (90, 150, 0)
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 2, bw, 2, hexp(TC, a)))
        if nn == 'topleft':
            out += [plate(bx0 + 4, by0 + 6, 1.8, 1, LIL, a), plate(bx0 + 30, by0 + 14, 1.0, 1, ORNG, a)] + trace(bx0 + 4, by0 + 28, 1, 1, a, TC)
        if nn == 'topright':
            out += [plate(bx0 + bw - 4, by0 + 6, 1.8, -1, LIL, a), plate(bx0 + bw - 30, by0 + 14, 1.0, -1, ORNG, a)] + trace(bx0 + bw - 4, by0 + 28, 1, -1, a, TC)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        col = ORNG if kind == 'close' else (LIME if kind in ('maximize', 'restore') else LIL)
        lit = hov or prs
        d = f'M{cx - 7},{cy - 3} L{cx - 3},{cy - 7} L{cx + 7},{cy - 7} L{cx + 7},{cy + 3} L{cx + 3},{cy + 7} L{cx - 7},{cy + 7} Z'
        out = [f'<path d="{d}" style="fill:{hx(col) if lit else "none"};fill-opacity:{op};stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.6"/>',
               f'<circle cx="{cx}" cy="{cy}" r="2" style="fill:{hx(BLK) if lit else hx(col)};fill-opacity:{op}"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (52, 52)))
    aurorae_meta(AU, P['id'], P['name'], 'Mirrored armour plates and lime traces at both ends of a centred title; cut-corner plate buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.mirrorplate.{P['key']}.desktop", P['name'], 'Black with mirrored lilac, plum and orange plates and lime circuit traces.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((242, 240, 250)), hx(LIME), 'MIRRORPLATE', 'activation sequence', 'Bebas Neue', 'bar', letter=8, size=72))

install_widget(HERE, PKG, 'org.kde.mirrorplate.mirror')
write_env(ROOT, 'Mirrorplate', 'mirrorplate', VARIANTS, 'plate', 'dark=plate light=paper',
          lambda P: P['plasma'], widgets='org.kde.mirrorplate.mirror@120,100,460,440',
          extra={'WM_FONT': 'Bebas Neue,14,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
