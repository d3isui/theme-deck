"""Tagteam — a three-on-three crossover fighter's HUD: fat slanted lifebars glowing from cyan to yellow to orange, thin
blue partner bars tucked underneath, a big red-and-silver X emblem over the timer and hexagonal LEVEL badges beside the
hyper meters. Dark 'Versus' and light 'Snowfield'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
YEL, CYAN, ORANGE, BLUEB, NAVY, XRED, XREDL, SILV, SILVD, PURP = (250, 236, 40), (60, 230, 240), (244, 170, 20), (40, 120, 240), (14, 18, 40), (230, 30, 50), (255, 130, 140), (206, 212, 226), (120, 126, 146), (140, 60, 200)
VERSUS = dict(key='versus', label='Versus (dark)', id='TagteamVersus', name='Tagteam Versus', plasma='TagteamVersus',
    win=(18, 22, 44), view=(12, 14, 32), surf=(30, 36, 66), header=(24, 28, 54), text=(240, 244, 252), muted=(150, 160, 196),
    accent=YEL, selbg=(40, 110, 230), seltext=(255, 255, 255), link=CYAN, visited=(200, 160, 250), pos=(110, 230, 90),
    neu=YEL, neg=(255, 80, 90), hover=(40, 110, 230), comp_bg=(236, 242, 250), comp_text=NAVY, icons='breeze-dark',
    solid='#141a34', line=(6, 8, 20))
SNOW = dict(key='snowfield', label='Snowfield (light)', id='TagteamSnowfield', name='Tagteam Snowfield', plasma='TagteamSnowfield',
    win=(240, 244, 252), view=(255, 255, 255), surf=(224, 232, 246), header=(232, 238, 250), text=(14, 18, 40), muted=(96, 106, 140),
    accent=(220, 30, 50), selbg=(30, 100, 220), seltext=(255, 255, 255), link=(20, 100, 210), visited=(120, 50, 180), pos=(30, 150, 40),
    neu=(190, 140, 0), neg=(210, 30, 50), hover=(30, 100, 220), comp_bg=NAVY, comp_text=(240, 244, 252), icons='breeze',
    solid='#c6d4ea', line=NAVY)
VARIANTS = (VERSUS, SNOW)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is VERSUS:
        ansi = [((50, 58, 96), (130, 140, 176)), ((255, 80, 90), (255, 146, 150)), ((110, 230, 90), (170, 246, 150)), ((250, 236, 40), (255, 246, 140)),
                ((70, 140, 250), (150, 190, 255)), ((180, 110, 240), (214, 170, 250)), ((60, 230, 240), (160, 244, 250)), ((226, 230, 242), (255, 255, 255))]
    else:
        ansi = [((14, 18, 40), (96, 106, 140)), ((210, 30, 50), (232, 70, 86)), ((30, 150, 40), (50, 176, 60)), ((180, 130, 0), (206, 158, 10)),
                ((20, 100, 210), (50, 130, 236)), ((120, 50, 180), (150, 86, 206)), ((0, 140, 170), (20, 166, 196)), ((186, 192, 210), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def hyper(x, y, w_, a=1.0, h=7):
    """a fat lifebar: a cyan glow line, yellow body, orange underside and a dark rim"""
    return [rect(x, y - 1.5, w_, 1.5, hexp(CYAN, a)), rect(x, y, w_, h, hexp(NAVY, a)), rect(x, y + 1, w_, h - 2, hexp(YEL, a)),
            rect(x, y + h - 3, w_, 2, hexp(ORANGE, a)), rect(x, y + 1.6, w_, 1.2, hexp((255, 252, 200), a))]
def assist(x, y, w_, a=1.0):
    return [rect(x, y, w_, 3, hexp(NAVY, a)), rect(x, y + 0.6, w_, 1.8, hexp(BLUEB, a))]
def xmark(x, y, s, a=1.0):
    """the big X: a red stroke one way, a silver stroke the other, each with a lighter edge"""
    def bar(x0, y0, x1, y1, t):
        return f'M{x0 - t},{y0} L{x0 + t},{y0} L{x1 + t},{y1} L{x1 - t},{y1} Z'
    return [path(bar(x + 18 * s, y, x + 2 * s, y + 24 * s, 3.6 * s), hexp(SILV, a)), path(bar(x + 18 * s, y, x + 2 * s, y + 24 * s, 1.2 * s), hexp((255, 255, 255), 0.6 * a)),
            path(bar(x + 4 * s, y, x + 20 * s, y + 24 * s, 3.6 * s), hexp(XRED, a)), path(bar(x + 4 * s, y, x + 20 * s, y + 24 * s, 1.2 * s), hexp(XREDL, a))]
def hexa(cx, cy, r, col, a=1.0, fill=NAVY):
    pts = ' L'.join(f'{cx + r * math.cos(math.radians(60 * k)):.2f},{cy + r * math.sin(math.radians(60 * k)):.2f}' for k in range(6))
    return [f'<path d="M{pts} Z" style="fill:{hx(fill)};fill-opacity:{a};stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.8"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is VERSUS
    L = hexp(P['line'], 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += hyper(x, y + 6, w_) + assist(x, y + 15, w_)
        if n == 'topleft': out += [path(f'M{x + 2},{y + 2} L{x + 14},{y + 2} L{x + 2},{y + 14} Z', hexp(PURP))] + hyper(x + 10, y + 6, w_ - 10) + assist(x + 10, y + 15, w_ - 10)
        if n == 'topright': out += hyper(x, y + 6, w_ - 10) + assist(x, y + 15, w_ - 10)
        if n == 'bottom': out += [rect(x, y + h_ - 12, w_, 7, hexp(NAVY)), rect(x, y + h_ - 11, w_, 5, hexp(BLUEB))]
        if n == 'bottomleft': out += hexa(x + 12, y + h_ - 12, 7, CYAN)
        if n == 'bottomright': out += [rect(x, y + h_ - 12, w_ - 10, 7, hexp(NAVY)), rect(x, y + h_ - 11, w_ - 10, 5, hexp(BLUEB))]
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.25, 5, (10, 20, 60)))
    return dict(
        dialog=box(4, 26, (24, 28, 24, 26)),
        header=dict(header=dict(borders=(16, 22, 16, 3), C=24, r=(4, 4, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else [], margins=(18, 26, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 4, 4), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 10, w_, 5, hexp(BLUEB))] if n == 'bottom' else [], margins=(18, 14, 18, 20))),
        panel=dict(borders=(14, 12, 14, 12), r=4, fill=cls('Background', 0.95), line=L, lw=2, margins=(14, 5, 14, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 3, hexp(YEL)), rect(x, y + 6, w_, 1, hexp(ORANGE))] if n == 'top' else [], shadow=(12, 4, 0.55 if dark else 0.2, 3, (10, 20, 60))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.97), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(6, 28, (28, 30, 28, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(CYAN), lw=2),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a cyan-rimmed slot with a yellow hyper bar under it
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=4, fill=hexp(BLUEB, 0.28 if dark else 0.18), line=hexp(CYAN), lw=2, extra=pill_extra(side, hexp(YEL), 4, 3)),
            'hover': dict(borders=task_borders(side, 12, 10), r=4, fill=hexp(CYAN, 0.16)),
            'attention': dict(borders=task_borders(side, 12, 10), r=4, fill=hexp(XRED, 0.45)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(BLUEB, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Fat yellow lifebars with blue partner bars, LEVEL hexagons and a red-and-silver X.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = (244, 248, 255), (130, 140, 170)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is VERSUS
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 14, BH=32 + 2 + 12, rtop=4,
             shadow=(20, 0.6 if dark else 0.28, 0.08, 6, (10, 20, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (4 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (4 if nn == 'topright' and not mx_ else 0)
            out += hyper(x0, by0 + TT - 11, x1 - x0, a, h=6) + assist(x0, by0 + TT - 4, x1 - x0, a)
        if nn == 'topleft':
            out += xmark(bx0 + 10, by0 + 2, 0.85, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp(NAVY if active else (70, 76, 100))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = XRED if kind == 'close' else (YEL if kind in ('maximize', 'restore') else CYAN)
        r = 8.6 if (hov or prs) else 7.8
        return '\n'.join(hexa(cx, cy, r, col, op, col if (hov or prs) else NAVY) + [f'<circle cx="{cx}" cy="{cy}" r="2.4" style="fill:{hx(col if not (hov or prs) else NAVY)};fill-opacity:{op}"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (54, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A navy title bar with a fat yellow lifebar, a blue partner bar and a red-and-silver X; hexagon buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.tagteam.{P['key']}.desktop", P['name'], 'A crossover fighter HUD: fat glowing lifebars, partner bars, a big X and LEVEL hexagons.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(YEL), hx(XRED), 'TAGTEAM', 'pick your three', 'Squada One', 'bar', letter=6, size=84))

install_widget(HERE, PKG, 'org.kde.tagteam.versus')
write_env(ROOT, 'Tagteam', 'tagteam', VARIANTS, 'versus', 'dark=versus light=snowfield',
          lambda P: P['plasma'], widgets='org.kde.tagteam.versus@120,100,480,380',
          extra={'WM_FONT': 'Squada One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
