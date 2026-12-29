"""Monologue — a cartoon super-villain's volcano lair: a swirling purple cape with a scalloped hem, a gleaming white
dome striped with concentric lavender rings, acid green and a lot of talking. Dark 'Cape' and light 'Dome'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
CAPE, CAPE2, DOME, RING, ACID, INKC = (96, 44, 140), (60, 26, 96), (248, 246, 252), (150, 120, 196), (160, 214, 40), (16, 10, 22)
CAPEV = dict(key='cape', label='Cape (dark)', id='MonologueCape', name='Monologue Cape', plasma='MonologueCape',
    win=(28, 16, 40), view=(18, 10, 28), surf=(46, 28, 64), header=(38, 22, 54), text=(244, 240, 250), muted=(180, 160, 206),
    accent=ACID, selbg=(120, 70, 180), seltext=(255, 255, 255), link=(190, 236, 90), visited=(220, 180, 250), pos=ACID,
    neu=(250, 210, 90), neg=(255, 80, 100), hover=(120, 70, 180), comp_bg=DOME, comp_text=INKC, icons='breeze-dark',
    solid='#2a1640', line=RING)
DOMEV = dict(key='dome', label='Dome (light)', id='MonologueDome', name='Monologue Dome', plasma='MonologueDome',
    win=DOME, view=(255, 255, 255), surf=(234, 228, 244), header=(240, 236, 248), text=INKC, muted=(100, 84, 126),
    accent=(80, 140, 10), selbg=CAPE, seltext=(255, 255, 255), link=(70, 40, 150), visited=(120, 40, 120), pos=(60, 130, 10),
    neu=(170, 110, 0), neg=(190, 30, 50), hover=CAPE, comp_bg=(28, 16, 40), comp_text=(244, 240, 250), icons='breeze',
    solid='#8c70b8', line=CAPE)
VARIANTS = (CAPEV, DOMEV)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CAPEV:
        ansi = [((60, 44, 80), (130, 114, 156)), ((255, 90, 110), (255, 150, 164)), ((160, 214, 40), (200, 236, 120)), ((250, 210, 90), (252, 232, 160)),
                ((120, 130, 250), (176, 182, 255)), ((190, 120, 240), (220, 176, 250)), ((80, 210, 200), (150, 236, 228)), ((226, 220, 236), (255, 255, 255))]
    else:
        ansi = [((16, 10, 22), (100, 84, 126)), ((190, 30, 50), (216, 60, 76)), ((60, 130, 10), (80, 156, 30)), ((170, 110, 0), (200, 140, 10)),
                ((50, 60, 180), (80, 90, 206)), ((110, 50, 160), (140, 80, 190)), ((10, 120, 130), (30, 146, 156)), ((196, 188, 210), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

HP = 16
def hem(x, y, w_, col, a=1.0, d=5):
    """the cape's scalloped hem: a band with points hanging down, one per 16 px"""
    pd, k = f'M{x},{y}', x
    while k < x + w_ - 0.01:
        pd += f' L{k + HP / 2},{y + d} L{k + HP},{y}'; k += HP
    return path(pd + f' L{x + w_},{y - 2} L{x},{y - 2} Z', hexp(col, a))
def dome(cx, cy, r, a=1.0, ring=RING, white=DOME, ink=INKC):
    """a white dome striped with concentric rings"""
    out = [path(f'M{cx - r},{cy} A{r},{r} 0 0,1 {cx + r},{cy} Z', hexp(white, a))]
    for k in (0.78, 0.52, 0.26):
        out.append(f'<path d="M{cx - r * k:.2f},{cy} A{r * k:.2f},{r * k:.2f} 0 0,1 {cx + r * k:.2f},{cy}" style="fill:none;stroke:{hx(ring)};stroke-opacity:{a};stroke-width:{max(1, r * 0.11):.2f}"/>')
    out.append(f'<path d="M{cx - r},{cy} A{r},{r} 0 0,1 {cx + r},{cy} Z" style="fill:none;stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1.2"/>')
    out.append(rect(cx - r - 1, cy, 2 * r + 2, max(1.5, r * 0.18), hexp(ink, a)))
    return out

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is CAPEV
    L = hexp(INKC if not dark else (8, 4, 12), 1)
    HC = CAPE if not dark else CAPE2
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += [rect(x, y + 4, w_, 2, hexp(RING, 0.8)), rect(x, y + 8, w_, 1.2, hexp(RING, 0.5))]
        if n == 'bottom': out.append(hem(x, y + h_ - 10, w_, HC, 0.95))
        if n == 'bottomleft': out.append(hem(x + 4, y + h_ - 10, w_ - 4, HC, 0.95))
        if n == 'bottomright': out.append(hem(x, y + h_ - 10, w_ - 4, HC, 0.95))
        if n == 'topleft': out += dome(x + w_ - 2, y + 12, 7)
        return out
    box = lambda r, b, m: dict(borders=(b, b, b, b + 4), C=HP, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m, extra=ex,
                               shadow=(18, r, 0.55 if dark else 0.22, 5, (40, 0, 60)))
    return dict(
        dialog=box(8, 20, (22, 22, 22, 26)),
        header=dict(header=dict(borders=(16, 16, 16, 3), C=HP, r=(8, 8, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(ACID))] if n.startswith('bottom') else []), margins=(18, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 20), C=HP, r=(0, 0, 8, 8), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 3, hexp(ACID))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 24))),
        panel=dict(borders=(18, 12, 18, 12), r=12, fill=cls('Background', 0.96), line=L, lw=2, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 4, w_, 1.5, hexp(RING, 0.7))] if n == 'top' else [], shadow=(14, 12, 0.5 if dark else 0.2, 3, (40, 0, 60))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(10, 22, (26, 28, 26, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.18)), focus=dict(r=6, line=hexp(ACID), lw=1.5),
                      selected=dict(r=6, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is draped in cape purple with an acid trim
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=10, fill=hexp(CAPE, 0.45 if dark else 0.3), extra=pill_extra(side, hexp(ACID), 3, 3)),
            'hover': dict(borders=task_borders(side, 10, 9), r=10, fill=hexp(CAPE, 0.22 if dark else 0.15)),
            'attention': dict(borders=task_borders(side, 10, 9), r=10, fill=hexp(ACID, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(RING, 0.7), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'A scalloped cape hem, ring stripes and a striped dome.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is CAPEV
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 46, TRW=24 + 14, BH=32 + 2 + 12, rtop=8,
             shadow=(24, 0.6 if dark else 0.24, 0.08, 6, (40, 0, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (8 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (8 if nn == 'topright' and not mx_ else 0)
            out.append(hem(x0, by0 + TT - 7, x1 - x0, CAPE if not dark else (130, 70, 186), a, 5))
            out.append(rect(x0, by0 + TT - 2, x1 - x0, 2, hexp(ACID, a)))
        if nn == 'topleft':
            out += dome(bx0 + 30, by0 + TT - 11, 15, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(INKC if not dark else (8, 4, 12), 1 if act else 0.4), rtop=8, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 + 3
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # little striped domes; close and pointed-at ones ring in acid green
        ring = ACID if (kind == 'close' or hov or prs) else RING
        r = 9 if (hov or prs) else 8
        return '\n'.join(dome(cx, cy, r, op, ring, DOME, INKC))
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (54, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A striped dome over a scalloped cape hem; dome buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.monologue.{P['key']}.desktop", P['name'], 'Cape purple, a striped white dome, acid green and a lot of talking.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(DOME), hx(ACID), 'MONOLOGUE', 'the plan, which is a plan, is loading', 'Titan One', 'bar', letter=4, size=64))

install_widget(HERE, PKG, 'org.kde.monologue.scheme')
write_env(ROOT, 'Monologue', 'monologue', VARIANTS, 'cape', 'dark=cape light=dome',
          lambda P: P['plasma'], widgets='org.kde.monologue.scheme@120,100,480,460',
          extra={'WM_FONT': 'Titan One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
