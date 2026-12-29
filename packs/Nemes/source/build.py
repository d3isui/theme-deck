"""Nemes — a sulky little desert royal in a tomb full of carvings: a cobalt-and-gold striped headdress, crisp white
linen, a beaded collar of turquoise, carnelian and gold, and maroon walls covered in picture-writing.
Dark 'Tomb' and light 'Linen'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
COB, GOLDY, GOLDD, LINEN, TOMBC, TURQ, CARN, INKC = (52, 62, 200), (250, 208, 40), (196, 146, 30), (250, 248, 240), (62, 26, 18), (40, 166, 160), (190, 64, 40), (24, 14, 10)
TOMB = dict(key='tomb', label='Tomb (dark)', id='NemesTomb', name='Nemes Tomb', plasma='NemesTomb',
    win=(40, 18, 14), view=(28, 12, 8), surf=(60, 30, 22), header=(50, 24, 18), text=(250, 240, 224), muted=(200, 166, 140),
    accent=GOLDY, selbg=COB, seltext=(255, 255, 255), link=(250, 200, 90), visited=(190, 170, 240), pos=(120, 210, 170),
    neu=GOLDY, neg=(240, 90, 60), hover=COB, comp_bg=LINEN, comp_text=INKC, icons='breeze-dark',
    solid='#2a120c', line=GOLDD)
LIN = dict(key='linen', label='Linen (light)', id='NemesLinen', name='Nemes Linen', plasma='NemesLinen',
    win=LINEN, view=(255, 255, 250), surf=(238, 230, 210), header=(244, 238, 222), text=INKC, muted=(110, 86, 64),
    accent=COB, selbg=COB, seltext=(255, 255, 255), link=(40, 50, 170), visited=(110, 50, 110), pos=(20, 120, 110),
    neu=(170, 120, 0), neg=CARN, hover=COB, comp_bg=(40, 18, 14), comp_text=(250, 240, 224), icons='breeze',
    solid='#d8be86', line=(120, 80, 30))
VARIANTS = (TOMB, LIN)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is TOMB:
        ansi = [((76, 46, 36), (146, 116, 100)), ((240, 100, 70), (250, 150, 126)), ((90, 200, 180), (156, 230, 214)), ((250, 208, 40), (252, 228, 130)),
                ((100, 120, 250), (160, 176, 255)), ((200, 120, 200), (226, 176, 226)), ((60, 190, 200), (140, 222, 228)), ((236, 222, 204), (255, 252, 240))]
    else:
        ansi = [((24, 14, 10), (110, 86, 64)), ((180, 50, 30), (206, 80, 56)), ((20, 120, 110), (40, 146, 136)), ((170, 120, 0), (200, 150, 20)),
                ((40, 50, 180), (70, 80, 206)), ((120, 50, 120), (150, 80, 150)), ((10, 120, 130), (30, 146, 156)), ((200, 190, 170), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

SP = 16
def stripes(x, y, w_, h, a=1.0):
    """the headdress stripes: cobalt and gold bands, 8 px each"""
    out, k = [], x
    while k < x + w_ - 0.01:
        out.append(rect(k, y, min(8, x + w_ - k), h, hexp(COB, a)))
        if k + 8 < x + w_: out.append(rect(k + 8, y, min(8, x + w_ - k - 8), h, hexp(GOLDY, a)))
        k += SP
    return out
def collar(x, y, w_, a=1.0):
    """a beaded collar: rows of turquoise, gold and carnelian beads, repeating every 16 px"""
    out, k = [], x
    while k < x + w_ - 0.01:
        for i, (col, r) in enumerate(((TURQ, 1.8), (GOLDY, 1.6), (CARN, 1.8))):
            for b in range(4):
                cx = k + 2 + b * 4
                if cx < x + w_: out.append(f'<circle cx="{cx}" cy="{y + i * 4}" r="{r}" style="fill:{hx(col)};fill-opacity:{a}"/>')
        k += SP
    return out
def ankh(cx, cy, s, col, a=1.0):
    return [f'<ellipse cx="{cx}" cy="{cy - 4 * s}" rx="{2.2 * s:.2f}" ry="{3 * s:.2f}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{1.4 * s:.2f}"/>',
            rect(cx - 0.75 * s, cy - 1 * s, 1.5 * s, 8 * s, hexp(col, a)), rect(cx - 4 * s, cy - 0.5 * s, 8 * s, 1.5 * s, hexp(col, a))]
def eye(cx, cy, s, col, a=1.0):
    """the old protective eye glyph"""
    return [f'<path d="M{cx - 6 * s},{cy} Q{cx},{cy - 5 * s} {cx + 6 * s},{cy} Q{cx},{cy + 3 * s} {cx - 6 * s},{cy} Z" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{1.3 * s:.2f}"/>',
            f'<circle cx="{cx}" cy="{cy - 0.6 * s}" r="{1.8 * s:.2f}" style="fill:{hx(col)};fill-opacity:{a}"/>',
            f'<path d="M{cx - 1 * s},{cy + 2 * s} L{cx - 2 * s},{cy + 6 * s} M{cx + 2 * s},{cy + 1.6 * s} Q{cx + 4 * s},{cy + 6 * s} {cx + 6 * s},{cy + 4 * s}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{1.2 * s:.2f}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is TOMB
    L = hexp(P['line'], 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += stripes(x, y + 3, w_, 5)
        if n == 'topleft': out += stripes(x + 6, y + 3, w_ - 6, 5)
        if n == 'topright': out += stripes(x, y + 3, w_ - 6, 5)
        if n == 'bottom': out += collar(x, y + h_ - 14, w_)
        if n == 'bottomright': out += ankh(x + w_ - 12, y + h_ - 14, 1.1, GOLDD if not dark else GOLDY)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=SP, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m, extra=ex,
                               shadow=(18, r, 0.6 if dark else 0.24, 5, (40, 10, 0)))
    return dict(
        dialog=box(4, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), C=SP, r=(4, 4, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(GOLDY))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=SP, r=(0, 0, 4, 4), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, hexp(GOLDY))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 20))),
        panel=dict(borders=(14, 12, 14, 10), C=SP, r=3, fill=cls('Background', 0.96), line=L, lw=1.5, margins=(14, 6, 14, 4),
                   extra=lambda n, x, y, w_, h_: stripes(x, y + 2, w_, 3) if n == 'top' else [], shadow=(12, 3, 0.55 if dark else 0.22, 2, (40, 10, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(4, 22, (26, 26, 26, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(GOLDY), lw=1.5),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app wears a gold band
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(COB, 0.4 if dark else 0.2), extra=pill_extra(side, hexp(GOLDY), 3, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(COB, 0.2 if dark else 0.1)),
            'attention': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(CARN, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(TURQ, 0.8), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Cobalt and gold stripes, a beaded collar and an ankh.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is TOMB
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 46, TRW=24 + 12, BH=32 + 2 + 12, rtop=4,
             shadow=(22, 0.6 if dark else 0.26, 0.08, 6, (40, 10, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += stripes(bx0, by0 + TT - 6, bw, 4, a) + [rect(bx0, by0 + TT - 2, bw, 2, hexp(GOLDD, a))]
        if nn == 'topleft':
            gl = GOLDY if dark else GOLDD
            out += eye(bx0 + 22, by0 + 14, 1.5, gl, a) + ankh(bx0 + 44, by0 + 16, 1.2, gl, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # sun discs: gold in a cobalt ring (carnelian for close); pointing makes them blaze
        core = CARN if kind == 'close' else GOLDY
        out = [f'<circle cx="{cx}" cy="{cy}" r="7.5" style="fill:{hx(COB)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{5.5 if (hov or prs) else 4.5}" style="fill:{hx(core)};fill-opacity:{op}"/>']
        if hov or prs:
            for i in range(8):
                a_ = math.radians(i * 45)
                out.append(f'<path d="M{cx + 8.5 * math.cos(a_):.2f},{cy + 8.5 * math.sin(a_):.2f} L{cx + 10.5 * math.cos(a_):.2f},{cy + 10.5 * math.sin(a_):.2f}" style="stroke:{hx(GOLDY)};stroke-width:1.6;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (58, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'An eye and an ankh by the title over headdress stripes; sun-disc buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.nemes.{P['key']}.desktop", P['name'], 'Cobalt and gold stripes, white linen, a beaded collar and a carved tomb.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(GOLDY if P is TOMB else INKC), hx(COB), 'NEMES', 'the tomb is opening', 'Federo', 'bar', letter=12, size=64))

install_widget(HERE, PKG, 'org.kde.nemes.cartouche')
write_env(ROOT, 'Nemes', 'nemes', VARIANTS, 'tomb', 'dark=tomb light=linen',
          lambda P: P['plasma'], widgets='org.kde.nemes.cartouche@120,100,460,420',
          extra={'WM_FONT': 'Federo,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
