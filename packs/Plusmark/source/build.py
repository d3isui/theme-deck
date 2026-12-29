"""Plusmark — an oversized techwear character sheet: black streetwear with neon cyan and magenta piping, lavender
accents, plus-sign marks everywhere, pixel squares, headphones round the neck and colour swatch chips.
Dark 'Midnight' and light 'Sheet'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
CY, MG, LAV, BLK, INKC = (40, 230, 250), (240, 30, 220), (190, 180, 240), (14, 10, 26), (14, 10, 26)
MID = dict(key='midnight', label='Midnight (dark)', id='PlusmarkMidnight', name='Plusmark Midnight', plasma='PlusmarkMidnight',
    win=(20, 14, 36), view=(12, 8, 24), surf=(34, 24, 58), header=(28, 20, 48), text=(240, 236, 252), muted=(160, 150, 200),
    accent=MG, selbg=(150, 30, 200), seltext=(255, 255, 255), link=CY, visited=LAV, pos=(90, 240, 200),
    neu=(250, 220, 110), neg=(255, 80, 120), hover=(150, 30, 200), comp_bg=(244, 242, 252), comp_text=INKC, icons='breeze-dark',
    solid='#140e24', line=(70, 56, 120))
SHEET = dict(key='sheet', label='Sheet (light)', id='PlusmarkSheet', name='Plusmark Sheet', plasma='PlusmarkSheet',
    win=(244, 242, 252), view=(252, 250, 255), surf=(228, 224, 244), header=(236, 232, 248), text=INKC, muted=(96, 86, 130),
    accent=(190, 10, 170), selbg=(30, 20, 60), seltext=CY, link=(0, 130, 170), visited=(110, 60, 170), pos=(10, 130, 110),
    neu=(170, 120, 0), neg=(200, 20, 80), hover=(30, 20, 60), comp_bg=(20, 14, 36), comp_text=(240, 236, 252), icons='breeze',
    solid='#2a1e48', line=INKC)
VARIANTS = (MID, SHEET)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is MID:
        ansi = [((50, 40, 80), (124, 112, 160)), ((255, 90, 130), (255, 150, 180)), ((90, 240, 200), (160, 250, 226)), ((250, 220, 110), (252, 236, 170)),
                ((110, 140, 255), (170, 190, 255)), ((240, 30, 220), (250, 140, 240)), ((40, 230, 250), (150, 244, 255)), ((226, 220, 244), (255, 255, 255))]
    else:
        ansi = [((14, 10, 26), (96, 86, 130)), ((200, 20, 80), (226, 60, 110)), ((10, 130, 110), (30, 156, 136)), ((170, 120, 0), (200, 150, 10)),
                ((40, 60, 190), (70, 90, 216)), ((180, 10, 170), (206, 60, 200)), ((0, 130, 170), (20, 156, 196)), ((190, 186, 210), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def plus(cx, cy, s, col, a=1.0, t=0.34):
    """a chunky plus sign"""
    return path(f'M{cx - s * t},{cy - s} L{cx + s * t},{cy - s} L{cx + s * t},{cy - s * t} L{cx + s},{cy - s * t} L{cx + s},{cy + s * t} L{cx + s * t},{cy + s * t} L{cx + s * t},{cy + s} L{cx - s * t},{cy + s} L{cx - s * t},{cy + s * t} L{cx - s},{cy + s * t} L{cx - s},{cy - s * t} L{cx - s * t},{cy - s * t} Z', hexp(col, a))
def pixels(x, y, col1, col2, a=1.0):
    """a little cluster of pixel squares falling away"""
    return [rect(x, y, 4, 4, hexp(col1, a)), rect(x + 5, y + 5, 4, 4, hexp(col2, a)), rect(x + 10, y, 3, 3, hexp(col1, 0.6 * a)), rect(x + 5, y - 5, 3, 3, hexp(LAV, 0.7 * a))]
def swatches(x, y, a=1.0, ink=INKC):
    """colour swatch chips stacked like on a reference sheet"""
    out = []
    for i, c in enumerate((BLK, CY, MG, (236, 232, 248), LAV)):
        out.append(f'<rect x="{x}" y="{y + i * 7}" width="6" height="6" style="fill:{hx(c)};fill-opacity:{a};stroke:{hx(ink)};stroke-opacity:{0.6 * a};stroke-width:0.8"/>')
    return out

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is MID
    L = hexp(P['line'], 1)
    def ex(n, x, y, w_, h_):   # neon piping: cyan down the left, magenta along the top, a plus mark, pixel squares
        out = []
        if n == 'top': out.append(rect(x, y + 4, w_, 2, hexp(MG)))
        if n == 'topright': out += [rect(x, y + 4, w_ - 18, 2, hexp(MG)), plus(x + w_ - 11, y + 11, 5, MG)]
        if n == 'topleft': out += [rect(x + 4, y + 4, w_ - 4, 2, hexp(MG)), rect(x + 4, y + 4, 2, h_ - 4, hexp(CY))]
        if n == 'left': out.append(rect(x + 4, y, 2, h_, hexp(CY)))
        if n == 'bottomleft': out += [rect(x + 4, y, 2, h_ - 4, hexp(CY))] + pixels(x + 9, y + h_ - 12, CY, MG)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.97), line=L, lw=1.5, margins=m, extra=ex,
                               shadow=(16, r, 0.6 if dark else 0.22, 4, (60, 0, 100)))
    return dict(
        dialog=box(4, 20, (24, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(4, 4, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') or n == 'left' else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(CY))] if n.startswith('bottom') else []), margins=(20, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 4, 4), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, hexp(CY))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n in ('left', 'bottomleft') else []), margins=(20, 14, 18, 18))),
        panel=dict(borders=(16, 12, 16, 12), r=8, fill=cls('Background', 0.96), line=L, lw=1.5, margins=(16, 5, 16, 5),
                   extra=lambda n, x, y, w_, h_: ([rect(x, y + 3, w_, 2, hexp(MG))] if n == 'top' else []) + ([rect(x, y + h_ - 5, w_, 2, hexp(CY))] if n == 'bottom' else []),
                   shadow=(14, 8, 0.55 if dark else 0.2, 3, (60, 0, 100))),
        tooltip=dict(borders=(10, 10, 10, 10), r=4, fill=cls('Background', 0.97), line=hexp(MG), lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(5, 22, (26, 26, 24, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.18)), focus=dict(r=3, line=hexp(CY), lw=1.5),
                      selected=dict(r=3, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app is trimmed in cyan with a magenta bar
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp(MG, 0.2), line=hexp(CY, 0.9), lw=1.5, extra=pill_extra(side, hexp(MG), 3, 3, glow=[(0.35, 0, 6)])),
            'hover': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp(CY, 0.12)),
            'attention': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp(MG, 0.45)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(LAV, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Neon cyan and magenta piping, a plus mark and pixel squares.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is MID
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 48, TRW=24 + 12, BH=32 + 1 + 12, rtop=4,
             shadow=(24, 0.6 if dark else 0.24, 0.14 if dark else 0.08, 4, MG if dark else (60, 0, 100)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 4, bw, 2, hexp(MG, a)), rect(bx0, by0 + TT - 2, bw, 2, hexp(CY, a))]
        if nn == 'topleft':
            out += swatches(bx0 + 10, by0 + 1.5, a, P['line'] if not dark else (200, 190, 240))
            out += [plus(bx0 + 30, by0 + TT / 2 - 2, 8, MG, a), plus(bx0 + 46, by0 + 10, 4, CY, a)]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # headphone ear cups: a dark ring with a glowing plus in the middle
        col = MG if kind == 'close' else (CY if kind in ('maximize', 'restore') else LAV)
        lit = hov or prs
        out = [f'<circle cx="{cx}" cy="{cy}" r="8" style="fill:{hx(BLK)};fill-opacity:{op};stroke:{hx(col)};stroke-opacity:{op};stroke-width:{2.2 if lit else 1.6}"/>',
               plus(cx, cy, 4.2 if lit else 3.4, col, op)]
        if lit: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(col)};fill-opacity:0.3"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Swatch chips and plus marks by the title over neon piping; headphone-cup buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.plusmark.{P['key']}.desktop", P['name'], 'Black techwear, neon cyan and magenta, plus marks and pixel squares.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(CY), hx(MG), 'PLUSMARK', 'loading reference sheet', 'Silkscreen', 'bar', letter=4, weight='Font.Bold', size=56))

install_widget(HERE, PKG, 'org.kde.plusmark.sheet')
write_env(ROOT, 'Plusmark', 'plusmark', VARIANTS, 'midnight', 'dark=midnight light=sheet',
          lambda P: P['plasma'], widgets='org.kde.plusmark.sheet@120,100,460,440',
          extra={'WM_FONT': 'Silkscreen,10,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
