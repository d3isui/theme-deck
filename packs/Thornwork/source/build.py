"""Thornwork — a heavy-metal anime fighter's HUD: black gothic filigree of hooked thorns and spikes, thin pale-salmon
lifebars, electric-blue tension gauges, a spiked black medallion holding the timer and gold blackletter call-outs.
Dark 'Requiem' and light 'Parchment'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
BLACK, SALMON, SALMOND, BLUE, BLUEL, GOLD, OFF, RED = (14, 12, 14), (240, 172, 150), (196, 110, 100), (40, 130, 240), (130, 196, 255), (240, 200, 40), (236, 230, 220), (196, 30, 30)
REQ = dict(key='requiem', label='Requiem (dark)', id='ThornworkRequiem', name='Thornwork Requiem', plasma='ThornworkRequiem',
    win=(24, 22, 24), view=(16, 14, 16), surf=(38, 34, 38), header=(30, 28, 30), text=OFF, muted=(160, 150, 146),
    accent=SALMON, selbg=(170, 40, 40), seltext=(255, 255, 255), link=BLUEL, visited=(220, 160, 200), pos=(140, 210, 120),
    neu=GOLD, neg=(255, 90, 80), hover=(170, 40, 40), comp_bg=OFF, comp_text=BLACK, icons='breeze-dark',
    solid='#141214', line=(4, 2, 4))
PARCH = dict(key='parchment', label='Parchment (light)', id='ThornworkParchment', name='Thornwork Parchment', plasma='ThornworkParchment',
    win=(244, 240, 232), view=(252, 250, 246), surf=(230, 224, 212), header=(238, 232, 222), text=(20, 16, 18), muted=(110, 102, 98),
    accent=(180, 40, 40), selbg=(150, 30, 30), seltext=(255, 255, 255), link=(30, 100, 200), visited=(120, 40, 100), pos=(50, 130, 40),
    neu=(180, 130, 0), neg=(190, 30, 30), hover=(150, 30, 30), comp_bg=(24, 22, 24), comp_text=(244, 240, 232), icons='breeze',
    solid='#d8d0c4', line=BLACK)
VARIANTS = (REQ, PARCH)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is REQ:
        ansi = [((60, 54, 60), (136, 128, 132)), ((255, 90, 80), (255, 150, 140)), ((140, 210, 120), (190, 236, 170)), ((240, 200, 40), (250, 226, 130)),
                ((80, 150, 245), (150, 200, 255)), ((220, 120, 170), (240, 176, 210)), ((90, 200, 200), (160, 230, 230)), ((226, 220, 210), (255, 255, 255))]
    else:
        ansi = [((20, 16, 18), (110, 102, 98)), ((190, 30, 30), (216, 70, 64)), ((50, 130, 40), (70, 156, 60)), ((176, 124, 0), (204, 154, 20)),
                ((30, 100, 200), (60, 130, 226)), ((140, 40, 110), (170, 80, 140)), ((0, 126, 130), (20, 152, 156)), ((190, 184, 176), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def spikes(x, y, w_, col, a=1.0, tall=7, short=4, period=24):
    """a row of thorns pointing up from a base line at y: one tall, one short per 24 px"""
    out, k = [], x
    while k < x + w_ - 0.01:
        for off, hh, half in ((2, tall, 2.6), (14, short, 2.0)):
            cx = k + off + half
            if cx + half <= x + w_ + 0.01:
                out.append(path(f'M{cx - half:.2f},{y} L{cx + 0.6:.2f},{y - hh} L{cx + half:.2f},{y} Z', hexp(col, a)))
        k += period
    return out
def hook(x, y, s, col, a=1.0, flip=False):
    """a hooked thorn curling up and out"""
    f = -1 if flip else 1
    X = lambda v: x + f * v * s
    return [path(f'M{X(0):.2f},{y + 12 * s:.2f} Q{X(2):.2f},{y + 3 * s:.2f} {X(12):.2f},{y:.2f} Q{X(6):.2f},{y + 3.5 * s:.2f} {X(5):.2f},{y + 8 * s:.2f} '
                 f'Q{X(4.5):.2f},{y + 10.5 * s:.2f} {X(5):.2f},{y + 12 * s:.2f} Z', hexp(col, a))]
def star(cx, cy, r, n=8, inner=0.55):
    pts = []
    for k in range(2 * n):
        rr = r if k % 2 == 0 else r * inner
        t = math.pi * k / n - math.pi / 2
        pts.append(f'{cx + rr * math.cos(t):.2f},{cy + rr * math.sin(t):.2f}')
    return 'M' + ' L'.join(pts) + ' Z'

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is REQ
    L = hexp(P['line'], 1)
    FIL = BLACK if not dark else (132, 112, 118)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += spikes(x, y + 12, w_, FIL) + [rect(x, y + 12, w_, 2, hexp(SALMON))]
        if n == 'topleft': out += hook(x + 4, y + 2, 1.1, FIL) + [rect(x + 12, y + 12, w_ - 12, 2, hexp(SALMON))]
        if n == 'topright': out += hook(x + w_ - 4, y + 2, 1.1, FIL, flip=True) + [rect(x, y + 12, w_ - 12, 2, hexp(SALMON))]
        if n == 'bottom': out += [rect(x, y + h_ - 11, w_, 3, hexp(BLUE))]
        if n == 'bottomleft': out += [rect(x + 12, y + h_ - 11, w_ - 12, 3, hexp(BLUE))]
        if n == 'bottomright': out += [rect(x, y + h_ - 11, w_ - 12, 3, hexp(BLUE)), path(f'M{x + w_ - 8},{y + h_ - 16} L{x + w_ - 4},{y + h_ - 12} L{x + w_ - 8},{y + h_ - 8} L{x + w_ - 12},{y + h_ - 12} Z', hexp(GOLD))]
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.97), line=L, lw=1.6, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.25, 5, (20, 10, 14)))
    return dict(
        dialog=box(3, 26, (24, 28, 24, 24)),
        header=dict(header=dict(borders=(16, 22, 16, 3), C=24, r=(3, 3, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.6, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else [], margins=(18, 26, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 3, 3), fill=cls('Background', 0.96), line=L, lw=1.6, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 10, w_, 3, hexp(BLUE))] if n == 'bottom' else [], margins=(18, 14, 18, 20))),
        panel=dict(borders=(14, 12, 14, 12), r=3, fill=cls('Background', 0.95), line=L, lw=1.6, margins=(14, 5, 14, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 2, hexp(SALMON))] if n == 'top' else ([rect(x, y + h_ - 5, w_, 2, hexp(BLUE))] if n == 'bottom' else []), shadow=(12, 3, 0.55 if dark else 0.2, 3, (20, 10, 14))),
        tooltip=dict(borders=(10, 10, 10, 10), r=2, fill=cls('Background', 0.97), line=L, lw=1.6, margins=(12, 7, 12, 7)),
        widget=box(4, 28, (28, 30, 28, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(SALMON), lw=1.6),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a salmon wash with a blue tension line under it
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(SALMON, 0.3 if dark else 0.35), line=hexp(BLACK if not dark else SALMON), lw=1.4, extra=pill_extra(side, hexp(BLUE), 3, 4)),
            'hover': dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(SALMON, 0.15)),
            'attention': dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(GOLD, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(SALMOND, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Thorn filigree, thin salmon lifebars and blue tension lines.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = OFF, (130, 122, 120)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is REQ
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 14, BH=32 + 2 + 12, rtop=3,
             shadow=(20, 0.6 if dark else 0.28, 0.08, 6, (20, 10, 14)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (3 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (3 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 7, x1 - x0, 3, hexp(SALMON, a)), rect(x0, by0 + TT - 3, x1 - x0, 2, hexp(BLUE, a))]
        if nn == 'topleft':
            out += hook(bx0 + 8, by0 + 6, 1.5, (150, 128, 134), a) + hook(bx0 + 26, by0 + 10, 1.0, (150, 128, 134), a) + [path(star(bx0 + 34, by0 + 9, 4.5, 4, 0.35), hexp(GOLD, a))]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=3, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp(BLACK if active else (78, 72, 76))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 1
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = RED if kind == 'close' else (GOLD if kind in ('maximize', 'restore') else BLUE)
        r = 9.5 if (hov or prs) else 8.5
        return '\n'.join([f'<path d="{star(cx, cy, r, 8, 0.62)}" style="fill:{hx(OFF)};fill-opacity:{op}"/>',
                          f'<circle cx="{cx}" cy="{cy}" r="{r * 0.5:.2f}" style="fill:{hx(col)};fill-opacity:{op}"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Center'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A black title bar with hooked thorns, a gold spark and salmon and blue lines; spiked buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.thornwork.{P['key']}.desktop", P['name'], 'A gothic anime fighter HUD: thorn filigree, salmon lifebars, blue tension and gold blackletter.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(OFF if P is REQ else BLACK), hx(SALMON), 'Thornwork', 'the duel begins', 'UnifrakturCook', 'bar', letter=2, weight='Font.Bold', size=84))

install_widget(HERE, PKG, 'org.kde.thornwork.tension')
write_env(ROOT, 'Thornwork', 'thornwork', VARIANTS, 'requiem', 'dark=requiem light=parchment',
          lambda P: P['plasma'], widgets='org.kde.thornwork.tension@120,100,480,380',
          extra={'WM_FONT': 'UnifrakturCook,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
