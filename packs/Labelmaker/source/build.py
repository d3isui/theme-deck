"""Labelmaker — the tidiest bedroom on the street, where everything has a label: strips of embossed label tape in
black, orange and purple with raised white letters, ruler ticks, graph paper and a flash of red sock.
Light 'Tidy' and dark 'Lightsout'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ORANGE, PURPLE, RED, TAPE, EMB, BLUE = (245, 158, 56), (112, 56, 150), (232, 56, 44), (30, 26, 32), (250, 248, 240), (30, 110, 190)
TIDY = dict(key='tidy', label='Tidy (light)', id='LabelmakerTidy', name='Labelmaker Tidy', plasma='LabelmakerTidy',
    win=(250, 248, 242), view=(255, 255, 252), surf=(238, 236, 228), header=(244, 242, 234), text=(34, 28, 40), muted=(110, 104, 120),
    accent=PURPLE, selbg=PURPLE, seltext=(255, 255, 255), link=(30, 100, 190), visited=(110, 56, 150), pos=(40, 130, 60),
    neu=(200, 120, 0), neg=(210, 40, 36), hover=PURPLE, comp_bg=(36, 26, 48), comp_text=(250, 248, 242), icons='breeze',
    solid='#eef0ea', line=TAPE)
LIGHTSOUT = dict(key='lightsout', label='Lightsout (dark)', id='LabelmakerLightsout', name='Labelmaker Lightsout', plasma='LabelmakerLightsout',
    win=(36, 26, 48), view=(26, 18, 36), surf=(52, 38, 68), header=(44, 32, 58), text=(246, 240, 250), muted=(180, 166, 200),
    accent=ORANGE, selbg=(132, 72, 172), seltext=(255, 255, 255), link=(130, 190, 250), visited=(210, 170, 240), pos=(120, 210, 120),
    neu=ORANGE, neg=(250, 96, 80), hover=(132, 72, 172), comp_bg=(250, 248, 242), comp_text=(34, 28, 40), icons='breeze-dark',
    solid='#2a1838', line=(14, 10, 20))
VARIANTS = (TIDY, LIGHTSOUT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is LIGHTSOUT:
        ansi = [((66, 54, 84), (140, 128, 160)), ((250, 96, 80), (255, 150, 136)), ((120, 210, 120), (170, 236, 170)), ((245, 158, 56), (252, 200, 130)),
                ((130, 190, 250), (180, 216, 255)), ((190, 130, 230), (220, 180, 246)), ((90, 210, 220), (160, 236, 240)), ((228, 222, 236), (255, 255, 255))]
    else:
        ansi = [((34, 28, 40), (110, 104, 120)), ((210, 40, 36), (232, 80, 70)), ((40, 130, 60), (60, 156, 80)), ((196, 116, 0), (220, 146, 30)),
                ((30, 100, 190), (60, 130, 216)), ((112, 56, 150), (140, 86, 180)), ((0, 128, 150), (20, 156, 176)), ((190, 186, 196), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

GLYPHS = [(0, 3), (4, 2), (7, 3), (11, 1.4), (14, 3)]   # raised 'letters' (offset, width) repeating every 24 px
def tape(x, y, w_, h, col, a=1.0, period=24, glyphs=True, notch=False):
    """a strip of embossed label tape: raised white blocks for letters, a lighter top edge and an optional cut end"""
    out = [rect(x, y, w_ - (h / 2 if notch else 0), h, hexp(col, a)), rect(x, y, w_ - (h / 2 if notch else 0), 1, hexp((255, 255, 255), 0.25 * a))]
    if notch:
        e = x + w_ - h / 2
        out.append(path(f'M{e},{y} L{e + h / 2},{y} L{e},{y + h / 2} L{e + h / 2},{y + h} L{e},{y + h} Z', hexp(col, a)))
    if glyphs:
        k = x
        while k < x + w_ - (h if notch else 0) - 0.01:
            for o, gw in GLYPHS:
                gx = k + 4 + o
                if gx + gw <= x + w_ - (h if notch else 2):
                    out.append(rect(gx, y + h * 0.28, gw, h * 0.44, hexp(EMB, 0.92 * a)))
            k += period
    return out
def ruler(x, y, w_, col, a=1.0):
    """ruler ticks hanging off a base line; period 24 (long tick every 12)"""
    out = [rect(x, y, w_, 1, hexp(col, a))]
    k = 0
    while k < w_ - 0.01:
        out.append(rect(x + k, y + 1, 1, 6 if k % 12 == 0 else 3, hexp(col, a)))
        k += 4
    return out

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is LIGHTSOUT
    L = hexp(TAPE if not dark else (14, 10, 20), 1)
    RC = (150, 140, 160) if not dark else (120, 100, 140)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += tape(x, y + 6, w_, 11, ORANGE)
        if n == 'topleft': out += tape(x + 14, y + 6, w_ - 14, 11, ORANGE, glyphs=False) + [rect(x + 10, y + 6, 4, 11, hexp(RED))]
        if n == 'topright': out += tape(x, y + 6, w_ - 6, 11, ORANGE, glyphs=False, notch=True)
        if n == 'bottom': out += ruler(x, y + h_ - 13, w_, RC)
        if n == 'bottomleft': out += ruler(x + 12, y + h_ - 13, w_ - 12, RC)
        if n == 'bottomright': out += ruler(x, y + h_ - 13, w_ - 12, RC)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.98), line=L, lw=2, margins=m, extra=ex,
                               shadow=(14, r, 0.55 if dark else 0.22, 5, (30, 20, 50)))
    return dict(
        dialog=box(6, 24, (24, 28, 24, 24)),
        header=dict(header=dict(borders=(16, 22, 16, 3), C=24, r=(6, 6, 0, 0), fill=cls('Background', 0.97), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else [], margins=(18, 26, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), C=24, r=(0, 0, 6, 6), fill=cls('Background', 0.97), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x + (6 if n == 'bottomleft' else 0), y, w_ - (6 if n in ('bottomleft', 'bottomright') else 0), 1, hexp(RC))] if n.startswith('top') or n == 'top' else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 12, 14, 12), r=6, fill=cls('Background', 0.96), line=L, lw=2, margins=(14, 5, 14, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 3, hexp(ORANGE))] if n == 'top' else [], shadow=(12, 6, 0.5 if dark else 0.2, 3, (30, 20, 50))),
        tooltip=dict(borders=(10, 10, 10, 10), r=4, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(8, 26, (28, 30, 28, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.18)), focus=dict(r=3, line=hexp(ORANGE), lw=2),
                      selected=dict(r=3, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets an orange tag with a purple strip of tape under it
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(ORANGE, 0.4 if not dark else 0.3), line=hexp(TAPE if not dark else ORANGE), lw=1.6, extra=pill_extra(side, hexp(PURPLE if not dark else (190, 130, 230)), 4, 3)),
            'hover': dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(ORANGE, 0.2)),
            'attention': dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(RED, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(ORANGE, 0.9), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Embossed label tape, ruler ticks and a red stripe.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = EMB, (150, 144, 156)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is LIGHTSOUT
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 50, TRW=24 + 14, BH=32 + 2 + 12, rtop=4,
             shadow=(20, 0.55 if dark else 0.24, 0.08, 6, (30, 20, 50)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (4 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (4 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 4, x1 - x0, 3, hexp(ORANGE, a)), rect(x0, by0 + TT - 1, x1 - x0, 1, hexp(PURPLE, a))]
        if nn == 'topleft':
            out += [rect(bx0 + 12, by0 + 9, 4, 14, hexp(RED, a))] + tape(bx0 + 16, by0 + 9, 34, 14, ORANGE, a, notch=True)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, dark=dark: hexp(TAPE if not dark else (14, 10, 20), 1 if act else 0.45), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp(TAPE if active else (78, 72, 84))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = RED if kind == 'close' else (ORANGE if kind in ('maximize', 'restore') else (176, 120, 220))
        r = 8.5 if (hov or prs) else 7.5
        out = [f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" rx="3" style="fill:{hx(col)};fill-opacity:{op}"/>',
               f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="1.4" rx="0.7" style="fill:#ffffff;fill-opacity:{0.35 * op}"/>']
        gs = f'stroke:{hx(EMB)};stroke-opacity:{op};stroke-width:2;fill:none;stroke-linecap:square'
        if kind == 'close': out.append(f'<path d="M{cx - 3},{cy - 3} L{cx + 3},{cy + 3} M{cx + 3},{cy - 3} L{cx - 3},{cy + 3}" style="{gs}"/>')
        elif kind in ('maximize', 'restore'): out.append(f'<rect x="{cx - 3}" y="{cy - 3}" width="6" height="6" style="{gs}"/>')
        else: out.append(f'<path d="M{cx - 3.5},{cy + 2} L{cx + 3.5},{cy + 2}" style="{gs}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 5, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A black label-tape title bar with an orange strip of embossed tape; key-cap buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.labelmaker.{P['key']}.desktop", P['name'], 'Embossed label tape in black, orange and purple, with ruler ticks.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(TAPE if P is TIDY else EMB), hx(ORANGE), 'LABELMAKER', 'a place for everything', 'Rubik Mono One', 'bar', letter=6, size=48))

install_widget(HERE, PKG, 'org.kde.labelmaker.tape')
write_env(ROOT, 'Labelmaker', 'labelmaker', VARIANTS, 'tidy', 'light=tidy dark=lightsout',
          lambda P: P['plasma'], widgets='org.kde.labelmaker.tape@120,100,460,400',
          extra={'WM_FONT': 'Rubik Mono One,9,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
