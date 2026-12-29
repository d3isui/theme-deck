"""Culdesac — a scrappy cartoon summer at the end of the street: a flat, bright-blue sky, wobbly hand-drawn ink lines,
a cinder block, an old tyre, a rattling shopping cart and jawbreakers the size of your fist.
Light 'Summer' and dark 'Streetlight' (the same street after dinner)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
SKY, INKC, RED, YEL, GRN, TIRE, BLOCK = (40, 150, 230), (24, 20, 30), (226, 40, 40), (255, 214, 40), (120, 200, 60), (120, 100, 190), (130, 140, 190)
SUMMER = dict(key='summer', label='Summer (light)', id='CuldesacSummer', name='Culdesac Summer', plasma='CuldesacSummer',
    win=(250, 250, 244), view=(255, 255, 252), surf=(232, 240, 248), header=(240, 246, 252), text=INKC, muted=(96, 100, 120),
    accent=(200, 30, 30), selbg=SKY, seltext=(255, 255, 255), link=(20, 100, 200), visited=(110, 60, 160), pos=(50, 140, 30),
    neu=(190, 130, 0), neg=(200, 30, 30), hover=SKY, comp_bg=(20, 34, 70), comp_text=(240, 246, 252), icons='breeze',
    solid='#2896e6', line=INKC)
STREET = dict(key='streetlight', label='Streetlight (dark)', id='CuldesacStreetlight', name='Culdesac Streetlight', plasma='CuldesacStreetlight',
    win=(22, 34, 66), view=(14, 24, 50), surf=(34, 50, 90), header=(28, 42, 78), text=(244, 246, 250), muted=(160, 176, 210),
    accent=YEL, selbg=(60, 140, 230), seltext=(255, 255, 255), link=(140, 200, 255), visited=(200, 170, 240), pos=(150, 220, 90),
    neu=YEL, neg=(255, 90, 80), hover=(60, 140, 230), comp_bg=(250, 250, 244), comp_text=INKC, icons='breeze-dark',
    solid='#16244a', line=(236, 240, 250))
VARIANTS = (SUMMER, STREET)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is STREET:
        ansi = [((50, 64, 100), (120, 134, 170)), ((255, 96, 90), (255, 150, 140)), ((150, 220, 90), (190, 236, 150)), ((255, 214, 40), (255, 232, 140)),
                ((90, 160, 250), (150, 196, 255)), ((200, 130, 230), (226, 180, 244)), ((80, 210, 220), (150, 236, 240)), ((220, 226, 240), (255, 255, 255))]
    else:
        ansi = [((24, 20, 30), (96, 100, 120)), ((200, 30, 30), (226, 60, 56)), ((50, 140, 30), (70, 166, 50)), ((180, 120, 0), (206, 150, 10)),
                ((20, 90, 200), (50, 120, 226)), ((130, 50, 170), (160, 80, 200)), ((0, 130, 150), (20, 156, 176)), ((190, 194, 206), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

WP = 16
def wob_h(x, y, w_, col, sw=2.2, amp=0.9):
    """a wobbly hand-inked horizontal line (one lazy wave per 16 px)"""
    d, k = f'M{x},{y}', x
    while k < x + w_ - 0.01:
        d += f' Q{k + WP * 0.3},{y - amp} {k + WP * 0.5},{y + 0.2} T{k + WP},{y}'; k += WP
    return f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-width:{sw};stroke-linecap:round"/>'
def wob_v(x, y, h_, col, sw=2.2, amp=0.9):
    d, k = f'M{x},{y}', y
    while k < y + h_ - 0.01:
        d += f' Q{x + amp},{k + WP * 0.3} {x - 0.2},{k + WP * 0.5} T{x},{k + WP}'; k += WP
    return f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-width:{sw};stroke-linecap:round"/>'
def inked(col, inset=3, r=10, sw=2.2):
    """wobbly ink outline drawn by the tiles themselves: waves on the edges, a hand-drawn bend at each corner"""
    def ex(n, x, y, w_, h_):
        if n == 'top': return [wob_h(x, y + inset, w_, col, sw)]
        if n == 'bottom': return [wob_h(x, y + h_ - inset, w_, col, sw)]
        if n == 'left': return [wob_v(x + inset, y, h_, col, sw)]
        if n == 'right': return [wob_v(x + w_ - inset, y, h_, col, sw)]
        if n in ('topleft', 'topright', 'bottomleft', 'bottomright'):
            L = x + inset if 'left' in n else x + w_ - inset
            T = y + inset if n.startswith('top') else y + h_ - inset
            ex_ = x + w_ if 'left' in n else x; ey = y + h_ if n.startswith('top') else y
            sx = 1 if 'left' in n else -1; sy = 1 if n.startswith('top') else -1
            return [f'<path d="M{ex_},{T} L{L + sx * r},{T + 0.6 * sy} Q{L - 0.8 * sx},{T - 0.5 * sy} {L},{T + sy * r} L{L + 0.4 * sx},{ey}" style="fill:none;stroke:{hx(col)};stroke-width:{sw};stroke-linecap:round"/>']
        return []
    return ex
def jawbreaker(cx, cy, r, col, a=1.0, ink=INKC):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{a};stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1.4"/>',
            f'<path d="M{cx - r * 0.7},{cy + r * 0.2} Q{cx},{cy - r * 0.5} {cx + r * 0.7},{cy + r * 0.2}" style="fill:none;stroke:#ffffff;stroke-opacity:{0.55 * a};stroke-width:{r * 0.25:.2f}"/>',
            f'<circle cx="{cx - r * 0.35:.2f}" cy="{cy - r * 0.4:.2f}" r="{r * 0.18:.2f}" style="fill:#ffffff;fill-opacity:{0.85 * a}"/>']
def cinder(x, y, w_, h, a=1.0):
    return [f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" style="fill:{hx(BLOCK)};fill-opacity:{a};stroke:{hx(INKC)};stroke-opacity:{a};stroke-width:1.4"/>',
            f'<rect x="{x + w_ * 0.14:.2f}" y="{y + h * 0.3:.2f}" width="{w_ * 0.28:.2f}" height="{h * 0.45:.2f}" style="fill:{hx(INKC)};fill-opacity:{0.75 * a}"/>',
            f'<rect x="{x + w_ * 0.58:.2f}" y="{y + h * 0.3:.2f}" width="{w_ * 0.28:.2f}" height="{h * 0.45:.2f}" style="fill:{hx(INKC)};fill-opacity:{0.75 * a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is STREET
    INK = P['line']
    NONE = hexp(INK, 0.0)
    def bits(n, x, y, w_, h_):
        if n == 'topright': return jawbreaker(x + w_ - 12, y + 12, 5, RED)
        if n == 'bottomleft': return cinder(x + 6, y + h_ - 15, 13, 9)
        return []
    box = lambda r, b, m: dict(borders=(b,) * 4, C=WP, r=r, fill=cls('Background', 0.98), line=NONE, lw=0.1, margins=m,
                               extra=chain(inked(INK, 3, r), bits), shadow=(10, r, 0.5 if dark else 0.2, 5, (0, 20, 60)))
    return dict(
        dialog=box(10, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), C=WP, r=(10, 10, 0, 0), fill=cls('Background', 0.97), line=NONE, lw=0.1, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (inked(INK, 3, 10)(n, x, y, w_, h_) if n.startswith('top') or n in ('left', 'right') else []) + ([wob_h(x, y + h_ - 1.5, w_, INK, 2)] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), C=WP, r=(0, 0, 10, 10), fill=cls('Background', 0.97), line=NONE, lw=0.1, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: (inked(INK, 3, 10)(n, x, y, w_, h_) if n.startswith('bottom') or n in ('left', 'right') else []) + ([wob_h(x, y + 1.5, w_, INK, 2)] if n.startswith('top') else []), margins=(18, 14, 18, 18))),
        panel=dict(borders=(16, 12, 16, 12), C=WP, r=10, fill=cls('Background', 0.97), line=NONE, lw=0.1, margins=(16, 5, 16, 5),
                   extra=inked(INK, 3, 10, 2), shadow=(10, 10, 0.45 if dark else 0.18, 4, (0, 20, 60))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.98), line=hexp(INK), lw=1.8, margins=(12, 7, 12, 7)),
        widget=box(10, 22, (26, 26, 26, 24)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.18)), focus=dict(r=6, line=hexp(INK), lw=1.5),
                      selected=dict(r=6, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app gets a squiggly underline in jawbreaker red
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(YEL, 0.35 if not dark else 0.22),
                          extra=lambda n, x, y, w_, h_, side=side: [wob_h(x, (y + h_ - 4) if side != 't' else y + 4, w_, RED, 3, 1.4)] if n == ('bottom' if side != 't' else 'top') else []),
            'hover': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(YEL, 0.18 if not dark else 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(RED, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(TIRE, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Wobbly ink outlines, a jawbreaker and a cinder block.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is STREET
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 50, TRW=24 + 14, BH=32 + 2 + 12, rtop=10,
             shadow=(14, 0.5 if dark else 0.22, 0.06, 6, (0, 20, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (10 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (10 if nn == 'topright' and not mx_ else 0)
            out.append(wob_h(x0, by0 + TT - 2, x1 - x0, P['line'], 2.2).replace('style="', f'style="stroke-opacity:{a};'))
        if nn == 'topleft':   # a little shopping cart: a wire basket and two wheels
            cx, cy = bx0 + 14, by0 + 9
            out.append(f'<path d="M{cx - 4},{cy} L{cx},{cy} L{cx + 4},{cy + 13} L{cx + 24},{cy + 13} L{cx + 28},{cy + 3} L{cx + 1},{cy + 3}" style="fill:none;stroke:{hx(P["line"])};stroke-opacity:{a};stroke-width:1.8;stroke-linejoin:round"/>')
            for k in range(4): out.append(f'<path d="M{cx + 6 + k * 5.5},{cy + 3} L{cx + 7 + k * 5.2},{cy + 13}" style="stroke:{hx(P["line"])};stroke-opacity:{0.7 * a};stroke-width:1"/>')
            out += [f'<circle cx="{cx + 8}" cy="{cy + 17}" r="2.4" style="fill:{hx(TIRE)};fill-opacity:{a}"/>', f'<circle cx="{cx + 22}" cy="{cy + 17}" r="2.4" style="fill:{hx(TIRE)};fill-opacity:{a}"/>']
            out += jawbreaker(cx + 16, cy - 0.5, 4, YEL, a) + jawbreaker(cx + 24, cy + 0.5, 3.5, GRN, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.9 if act else 0.35), rtop=10, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        col = RED if kind == 'close' else (YEL if kind in ('maximize', 'restore') else GRN)
        r = 7.5 if (hov or prs) else 6.5
        return '\n'.join(jawbreaker(cx, cy + (1 if prs else 0), r, col, op, P['line'] if dark else INKC))
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (58, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A rattling cart of jawbreakers by the title over a wobbly ink line; jawbreaker buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.culdesac.{P['key']}.desktop", P['name'], 'Flat blue sky, wobbly ink, a cinder block, an old tyre and jawbreakers.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(RED if P is SUMMER else YEL), hx((255, 255, 255)), 'Culdesac', 'a scheme is brewing', 'Gochi Hand', 'bar', letter=2, size=84))

install_widget(HERE, PKG, 'org.kde.culdesac.jars')
write_env(ROOT, 'Culdesac', 'culdesac', VARIANTS, 'summer', 'light=summer dark=streetlight day=summer night=streetlight',
          lambda P: P['plasma'], widgets='org.kde.culdesac.jars@120,100,460,440',
          extra={'WM_FONT': 'Gochi Hand,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
