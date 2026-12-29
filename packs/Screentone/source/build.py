"""Screentone — a manga-ink cover: hard black and white with one cold ice-blue, halftone dot shading fading in from
the edges, a horned mask and sharp slash marks. Dark 'Ink' and light 'Paper'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ICE, INKC, WHITE = (184, 204, 226), (8, 8, 10), (246, 248, 250)
INK = dict(key='ink', label='Ink (dark)', id='ScreentoneInk', name='Screentone Ink', plasma='ScreentoneInk',
    win=(12, 12, 14), view=(6, 6, 8), surf=(26, 28, 32), header=(18, 18, 22), text=WHITE, muted=(150, 162, 178),
    accent=ICE, selbg=ICE, seltext=INKC, link=ICE, visited=(200, 200, 220), pos=(170, 220, 200),
    neu=(230, 220, 170), neg=(240, 120, 120), hover=ICE, comp_bg=WHITE, comp_text=INKC, icons='breeze-dark',
    solid='#0a0a0c', line=(200, 212, 228))
PAPER = dict(key='paper', label='Paper (light)', id='ScreentonePaper', name='Screentone Paper', plasma='ScreentonePaper',
    win=WHITE, view=(255, 255, 255), surf=(230, 236, 242), header=(238, 242, 246), text=INKC, muted=(90, 100, 112),
    accent=(40, 70, 110), selbg=INKC, seltext=WHITE, link=(30, 70, 130), visited=(80, 60, 110), pos=(30, 110, 80),
    neu=(150, 110, 10), neg=(180, 30, 30), hover=INKC, comp_bg=INKC, comp_text=WHITE, icons='breeze',
    solid='#b8cce2', line=INKC)
VARIANTS = (INK, PAPER)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is INK:
        ansi = [((40, 42, 48), (110, 116, 126)), ((236, 110, 110), (250, 160, 160)), ((150, 214, 190), (196, 236, 220)), ((226, 214, 160), (244, 236, 200)),
                ((150, 180, 230), (196, 214, 244)), ((196, 170, 226), (222, 206, 242)), ((150, 206, 226), (196, 230, 242)), ((214, 220, 228), (255, 255, 255))]
    else:
        ansi = [((8, 8, 10), (90, 100, 112)), ((170, 30, 30), (200, 60, 56)), ((30, 110, 80), (50, 136, 100)), ((140, 100, 10), (170, 130, 30)),
                ((30, 70, 140), (56, 96, 170)), ((90, 60, 130), (120, 90, 160)), ((20, 100, 130), (40, 126, 156)), ((180, 186, 194), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

DP = 8
def tone(n, x, y, w_, h_, col, a=1.0):
    """halftone dots fading in from the bottom edge: three rows, largest at the edge (one column every 4 px)"""
    if n != 'bottom': return []
    out = []
    for row, r in enumerate((1.5, 1.05, 0.6)):
        cy = y + h_ - 5 - row * 4
        for k in range(2):
            cx = x + 2 + k * 4 + (2 if row % 2 else 0)
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{a}"/>')
    return out
def slash(n, x, y, w_, h_, col, a=1.0):
    """three sharp slash marks in the top-right corner"""
    if n != 'topright': return []
    return [path(f'M{x + w_ - 4 - i * 4},{y + 3} L{x + w_ - 2 - i * 4},{y + 3} L{x + w_ - 9 - i * 4},{y + 13 - i * 2} Z', hexp(col, a)) for i in range(3)]
def horn(x, y, s, col, a=1.0):
    """a curved horn sweeping up and back"""
    return path(f'M{x},{y} Q{x + 2 * s},{y - 6 * s} {x + 8 * s},{y - 10 * s} Q{x + 5 * s},{y - 5 * s} {x + 4 * s},{y} Z', hexp(col, a))

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is INK
    L = hexp(P['line'], 1)
    TC = ICE if dark else (90, 110, 140)
    box = lambda r, b, m: dict(borders=(b, b, b, b + 4), C=DP, r=r, fill=cls('Background', 0.98), line=L, lw=2, margins=m,
                               extra=chain(lambda n, x, y, w_, h_: tone(n, x, y, w_, h_, TC, 0.8), lambda n, x, y, w_, h_: slash(n, x, y, w_, h_, P['line'])),
                               shadow=(10, r, 0.6 if dark else 0.3, 0, (0, 0, 0)))
    return dict(
        dialog=box(0, 18, (20, 20, 20, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=0, fill=cls('Background', 0.97), line=L, lw=2, line_sides='ltr',
                                extra=chain(lambda n, x, y, w_, h_: slash(n, x, y, w_, h_, P['line']), lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, L)] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 20), C=DP, r=0, fill=cls('Background', 0.97), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, L)] if n.startswith('top') else []) + tone(n, x, y, w_, h_, TC, 0.8), margins=(18, 14, 18, 24))),
        panel=dict(borders=(12, 10, 12, 10), r=0, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 4, 12, 4), shadow=(8, 0, 0.5 if dark else 0.2, 0, (0, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.98), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(0, 20, (24, 24, 24, 28)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, fill=cls('Highlight', 0.16)), focus=dict(r=0, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=0, fill=cls('Highlight', 0.9)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 1.0))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is inked in solid
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(ICE if dark else INKC, 0.22), extra=pill_extra(side, hexp(P['line']), 3, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(ICE if dark else INKC, 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(ICE, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(P['line'], 0.4), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Hard ink edges, halftone fades and slash marks.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is INK
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 12, BH=32 + 2 + 12, rtop=0,
             shadow=(18, 0.6 if dark else 0.3, 0.0, 0, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 2, bw, 2, hexp(P['line'], a)))
            if active:   # a halftone band under the title rule
                for k in range(0, int(bw), 6):
                    out.append(f'<circle cx="{bx0 + k + 3}" cy="{by0 + TT - 5}" r="1.1" style="fill:{hx(ICE if dark else (90, 110, 140))};fill-opacity:0.7"/>')
        if nn == 'topleft':
            out.append(horn(bx0 + 16, by0 + TT - 6, 2.2, ICE if dark else INKC, a))
            out.append(horn(bx0 + 30, by0 + TT - 6, 1.6, P['line'], a * 0.8))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.35), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = P['line']
        # a sharp slashed parallelogram; pointing at it inks it solid
        shape = f'M{cx - 4},{cy - 6} L{cx + 8},{cy - 6} L{cx + 4},{cy + 6} L{cx - 8},{cy + 6} Z'
        out = [f'<path d="{shape}" style="fill:{hx(col) if (hov or prs) else "none"};stroke:{hx(col)};stroke-opacity:{op};stroke-width:2;stroke-linejoin:miter"/>']
        if (hov or prs) and kind == 'close': out.append(f'<path d="M{cx - 3},{cy - 3} L{cx + 3},{cy + 3} M{cx + 3},{cy - 3} L{cx - 3},{cy + 3}" style="stroke:{hx(P["win"])};stroke-width:2"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 3, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Horns by the title over a halftone band; slashed ink buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.screentone.{P['key']}.desktop", P['name'], 'Hard ink, halftone dots, an ice-blue cast and slash marks.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(WHITE if P is INK else INKC), hx(ICE if P is INK else INKC), 'SCREENTONE', 'inking the page', 'Dela Gothic One', 'bar', letter=6, size=58))

install_widget(HERE, PKG, 'org.kde.screentone.tone')
write_env(ROOT, 'Screentone', 'screentone', VARIANTS, 'ink', 'dark=ink light=paper black=ink white=paper',
          lambda P: P['plasma'], widgets='org.kde.screentone.tone@120,100,460,440',
          extra={'WM_FONT': 'Dela Gothic One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
