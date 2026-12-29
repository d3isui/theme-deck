"""Scenecore — two scene kids behind a DJ controller: hot pink and electric blue striped hair, fishnet, star stickers,
glossy arcade pads and a purple deck. Dark 'Rave' (black light, neon pads) and light 'Bubblegum' (lavender paper)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PINK, BLUE, PURP, YEL, INKC = (255, 86, 178), (40, 168, 255), (124, 96, 224), (255, 214, 40), (14, 12, 18)
RAVE = dict(key='rave', label='Rave (dark)', id='ScenecoreRave', name='Scenecore Rave', plasma='ScenecoreRave',
    win=(20, 16, 30), view=(13, 10, 20), surf=(34, 26, 50), header=(26, 20, 40), text=(250, 238, 255), muted=(170, 150, 196),
    accent=PINK, selbg=PINK, seltext=(255, 255, 255), link=BLUE, visited=(220, 150, 255), pos=(100, 230, 160),
    neu=YEL, neg=(255, 80, 110), hover=PINK, comp_bg=(244, 238, 252), comp_text=(28, 20, 40), icons='breeze-dark',
    solid='#140f1e', line=PINK, line2=BLUE)
GUM = dict(key='bubblegum', label='Bubblegum (light)', id='ScenecoreBubblegum', name='Scenecore Bubblegum', plasma='ScenecoreBubblegum',
    win=(244, 238, 252), view=(252, 250, 255), surf=(232, 222, 246), header=(238, 228, 250), text=(28, 20, 40), muted=(110, 96, 130),
    accent=(232, 40, 150), selbg=(232, 40, 150), seltext=(255, 255, 255), link=(20, 120, 220), visited=(130, 60, 190), pos=(30, 150, 90),
    neu=(220, 160, 0), neg=(220, 40, 80), hover=(232, 40, 150), comp_bg=(20, 16, 30), comp_text=(250, 238, 255), icons='breeze',
    solid='#e8e2f6', line=(232, 40, 150), line2=(20, 140, 236))
VARIANTS = (RAVE, GUM)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is RAVE:
        ansi = [((40, 32, 58), (120, 104, 150)), ((255, 80, 110), (255, 140, 160)), ((100, 230, 160), (160, 246, 200)), ((255, 214, 40), (255, 232, 130)),
                ((40, 168, 255), (130, 204, 255)), ((255, 86, 178), (255, 150, 210)), ((60, 220, 230), (150, 240, 246)), ((226, 216, 240), (255, 255, 255))]
    else:
        ansi = [((28, 20, 40), (110, 96, 130)), ((210, 30, 70), (236, 70, 106)), ((20, 130, 80), (40, 160, 100)), ((180, 120, 0), (210, 150, 20)),
                ((20, 110, 210), (50, 140, 236)), ((210, 30, 140), (236, 80, 176)), ((0, 130, 150), (0, 160, 176)), ((200, 190, 216), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
def star_pts(cx, cy, r, ri=0.45):
    return ' '.join(f'{cx + (r if i % 2 == 0 else r * ri) * math.cos(-math.pi / 2 + i * math.pi / 5):.2f},{cy + (r if i % 2 == 0 else r * ri) * math.sin(-math.pi / 2 + i * math.pi / 5):.2f}' for i in range(10))
def sticker(cx, cy, r, col):
    return f'<polygon points="{star_pts(cx, cy, r)}" style="fill:{hx(col)};stroke:{hx(INKC)};stroke-width:1.2;stroke-linejoin:round"/>'
MP = 12
def fishnet(rgb, a):
    """a fishnet diamond mesh on a 12 px repeat (centre piece, tiled)"""
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        st = f'style="fill:none;stroke:{hx(rgb)};stroke-opacity:{a};stroke-width:1"'
        return [f'<path d="M{x},{y} L{x + MP},{y + MP} M{x + MP},{y} L{x},{y + MP}" {st}/>']
    return ex
def corner_stars(cols, r=5, inset=8):
    def ex(n, x, y, w_, h_):
        if n == 'topleft': return [sticker(x + inset, y + inset, r, cols[0])]
        if n == 'bottomright': return [sticker(x + w_ - inset, y + h_ - inset, r, cols[1])]
        return []
    return ex

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is RAVE
    L1, L2 = hexp(P['line']), hexp(P['line2'])
    NET = fishnet((255, 255, 255) if dark else INKC, 0.06 if dark else 0.07)
    box = lambda r, b, m, stars=True: dict(borders=(b,) * 4, C=MP, tile_center=True, r=r, fill=cls('Background', 0.96), line=L1, lw=2.5, margins=m,
                                           extra=chain(NET, lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 4, L2), corner_stars((YEL, PINK) if stars else None) if stars else None),
                                           shadow=(16, r, 0.45 if dark else 0.2, 3, PINK if dark else (120, 60, 160)))
    return dict(
        dialog=box(14, 18, (20, 20, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(14, 14, 0, 0), fill=cls('Background', 0.95), line=L1, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, L2)] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 14, 14), fill=cls('Background', 0.95), line=L1, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, L2)] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=box(16, 18, (16, 6, 16, 6)),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.97), line=L1, lw=1.8, margins=(12, 7, 12, 7)),
        widget=box(18, 20, (24, 24, 24, 22)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.16)), focus=dict(r=6, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=6, fill=cls('Highlight', 0.4)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.5))}),
        task_pad=(6, 5),
        tasks=lambda name, side: {   # glossy arcade pads
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=9, fill=hexp(PINK, 0.4), line=hexp(PINK), lw=2,
                          extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 3, hexp((255, 255, 255), 0.35))] if n == 'top' else []),
            'hover': dict(borders=task_borders(side, 12, 10), r=9, fill=hexp(BLUE, 0.25), line=hexp(BLUE, 0.8), lw=1.5),
            'attention': dict(borders=task_borders(side, 12, 10), r=9, fill=hexp(YEL, 0.5), line=hexp(YEL), lw=2),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(P['line2'], 0.7), 2.5, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Pink and blue double outlines, fishnet, star stickers and arcade pads.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: headphones and stars on the left; arcade buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is RAVE
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 52, TRW=24 + 14, BH=32 + 2 + 12, rtop=12,
             shadow=(24, 0.5 if dark else 0.22, 0.0 if dark else 0.08, 0 if dark else 6, PINK if dark else (120, 60, 160)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (10 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (10 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 5, x1 - x0, 2, hexp(P['line'], a)), rect(x0, by0 + TT - 2.5, x1 - x0, 2, hexp(P['line2'], a))]
        if nn == 'topleft':   # headphones
            cx, cy = bx0 + 22, by0 + TT / 2
            out.append(f'<path d="M{cx - 10},{cy + 3} A10,10 0 0,1 {cx + 10},{cy + 3}" style="fill:none;stroke:{hx(P["text"])};stroke-opacity:{a};stroke-width:2.4"/>')
            for sx, col in ((-10, PINK), (10, BLUE)):
                out.append(f'<rect x="{cx + sx - 4}" y="{cy}" width="8" height="10" rx="3" style="fill:{hx(col)};fill-opacity:{a};stroke:{hx(INKC)};stroke-width:1.2"/>')
            out.append(f'<polygon points="{star_pts(cx + 22, cy - 6, 4.5)}" style="fill:{hx(YEL)};fill-opacity:{a};stroke:{hx(INKC)};stroke-width:1"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        col = {'close': PINK, 'maximize': BLUE, 'restore': BLUE, 'minimize': PURP}.get(kind, YEL)
        if dim: col = mix(col, (160, 160, 170), 0.6)
        r = 8.5 if (hov or prs) else 7.5
        G = {'close': f'M{cx-2.8},{cy-2.8} L{cx+2.8},{cy+2.8} M{cx+2.8},{cy-2.8} L{cx-2.8},{cy+2.8}', 'maximize': f'M{cx},{cy-3.2} L{cx},{cy+3.2} M{cx-3.2},{cy} L{cx+3.2},{cy}',
             'restore': f'M{cx-3.2},{cy} L{cx+3.2},{cy}', 'minimize': f'M{cx-3.2},{cy} L{cx+3.2},{cy}'}.get(kind)
        out = [f'<circle cx="{cx}" cy="{cy + 1.2}" r="{r}" style="fill:{hx(mix(col, INKC, 0.45))};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy - (0 if prs else 0.6)}" r="{r}" style="fill:{hx(col)};fill-opacity:{op};stroke:{hx(INKC)};stroke-opacity:{op};stroke-width:1.2"/>',
               f'<ellipse cx="{cx - 2}" cy="{cy - 3.6}" rx="{r * 0.45:.2f}" ry="{r * 0.25:.2f}" style="fill:#ffffff;fill-opacity:{0.55 * op}"/>']
        if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:#ffffff;stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 8), (16, 16), 24, 24, 24, 5, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Headphones and a star sticker by the title; glossy arcade buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.scenecore.{P['key']}.desktop", P['name'], 'Scene-kid DJ: pink and blue, fishnet, stars and arcade pads.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['line']), hx(P['line2']), 'scenecore', 'dropping the needle', 'Chewy', 'dots', letter=3, size=64))

install_widget(HERE, PKG, 'org.kde.scenecore.decks')
write_env(ROOT, 'Scenecore', 'scenecore', VARIANTS, 'rave', 'dark=rave light=bubblegum night=rave day=bubblegum',
          lambda P: P['plasma'], widgets='org.kde.scenecore.decks@120,100,480,380',
          extra={'WM_FONT': 'Chewy,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
