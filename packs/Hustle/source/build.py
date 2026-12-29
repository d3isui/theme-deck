"""Hustle — a get-rich-quick summer stand at the end of the street: a canary-yellow shirt with a red racing stripe and a
purple collar, swimming-pool cyan, bubblegum pink, hand-painted price tags, admission tickets and a jar of coins.
Light 'Boardwalk' and dark 'Backroom'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
YEL, RED, PURP, CYAN, PINK, INK, GOLD, GOLDD = (253, 224, 30), (238, 58, 47), (148, 57, 143), (51, 196, 222), (249, 198, 207), (24, 16, 20), (242, 192, 44), (184, 132, 18)
BOARD = dict(key='boardwalk', label='Boardwalk (light)', id='HustleBoardwalk', name='Hustle Boardwalk', plasma='HustleBoardwalk',
    win=(255, 252, 234), view=(255, 255, 248), surf=(250, 240, 202), header=(254, 246, 216), text=(34, 22, 30), muted=(120, 100, 110),
    accent=(200, 40, 36), selbg=PURP, seltext=(255, 255, 255), link=(0, 118, 156), visited=PURP, pos=(40, 140, 60),
    neu=(196, 128, 0), neg=(200, 40, 36), hover=PURP, comp_bg=(40, 20, 44), comp_text=(255, 252, 234), icons='breeze',
    solid='#33c4de', line=INK)
BACK = dict(key='backroom', label='Backroom (dark)', id='HustleBackroom', name='Hustle Backroom', plasma='HustleBackroom',
    win=(40, 22, 44), view=(28, 14, 32), surf=(58, 34, 64), header=(52, 30, 58), text=(252, 244, 226), muted=(198, 172, 198),
    accent=YEL, selbg=(164, 66, 158), seltext=(255, 255, 255), link=CYAN, visited=PINK, pos=(130, 220, 110),
    neu=YEL, neg=(255, 96, 84), hover=(164, 66, 158), comp_bg=(255, 252, 234), comp_text=(34, 22, 30), icons='breeze-dark',
    solid='#2a1430', line=(14, 6, 16))
VARIANTS = (BOARD, BACK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is BACK:
        ansi = [((74, 50, 78), (150, 126, 152)), ((255, 96, 84), (255, 150, 140)), ((130, 220, 110), (180, 240, 160)), ((253, 224, 30), (255, 240, 130)),
                ((51, 196, 222), (140, 226, 242)), ((220, 120, 210), (242, 180, 236)), ((90, 220, 200), (160, 240, 226)), ((232, 224, 220), (255, 255, 255))]
    else:
        ansi = [((34, 22, 30), (120, 100, 110)), ((200, 40, 36), (226, 80, 70)), ((40, 140, 60), (60, 166, 80)), ((176, 120, 0), (204, 150, 10)),
                ((0, 118, 156), (30, 148, 186)), ((148, 57, 143), (176, 90, 172)), ((0, 140, 140), (20, 166, 166)), ((196, 188, 176), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def ticket(x, y, w_, h, col, a=1.0):
    """an admission ticket with notched ends and a perforated stub"""
    r = h * 0.22; m = y + h / 2
    d = (f'M{x},{y} L{x + w_},{y} L{x + w_},{m - r} A{r},{r} 0 0 0 {x + w_},{m + r} L{x + w_},{y + h} L{x},{y + h} '
         f'L{x},{m + r} A{r},{r} 0 0 0 {x},{m - r} Z')
    out = [path(d, hexp(col, a))]
    for k in range(4):
        out.append(rect(x + w_ * 0.72, y + 1.5 + k * (h - 3) / 4, 1.2, (h - 3) / 8, hexp(INK, 0.6 * a)))
    out += [rect(x + w_ * 0.16, y + h * 0.3, w_ * 0.42, 1.6, hexp(INK, 0.55 * a)), rect(x + w_ * 0.16, y + h * 0.6, w_ * 0.3, 1.6, hexp(INK, 0.55 * a))]
    return out
def coin(cx, cy, r, a=1.0, col=GOLD, dk=GOLDD):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{a};stroke:{hx(INK)};stroke-opacity:{a};stroke-width:1.4"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.62:.2f}" style="fill:none;stroke:{hx(dk)};stroke-opacity:{a};stroke-width:1.2"/>']
def tag(x, y, s, col, a=1.0):
    """a price tag pointing left, with a string hole"""
    return [path(f'M{x},{y + 4 * s} L{x + 4 * s},{y} L{x + 14 * s},{y} L{x + 14 * s},{y + 8 * s} L{x + 4 * s},{y + 8 * s} Z', hexp(col, a)),
            f'<circle cx="{x + 3.6 * s:.2f}" cy="{y + 4 * s:.2f}" r="{1.1 * s:.2f}" style="fill:{hx(INK)};fill-opacity:{a}"/>',
            rect(x + 6.5 * s, y + 3.2 * s, 5.5 * s, 1.6 * s, hexp(INK, 0.5 * a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is BACK
    L = hexp(INK if not dark else (14, 6, 16), 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += [rect(x, y + 5, w_, 4, hexp(PURP))]
        if n == 'topleft': out += [rect(x + 12, y + 5, w_ - 12, 4, hexp(PURP)), rect(x + 9, y + 12, 5, h_ - 12, hexp(RED))]
        if n == 'left': out += [rect(x + 9, y, 5, h_, hexp(RED))]
        if n == 'bottomleft': out += [rect(x + 9, y, 5, h_ - 12, hexp(RED))]
        if n == 'topright': out += [rect(x, y + 5, w_ - 12, 4, hexp(PURP))] + tag(x + 4, y + 11, 1.2, RED)
        if n == 'bottomright': out += coin(x + w_ - 14, y + h_ - 13, 6.5) + coin(x + w_ - 21, y + h_ - 9, 5)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.98), line=L, lw=2.5, margins=m, extra=ex,
                               shadow=(14, r, 0.55 if dark else 0.24, 5, (40, 20, 40)))
    return dict(
        dialog=box(10, 26, (26, 28, 24, 24)),
        header=dict(header=dict(borders=(16, 20, 16, 3), C=24, r=(10, 10, 0, 0), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x + (12 if n == 'topleft' else 0), y + 5, w_ - (12 if n in ('topleft', 'topright') else 0), 4, hexp(PURP))] if n.startswith('top') else [], margins=(18, 24, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 10, 10), fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: coin(x + w_ - 12, y + h_ - 11, 5) if n == 'bottomright' else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(18, 12, 18, 12), r=12, fill=cls('Background', 0.96), line=L, lw=2.5, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 3, hexp(PURP))] if n == 'top' else [], shadow=(12, 12, 0.5 if dark else 0.2, 3, (40, 20, 40))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(12, 28, (30, 30, 28, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.18)), focus=dict(r=5, line=hexp(RED), lw=2),
                      selected=dict(r=5, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a canary patch with a red stripe under it
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(YEL, 0.6 if not dark else 0.35), line=hexp(INK if not dark else YEL), lw=2, extra=pill_extra(side, hexp(RED), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(YEL, 0.3)),
            'attention': dict(borders=task_borders(side, 12, 10), r=10, fill=hexp(PINK, 0.7)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(CYAN, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'A red racing stripe, purple collar trim, price tags and coins.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = INK, (110, 96, 80)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is BACK
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 70, TRW=24 + 14, BH=32 + 2 + 12, rtop=10,
             shadow=(20, 0.55 if dark else 0.26, 0.08, 6, (40, 20, 40)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (10 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (10 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 4, x1 - x0, 4, hexp(PURP, a))]
        if nn == 'topleft':
            out += ticket(bx0 + 12, by0 + 9, 34, 15, PINK, a) + [rect(bx0 + 54, by0, 8, TT - 4, hexp(RED, a))]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, dark=dark: hexp(INK if not dark else (14, 6, 16), 1 if act else 0.45), rtop=10, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp(YEL if active else (236, 226, 170))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        r = 8.5 if (hov or prs) else 7.5
        col, dk = {'close': (RED, (160, 20, 20)), 'maximize': (GOLD, GOLDD), 'restore': (GOLD, GOLDD)}.get(kind, (CYAN, (0, 120, 150)))
        out = coin(cx, cy, r, op, col, dk)
        if hov or prs: out.append(f'<path d="M{cx - r * 0.5:.2f},{cy - r * 0.45:.2f} Q{cx - r * 0.2:.2f},{cy - r * 0.8:.2f} {cx + r * 0.25:.2f},{cy - r * 0.6:.2f}" style="fill:none;stroke:#ffffff;stroke-opacity:{0.8 * op};stroke-width:1.6;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (76, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A canary title bar with a red racing stripe, an admission ticket and purple collar trim; coin buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.hustle.{P['key']}.desktop", P['name'], 'Canary yellow, a red racing stripe, purple collar, pool cyan, tickets and coins.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(YEL), hx(RED), 'Hustle', 'step right up', 'Shrikhand', 'bar', letter=2, size=76))

install_widget(HERE, PKG, 'org.kde.hustle.booth')
write_env(ROOT, 'Hustle', 'hustle', VARIANTS, 'boardwalk', 'light=boardwalk dark=backroom',
          lambda P: P['plasma'], widgets='org.kde.hustle.booth@120,100,460,460',
          extra={'WM_FONT': 'Shrikhand,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
