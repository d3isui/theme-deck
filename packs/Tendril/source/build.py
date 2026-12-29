"""Tendril — a cartoon femme fatale in a flat 60s style: crimson and jet black, fishnet crosshatch, wild curling
tendrils edged in red, sharp lime-green glints and a stitched purple sack of loot. Dark 'Crimson' and light 'Ivory'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, JET, LIME, LOOT, IVORY = (176, 14, 34), (22, 18, 20), (196, 232, 40), (92, 40, 120), (250, 246, 244)
CRIMSON = dict(key='crimson', label='Crimson (dark)', id='TendrilCrimson', name='Tendril Crimson', plasma='TendrilCrimson',
    win=(22, 16, 18), view=(14, 10, 12), surf=(40, 26, 30), header=(32, 20, 24), text=(248, 240, 240), muted=(186, 150, 156),
    accent=(230, 40, 60), selbg=RED, seltext=(255, 255, 255), link=LIME, visited=(200, 160, 220), pos=LIME,
    neu=(240, 200, 80), neg=(255, 70, 80), hover=RED, comp_bg=IVORY, comp_text=JET, icons='breeze-dark',
    solid='#16100f', line=RED)
IVORYV = dict(key='ivory', label='Ivory (light)', id='TendrilIvory', name='Tendril Ivory', plasma='TendrilIvory',
    win=IVORY, view=(255, 252, 250), surf=(238, 226, 226), header=(244, 236, 234), text=JET, muted=(110, 80, 86),
    accent=RED, selbg=RED, seltext=(255, 255, 255), link=(150, 10, 30), visited=LOOT, pos=(70, 120, 10),
    neu=(170, 110, 0), neg=RED, hover=RED, comp_bg=(22, 16, 18), comp_text=(248, 240, 240), icons='breeze',
    solid='#b00e22', line=JET)
VARIANTS = (CRIMSON, IVORYV)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CRIMSON:
        ansi = [((56, 40, 44), (130, 110, 114)), ((240, 60, 76), (255, 130, 140)), ((196, 232, 40), (220, 246, 130)), ((240, 200, 80), (250, 226, 150)),
                ((120, 140, 240), (176, 190, 250)), ((190, 110, 220), (220, 170, 240)), ((90, 200, 200), (160, 230, 230)), ((228, 220, 222), (255, 255, 255))]
    else:
        ansi = [((22, 18, 20), (110, 80, 86)), ((176, 14, 34), (206, 50, 66)), ((70, 120, 10), (90, 146, 30)), ((170, 110, 0), (200, 140, 10)),
                ((40, 60, 160), (70, 90, 190)), ((92, 40, 120), (122, 70, 150)), ((10, 110, 120), (30, 136, 146)), ((200, 186, 188), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

FP = 16
def fishnet(col, a):
    """a fishnet crosshatch across the middle, one diamond per 16 px"""
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [f'<path d="M{x},{y} L{x + FP},{y + FP} M{x + FP},{y} L{x},{y + FP}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.1"/>']
    return ex
def curl(x, y, s, sx=1, sy=1, a=1.0, ink=JET, edge=RED):
    """a squared-off curling tendril: a hooked stroke edged in red"""
    P_ = lambda dx, dy: f'{x + sx * dx * s:.2f},{y + sy * dy * s:.2f}'
    d = f'M{P_(0, 0)} L{P_(6, -1)} L{P_(7, 4)} L{P_(3, 5)} L{P_(3, 2)} L{P_(5, 2)}'
    return [f'<path d="{d}" style="fill:none;stroke:{hx(edge)};stroke-opacity:{a};stroke-width:{3.4 * s:.2f};stroke-linejoin:miter;stroke-linecap:square"/>',
            f'<path d="{d}" style="fill:none;stroke:{hx(ink)};stroke-opacity:{a};stroke-width:{1.8 * s:.2f};stroke-linejoin:miter;stroke-linecap:square"/>']
def glint_eye(cx, cy, w_, a=1.0):
    """a sharp lime-green almond eye"""
    h = w_ * 0.45
    return [path(f'M{cx - w_ / 2},{cy} Q{cx},{cy - h} {cx + w_ / 2},{cy} Q{cx},{cy + h} {cx - w_ / 2},{cy} Z', hexp((255, 255, 255), a)),
            f'<circle cx="{cx}" cy="{cy}" r="{h * 0.6:.2f}" style="fill:{hx(LIME)};fill-opacity:{a}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{h * 0.28:.2f}" style="fill:{hx(JET)};fill-opacity:{a}"/>',
            f'<path d="M{cx - w_ / 2},{cy} Q{cx},{cy - h} {cx + w_ / 2},{cy}" style="fill:none;stroke:{hx(JET)};stroke-opacity:{a};stroke-width:1.6"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is CRIMSON
    L = hexp(JET if not dark else RED, 1)
    NET = fishnet(RED, 0.16 if dark else 0.1)
    def ex(n, x, y, w_, h_):
        if n == 'topleft': return curl(x + 5, y + 7, 1.3)
        if n == 'bottomright': return curl(x + w_ - 5, y + h_ - 7, 1.3, -1, -1)
        return []
    box = lambda r, b, m: dict(borders=(b,) * 4, C=FP, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m,
                               extra=chain(NET, ex, lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 4, hexp(RED if not dark else (90, 10, 20), 0.6))),
                               shadow=(16, r, 0.6 if dark else 0.24, 5, (60, 0, 10)))
    return dict(
        dialog=box(4, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(4, 4, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(RED))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 4, 4), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 3, hexp(RED))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), C=FP, tile_center=True, r=3, fill=cls('Background', 0.96), line=L, lw=1.5, margins=(14, 4, 14, 4),
                   extra=NET, shadow=(12, 3, 0.55 if dark else 0.2, 2, (60, 0, 10))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(4, 22, (26, 26, 26, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(LIME), lw=1.2),
                      selected=dict(r=2, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.6))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app wears crimson with a lime glint
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(RED, 0.4 if dark else 0.25), extra=pill_extra(side, hexp(LIME), 3, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(RED, 0.2 if dark else 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(LIME, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(RED, 0.7), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Fishnet crosshatch, red-edged tendrils and a lime glint.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is CRIMSON
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 50, TRW=24 + 12, BH=32 + 2 + 12, rtop=4,
             shadow=(24, 0.6 if dark else 0.26, 0.08, 6, (60, 0, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 3, bw, 3, hexp(RED, a)))
        if nn == 'topleft':   # a tangle of tendrils
            ink = JET if not dark else (240, 232, 232)
            out += curl(bx0 + 10, by0 + 14, 1.7, 1, 1, a, JET) + curl(bx0 + 30, by0 + 22, 1.4, 1, -1, a, JET) + curl(bx0 + 42, by0 + 10, 1.2, 1, 1, a, JET)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(JET if not dark else RED, 1 if act else 0.4), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        if hov or prs: return '\n'.join(glint_eye(cx, cy, 16, 1))   # pointing at a button makes it glare back
        col = RED if kind == 'close' else (P['text'] if not dark else (200, 170, 176))
        return f'<path d="M{cx},{cy - 6} L{cx + 5},{cy} L{cx},{cy + 6} L{cx - 5},{cy} Z" style="fill:{hx(col)};fill-opacity:{op}"/>'
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (62, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A tangle of red-edged tendrils by the title; diamond buttons that glare back')

for P in VARIANTS:
    lnf(PKG, f"org.kde.tendril.{P['key']}.desktop", P['name'], 'Crimson and jet, fishnet, curling tendrils and lime glints.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(IVORY), hx(LIME), 'TENDRIL', 'slipping in quietly', 'Fascinate', 'bar', letter=4, size=64))

install_widget(HERE, PKG, 'org.kde.tendril.curls')
write_env(ROOT, 'Tendril', 'tendril', VARIANTS, 'crimson', 'dark=crimson light=ivory red=ivory black=crimson',
          lambda P: P['plasma'], widgets='org.kde.tendril.curls@120,100,460,420',
          extra={'WM_FONT': 'Fascinate,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
