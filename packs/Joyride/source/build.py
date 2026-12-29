"""Joyride — a cartoon band's dune buggy: woodland camo, chunky ink outlines, red spray paint, tail lights.
Light 'Spray' (white paper, a camo stripe, a red tag) and dark 'Camo' (the whole bar painted in olive camo)."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, INKC = (220, 48, 38), (18, 22, 14)
SPRAY = dict(key='spray', label='Spray (light)', id='JoyrideSpray', name='Joyride Spray', plasma='JoyrideSpray',
    win=(250, 250, 244), view=(255, 255, 252), surf=(236, 240, 226), header=(244, 246, 236), text=(20, 24, 16), muted=(100, 108, 92),
    accent=(66, 124, 50), selbg=(66, 124, 50), seltext=(255, 255, 255), link=(40, 110, 60), visited=(150, 60, 110), pos=(52, 130, 50),
    neu=(214, 150, 20), neg=(214, 46, 36), hover=(66, 124, 50), comp_bg=(30, 40, 26), comp_text=(236, 242, 222), icons='breeze',
    solid='#f1f2ea', camo=[(196, 214, 170), (134, 168, 104), (78, 112, 60), (44, 66, 36)])
CAMO = dict(key='camo', label='Camo (dark)', id='JoyrideCamo', name='Joyride Camo', plasma='JoyrideCamo',
    win=(30, 40, 26), view=(22, 30, 19), surf=(44, 58, 36), header=(36, 48, 30), text=(236, 242, 222), muted=(150, 166, 130),
    accent=(116, 176, 78), selbg=(116, 176, 78), seltext=(16, 22, 12), link=(150, 210, 100), visited=(230, 150, 170), pos=(130, 200, 90),
    neu=(236, 190, 60), neg=(238, 70, 56), hover=(116, 176, 78), comp_bg=(250, 250, 244), comp_text=(20, 24, 16), icons='breeze-dark',
    solid='#233320', camo=[(40, 54, 33), (52, 72, 40), (32, 44, 27), (64, 86, 46)])
VARIANTS = (SPRAY, CAMO)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CAMO:
        ansi = [((50, 64, 42), (110, 126, 96)), ((238, 70, 56), (250, 120, 100)), ((130, 200, 90), (170, 224, 130)), ((236, 190, 60), (248, 214, 120)),
                ((110, 150, 200), (150, 186, 226)), ((210, 120, 170), (232, 160, 200)), ((100, 190, 170), (140, 216, 200)), ((214, 222, 200), (250, 252, 244))]
    else:
        ansi = [((20, 24, 16), (100, 108, 92)), ((200, 40, 30), (228, 70, 56)), ((52, 120, 40), (76, 150, 60)), ((176, 120, 0), (206, 150, 20)),
                ((40, 80, 150), (66, 108, 180)), ((150, 50, 110), (180, 80, 140)), ((20, 120, 110), (40, 150, 136)), ((200, 204, 190), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ woodland camo on a 48 px repeat
CP = 48
def _blob(cx, cy, r, rnd):
    n = 11; pts = []; stretch = rnd.uniform(1.2, 2.0); tilt = rnd.uniform(-0.6, 0.6)
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.25, 0.25)
        rr = r * rnd.uniform(0.45, 1.3)
        px, py = rr * math.cos(a) * stretch, rr * math.sin(a) * 0.8
        pts.append((cx + px * math.cos(tilt) - py * math.sin(tilt), cy + px * math.sin(tilt) + py * math.cos(tilt)))
    # rounded: quadratic curves through midpoints
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f'M{mids[-1][0]:.2f},{mids[-1][1]:.2f} ' + ' '.join(f'Q{pts[i][0]:.2f},{pts[i][1]:.2f} {mids[i][0]:.2f},{mids[i][1]:.2f}' for i in range(n)) + ' Z'
    return d
def _camo_layers(seed=7):
    rnd = random.Random(seed); L = []
    for layer, (count, r0, r1) in enumerate(((6, 5, 9), (6, 4, 7), (5, 2.5, 5))):
        L.append([(rnd.uniform(0, CP), rnd.uniform(0, CP), rnd.uniform(r0, r1), rnd.random()) for _ in range(count)])
    return L
LAYERS = _camo_layers()
def camo(cols, ox, oy, x, y, w_, h_, a=1.0):
    """camo filling the box (x, y, w_, h_), with the pattern's origin at (ox, oy); shapes get clipped to the box"""
    out = [rect(x, y, w_, h_, hexp(cols[0], a))]
    for li, blobs in enumerate(LAYERS):
        col = cols[li + 1]
        for bx, by, r, s in blobs:
            for kx in range(-2, int(w_ // CP) + 3):
                for ky in range(-2, int(h_ // CP) + 3):
                    cx, cy = ox + bx + kx * CP, oy + by + ky * CP
                    if cx + 2 * r < x or cx - 2 * r > x + w_ or cy + 2 * r < y or cy - 2 * r > y + h_: continue
                    out.append(clip_shape(path(_blob(cx, cy, r, random.Random(int(s * 1e6))), hexp(col, a)), x, y, w_, h_, tol=0))
    return [o for o in out if o]

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def drip(x, y, s, paint):
    """a spray splat with two drips"""
    return [path(f'M{x},{y} q{3*s},{-2*s} {6*s},0 q{1*s},{2*s} 0,{3*s} l{-0.6*s},{4*s} q{-0.6*s},{1.2*s} {-1.2*s},0 l{-0.3*s},{-3*s} '
                 f'q{-1.2*s},{0.6*s} {-2.4*s},0 l{-0.4*s},{2*s} q{-0.6*s},{1*s} {-1.2*s},0 Z', paint)]
def look_for(P):
    dark = P is CAMO
    lw = 2.5
    def stripe_top(n, x, y, w_, h_):   # a camo stripe just under the top outline
        return camo(P['camo'], x, y + 3, x, y + 3, w_, 6) if n == 'top' else []
    def tag(n, x, y, w_, h_):          # a little red spray splat in the top-right corner
        return drip(x + w_ - 13, y + 5, 1.2, hexp(RED, 0.9)) if n == 'topright' else []
    if dark:
        def panel_camo(n, x, y, w_, h_):
            if n == 'center': return camo(P['camo'], x, y, x, y, w_, h_)
            if n == 'left': return camo(P['camo'], x + w_ - CP, y, x + lw, y, w_ - lw, h_)
            if n == 'right': return camo(P['camo'], x, y, x, y, w_ - lw, h_)
            return []
        panel = dict(borders=(14, 6, 14, 6), r=6, C=CP, tile_center=True, fill=hexp(P['camo'][0]), line=hexp(INKC), lw=lw,
                     margins=(12, 4, 12, 4), extra=panel_camo, shadow=(14, 6, 0.5, 3, (0, 0, 0)))
    else:
        def stripe_bottom(n, x, y, w_, h_):
            return camo(P['camo'], x, y + h_ - 7, x, y + h_ - 7, w_, 3) if n == 'bottom' else []   # a thin hem, clear of the icons
        panel = dict(borders=(16, 12, 16, 12), r=12, C=CP, fill=cls('Background', 0.98), line=hexp(INKC), lw=lw, margins=(12, 4, 12, 8),
                     extra=stripe_bottom, shadow=(14, 12, 0.22, 3, (20, 30, 10)))
    card = lambda r, m: dict(borders=(16, 16, 16, 16), r=r, C=CP, fill=cls('Background', 0.99), line=hexp(INKC if not dark else (8, 10, 6)), lw=lw,
                             margins=m, extra=chain(stripe_top, tag), shadow=(18, r, 0.45 if dark else 0.2, 4, (10, 16, 6)))
    return dict(
        dialog=card(12, (18, 20, 18, 18)),
        header=dict(header=dict(borders=(14, 14, 14, 2), r=(12, 12, 0, 0), C=CP, fill=cls('Background', 0.97), line=hexp(INKC), lw=lw, line_sides='ltr',
                                extra=stripe_top, margins=(16, 16, 16, 12)),
                    footer=dict(borders=(14, 2, 14, 14), r=(0, 0, 12, 12), fill=cls('Background', 0.97), line=hexp(INKC), lw=lw, line_sides='lbr',
                                margins=(16, 12, 16, 16))),
        panel=panel,
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.98), line=hexp(INKC), lw=2, margins=(12, 7, 12, 7)),
        widget=card(14, (22, 22, 22, 20)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.16)), focus=dict(r=6, line=cls('Highlight'), lw=2),
                      selected=dict(r=6, fill=cls('Highlight', 0.4)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.5))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp((255, 255, 255), 0.16) if dark else cls('Highlight', 0.16),
                          line=hexp(INKC) if not dark else None, lw=1.5, extra=pill_extra(side, hexp(RED), 3, 3)),
            'hover': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp((255, 255, 255), 0.12) if dark else cls('Highlight', 0.12)),
            'attention': dict(borders=task_borders(side, 12, 10), r=8, fill=cls('NeutralText', 0.45)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, INK(0.35), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Camo, chunky ink outlines and a red spray tag.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a camo roof stripe, a star badge; tail-light buttons
def star(cx, cy, r, col, a):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.42
        pts.append(f'{cx + rr * math.cos(ang):.2f},{cy + rr * math.sin(ang):.2f}')
    return f'<polygon points="{" ".join(pts)}" style="fill:{hx(col)};fill-opacity:{a}"/>'
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is CAMO
    TT, PL = 38, 24
    g = dict(PL=PL, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=PL + 48, TRW=24 + 12, BH=32 + 2 + 12, rtop=10, C=CP,
             shadow=(24, 0.55 if dark else 0.22, 0.1, 6, (10, 16, 6)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.55
        cols = P['camo'] if active else [mix(c, P['win'], 0.55) for c in P['camo']]
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (8 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (8 if nn == 'topright' and not mx_ else 0)
            ox = bx0 + bw - CP if nn == 'topleft' else x0
            out += camo(cols, ox, by0, x0, by0 + 2, x1 - x0, 10)
            out.append(rect(x0, by0 + 12, x1 - x0, 2, hexp(INKC, a)))
        if nn == 'topleft':
            cx, cy = bx0 + 16, by0 + 25
            out.append(f'<circle cx="{cx}" cy="{cy}" r="9" style="fill:{hx(P["camo"][2] if not dark else (116, 176, 78))};fill-opacity:{a};stroke:{hx(INKC)};stroke-width:1.5"/>')
            out.append(star(cx, cy + 0.5, 6.5, (255, 255, 255) if not dark else INKC, a))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act: hexp(INKC if act else mix(INKC, (128, 128, 128), 0.5)), rtop=10, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        glass = (150, 150, 140) if dim else ((255, 90, 70) if hov else ((170, 30, 24) if prs else RED))
        G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'maximize': f'M{cx},{cy-3.5} L{cx},{cy+3.5} M{cx-3.5},{cy} L{cx+3.5},{cy}',
             'restore': f'M{cx-3.5},{cy} L{cx+3.5},{cy}', 'minimize': f'M{cx-3.5},{cy} L{cx+3.5},{cy}'}.get(kind)
        out = [f'<circle cx="{cx}" cy="{cy}" r="9" style="fill:{hx(INKC)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="6.8" style="fill:{hx(glass)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="4.2" style="fill:none;stroke:#000000;stroke-opacity:{0.25*op};stroke-width:1"/>',
               f'<ellipse cx="{cx-2.4}" cy="{cy-2.8}" rx="2" ry="1.3" style="fill:#ffffff;fill-opacity:{0.6*op}"/>']
        if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:#ffffff;stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (13, 1), (16, 16), 24, 24, 24, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A camo roof stripe and a star badge; tail-light buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.joyride.{P['key']}.desktop", P['name'], 'Woodland camo, ink outlines and red spray paint.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text']), hx(RED), 'joyride', 'warming up the engine', 'Permanent Marker', 'dots', letter=2, size=60))

install_widget(HERE, PKG, 'org.kde.joyride.dash')
write_env(ROOT, 'Joyride', 'joyride', VARIANTS, 'spray', 'light=spray dark=camo day=spray night=camo',
          lambda P: P['plasma'], widgets='org.kde.joyride.dash@120,100,440,300',
          extra={'WM_FONT': 'Permanent Marker,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
