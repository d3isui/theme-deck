"""Guardrail — the guardrail pragmatist: galvanized W-beam steel, hazard-striped end caps, yellow reflectors, road-sign
type and buttons that always show what they do. Nothing decorative that gets in the way. Light 'Galvanized' and dark
'Night Shift' (the same road in headlights)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
YELLOW, BLACK, RED = (255, 200, 0), (22, 22, 22), (204, 30, 30)
GALV = dict(key='galvanized', label='Galvanized (light)', id='GuardrailGalvanized', name='Guardrail Galvanized', plasma='GuardrailGalvanized',
    win=(226, 228, 228), view=(243, 244, 244), surf=(212, 215, 216), header=(219, 221, 222), text=(26, 28, 30), muted=(92, 96, 100),
    accent=(214, 160, 0), selbg=YELLOW, seltext=BLACK, link=(0, 84, 166), visited=(110, 60, 140), pos=(0, 128, 72),
    neu=(232, 120, 0), neg=RED, hover=(214, 160, 0), comp_bg=(30, 32, 34), comp_text=(232, 234, 236), icons='breeze',
    solid='#565b5f', ridge=(250, 251, 251), groove=(150, 156, 160))
NIGHT = dict(key='nightshift', label='Night Shift (dark)', id='GuardrailNightShift', name='Guardrail Night Shift', plasma='GuardrailNightShift',
    win=(31, 33, 35), view=(22, 24, 26), surf=(42, 45, 48), header=(36, 38, 41), text=(234, 236, 238), muted=(150, 154, 158),
    accent=YELLOW, selbg=YELLOW, seltext=BLACK, link=(120, 180, 255), visited=(200, 150, 230), pos=(80, 200, 120),
    neu=(255, 150, 40), neg=(255, 90, 80), hover=YELLOW, comp_bg=(226, 228, 228), comp_text=(26, 28, 30), icons='breeze-dark',
    solid='#1a1c1f', ridge=(74, 78, 82), groove=(12, 13, 14))
VARIANTS = (GALV, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((46, 49, 52), (120, 124, 128)), ((255, 90, 80), (255, 140, 130)), ((80, 200, 120), (140, 230, 170)), ((255, 200, 0), (255, 224, 110)),
                ((90, 150, 255), (150, 190, 255)), ((210, 130, 230), (230, 175, 245)), ((60, 200, 210), (130, 230, 235)), ((214, 216, 218), (255, 255, 255))]
    else:
        ansi = [((26, 28, 30), (92, 96, 100)), ((190, 28, 28), (226, 60, 56)), ((0, 120, 66), (30, 150, 90)), ((170, 120, 0), (205, 150, 0)),
                ((0, 84, 166), (40, 118, 200)), ((120, 50, 150), (150, 84, 180)), ((0, 120, 130), (30, 150, 160)), ((200, 202, 204), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: a W-beam rail with hazard end caps
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def _clip(poly, x0, y0, x1, y1):
    """Sutherland-Hodgman: clip a polygon to an axis-aligned box (QtSvg has no clipPath)"""
    def cut(pts, inside, inter):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            if inside(b):
                if not inside(a): out.append(inter(a, b))
                out.append(b)
            elif inside(a): out.append(inter(a, b))
        return out
    def ix(xc):
        return lambda a, b: (xc, a[1] + (b[1] - a[1]) * (xc - a[0]) / (b[0] - a[0]))
    def iy(yc):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (yc - a[1]) / (b[1] - a[1]), yc)
    for inside, inter in ((lambda p: p[0] >= x0, ix(x0)), (lambda p: p[0] <= x1, ix(x1)), (lambda p: p[1] >= y0, iy(y0)), (lambda p: p[1] <= y1, iy(y1))):
        poly = cut(poly, inside, inter)
        if not poly: return []
    return poly
def hazard(x, y, w_, h_, period=8):
    """yellow and black diagonal stripes, period 8 so tiled edges line up; clipped to the element"""
    out = [rect(x, y, w_, h_, hexp(YELLOW))]
    for k in range(-int(h_) - period, int(w_) + period, period):
        poly = _clip([(x + k, y + h_), (x + k + 4, y + h_), (x + k + 4 + h_, y), (x + k + h_, y)], x, y, x + w_, y + h_)
        if len(poly) >= 3:
            out.append(f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in poly)} Z" style="fill:{hx(BLACK)}"/>')
    return out
def rail_for(P):
    """the panel: two raised ridges along its length (stretch-safe: drawn as fractions of the thickness); hazard end caps"""
    def ex(n, x, y, w_, h_, horiz):
        out = []
        if horiz:
            if n.endswith('left') or n == 'left': out += hazard(x, y, w_, h_)
            if n.endswith('right') or n == 'right': out += hazard(x, y, w_, h_)
        else:
            if n.startswith('top') or n == 'top': out += hazard(x, y, w_, h_)
            if n.startswith('bottom') or n == 'bottom': out += hazard(x, y, w_, h_)
        return out
    def mk(horiz):
        return dict(borders=(12, 6, 12, 6) if horiz else (6, 12, 6, 12), r=0, fill=hexp(P['win']), line=hexp(P['groove']), lw=1,
                    extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_, horiz) + ridges(n, x, y, w_, h_, horiz),
                    margins=(16, 4, 16, 4) if horiz else (4, 16, 4, 16))
    def ridges(n, x, y, w_, h_, horiz):
        # the corrugation: a lit ridge and a shadowed groove on each side of the beam's centre line
        out = []
        if n == 'center':
            st = [(0, P['ridge'], 0.0), (0.22, P['ridge'], 0.55), (0.42, P['groove'], 0.35), (0.5, P['groove'], 0.5), (0.58, P['groove'], 0.35),
                  (0.78, P['ridge'], 0.55), (1, P['ridge'], 0.0)]
            d_, p_ = grad(x, y, x, y + h_, st) if horiz else grad(x, y, x + w_, y, st)
            out += [d_, rect(x, y, w_, h_, p_)]
        if horiz and n in ('top', 'bottom'):
            if n == 'top': out += [rect(x, y + 2, w_, 2, hexp(P['ridge'])), rect(x, y + 4, w_, 1, hexp(P['groove']))]
            else: out += [rect(x, y + h_ - 5, w_, 2, hexp(P['ridge'])), rect(x, y + h_ - 3, w_, 1, hexp(P['groove']))]
        if not horiz and n in ('left', 'right'):
            if n == 'left': out += [rect(x + 2, y, 2, h_, hexp(P['ridge'])), rect(x + 4, y, 1, h_, hexp(P['groove']))]
            else: out += [rect(x + w_ - 5, y, 2, h_, hexp(P['ridge'])), rect(x + w_ - 3, y, 1, h_, hexp(P['groove']))]
        return out
    return mk(True), mk(False)
def look_for(P):
    horiz, vert = rail_for(P)
    card = lambda m, band=False: dict(borders=(6, 8 if band else 4, 6, 4), r=0, fill=cls('Background', 0.99), line=INK(0.28), lw=1, margins=m,
                                      extra=(lambda n, x, y, w_, h_: [rect(x, y, w_, 4, hexp(YELLOW))] if n.startswith('top') else []) if band else None,
                                      shadow=(12, 0, 0.25, 3, (0, 0, 0)))
    return dict(
        dialog=card((16, 18, 16, 16), True),
        header=dict(header=dict(borders=(6, 8, 6, 2), r=0, fill=cls('Background', 0.99), line=INK(0.28), lw=1, line_sides='ltr', margins=(16, 18, 16, 12),
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 4, hexp(YELLOW))] if n.startswith('top') else []),
                    footer=dict(borders=(6, 2, 6, 6), r=0, fill=cls('Background', 0.99), line=INK(0.28), lw=1, line_sides='lbr', margins=(16, 12, 16, 16))),
        panel=horiz, panel_by_loc={'north': horiz, 'south': horiz, 'west': vert, 'east': vert, '': horiz},
        tooltip=card((10, 6, 10, 6)),
        widget=card((18, 20, 18, 16), True),
        viewitem=dict(borders=(3, 3, 3, 3), margins=(8, 4, 8, 4),
                      hover=dict(r=0, fill=INK(0.07)), focus=dict(r=0, line=INK(0.6), lw=1),
                      selected=dict(r=0, fill=cls('Highlight', 0.95)), **{'selected+hover': dict(r=0, fill=cls('Highlight'))}),
        task_pad=(4, 3),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 8, 7)),
            'focus': dict(borders=task_borders(side, 8, 7), fill=INK(0.06), extra=pill_extra(side, hexp(YELLOW), 4, 1)),
            'hover': dict(borders=task_borders(side, 8, 7), fill=INK(0.07)),
            'attention': dict(borders=task_borders(side, 8, 7), fill=cls('NeutralText', 0.35), extra=pill_extra(side, cls('NeutralText'), 4, 1)),
            'minimized': dict(borders=task_borders(side, 8, 7), extra=pill_extra(side, INK(0.3), 2, 2)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'A galvanized W-beam rail with hazard-striped end caps.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a steel beam title with a reflector; plain labelled buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NIGHT
    TT = 36
    g = dict(PL=18, PR=18, PT=12, PB=26, TT=TT, BORD=2, TLW=18 + 34, TRW=18 + 10, BH=26 + 2 + 6, rtop=0,
             shadow=(16, 0.55 if dark else 0.28, 0.3 if dark else 0.14, 4, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):   # the beam's ridges
            out += [rect(bx0, by0 + 6, bw, 2, hexp(P['ridge'], a)), rect(bx0, by0 + 8, bw, 1, hexp(P['groove'], a)),
                    rect(bx0, by0 + TT - 9, bw, 2, hexp(P['ridge'], a)), rect(bx0, by0 + TT - 7, bw, 1, hexp(P['groove'], a))]
        if nn == 'topleft':   # a yellow reflector on its bolt plate
            out += [f'<rect x="{bx0+10}" y="{by0+11}" width="20" height="14" rx="2" style="fill:{hx(P["groove"])};fill-opacity:{a}"/>',
                    f'<rect x="{bx0+13}" y="{by0+13}" width="14" height="10" rx="1.5" style="fill:{hx(YELLOW if active else P["muted"])}"/>',
                    f'<path d="M{bx0+14},{by0+14} L{bx0+19},{by0+14} L{bx0+14},{by0+19} Z" style="fill:#ffffff;fill-opacity:{0.55*a}"/>']
        if nn in ('topleft', 'top', 'topright') and not n.startswith('max-'):
            out.append(rect(bx0, by0 + TT - 1, bw, 1, hexp((0, 0, 0), 0.3 * a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['groove'] if act else P['muted'], 1 if act else 0.5), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.6 if dim else 1)
        close = kind == 'close'
        fill = YELLOW if (hov or prs) else (RED if close else P['view'])
        if prs: fill = mix(fill, (0, 0, 0), 0.15)
        ink = BLACK if (hov or prs) else ((255, 255, 255) if close else P['text'])
        G = {'close': f'M{cx-4},{cy-4} L{cx+4},{cy+4} M{cx+4},{cy-4} L{cx-4},{cy+4}', 'minimize': f'M{cx-4.5},{cy+3} L{cx+4.5},{cy+3}',
             'maximize': f'M{cx-4},{cy-4} L{cx+4},{cy-4} L{cx+4},{cy+4} L{cx-4},{cy+4} Z', 'restore': f'M{cx-4},{cy-1} L{cx+1},{cy-1} L{cx+1},{cy+4} L{cx-4},{cy+4} Z M{cx-1},{cy-4} L{cx+4},{cy-4} L{cx+4},{cy+1}',
             'keepabove': f'M{cx-4},{cy+2} L{cx},{cy-2} L{cx+4},{cy+2}', 'keepbelow': f'M{cx-4},{cy-2} L{cx},{cy+2} L{cx+4},{cy-2}',
             'alldesktops': f'M{cx-1.5},{cy} L{cx+1.5},{cy}', 'shade': f'M{cx-4},{cy-3} L{cx+4},{cy-3}',
             'help': f'M{cx},{cy+4} L{cx},{cy+4.5} M{cx},{cy+2} L{cx},{cy} L{cx+3},{cy-2} L{cx},{cy-4.5} L{cx-3},{cy-2.5}'}[kind]
        return '\n'.join([f'<rect x="1.5" y="1.5" width="{bw-3}" height="{bh-3}" rx="2" style="fill:{hx(fill)};fill-opacity:{op};stroke:{hx(P["groove"])};stroke-opacity:{op};stroke-width:1"/>',
                          f'<path d="{G}" style="fill:none;stroke:{hx(ink)};stroke-opacity:{op};stroke-width:2;stroke-linecap:square"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'),
               rc_layout(g, (6, 6), (12, 12), 24, 26, 24, 4, (40, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'A steel beam title with a reflector; plain buttons that always show their symbol')

for P in VARIANTS:
    lnf(PKG, f"org.kde.guardrail.{P['key']}.desktop", P['name'], 'Galvanized steel, hazard stripes, road-sign type.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((240, 242, 244)), hx(YELLOW), 'guardrail', 'checking clearances', 'Barlow Semi Condensed', 'bar', letter=4, weight='Font.Bold', size=48))

install_widget(HERE, PKG, 'org.kde.guardrail.tolerances')
write_env(ROOT, 'Guardrail', 'guardrail', VARIANTS, 'galvanized', 'light=galvanized dark=nightshift day=galvanized night=nightshift',
          lambda P: P['plasma'], widgets='org.kde.guardrail.tolerances@120,90,440,420',
          extra={'WM_FONT': 'Barlow Semi Condensed,12,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
