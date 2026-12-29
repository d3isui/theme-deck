"""Vectorline — a giant-robot poster drawn entirely in hairline neon: pure black, thin outlines in hot pink, violet and
signal green, white stencil numerals cut by a slash, and long white rules with slanted ends.
Dark 'Void' and light 'Draft'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PNK, VIO, GRN, WHT, BLK = (240, 24, 96), (116, 96, 226), (86, 226, 128), (250, 250, 252), (4, 4, 6)
VOID = dict(key='void', label='Void (dark)', id='VectorlineVoid', name='Vectorline Void', plasma='VectorlineVoid',
    win=(6, 6, 8), view=(0, 0, 0), surf=(18, 18, 22), header=(10, 10, 14), text=WHT, muted=(150, 146, 176),
    accent=PNK, selbg=(80, 60, 170), seltext=(255, 255, 255), link=GRN, visited=(200, 170, 250), pos=GRN,
    neu=(240, 210, 90), neg=PNK, hover=(80, 60, 170), comp_bg=WHT, comp_text=BLK, icons='breeze-dark',
    solid='#000000', line=VIO)
DRAFT = dict(key='draft', label='Draft (light)', id='VectorlineDraft', name='Vectorline Draft', plasma='VectorlineDraft',
    win=(250, 250, 252), view=(255, 255, 255), surf=(236, 236, 244), header=(244, 244, 248), text=BLK, muted=(96, 92, 120),
    accent=(210, 10, 80), selbg=(70, 50, 180), seltext=(255, 255, 255), link=(20, 140, 70), visited=(110, 60, 170), pos=(20, 140, 70),
    neu=(170, 120, 0), neg=(210, 10, 80), hover=(70, 50, 180), comp_bg=BLK, comp_text=WHT, icons='breeze',
    solid='#e8e8ee', line=(90, 70, 200))
VARIANTS = (VOID, DRAFT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is VOID:
        ansi = [((40, 40, 50), (110, 110, 130)), ((240, 40, 110), (255, 120, 160)), ((86, 226, 128), (160, 244, 190)), ((240, 210, 90), (250, 232, 160)),
                ((116, 96, 226), (170, 156, 246)), ((210, 90, 230), (234, 160, 244)), ((70, 210, 220), (150, 236, 242)), ((220, 220, 228), (255, 255, 255))]
    else:
        ansi = [((4, 4, 6), (96, 92, 120)), ((210, 10, 80), (230, 60, 110)), ((20, 140, 70), (40, 166, 90)), ((170, 120, 0), (200, 150, 10)),
                ((70, 50, 180), (100, 80, 206)), ((160, 30, 170), (190, 70, 200)), ((0, 130, 140), (20, 156, 166)), ((190, 190, 200), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def rule(x, y, w_, h, col, a=1.0, slant_l=False, slant_r=True):
    """a long white rule whose ends are cut on a slant"""
    s = h
    return path(f'M{x + (s if slant_l else 0)},{y} L{x + w_},{y} L{x + w_ - (s if slant_r else 0)},{y + h} L{x},{y + h} Z', hexp(col, a))
def line(d, col, a=1.0, sw=1.0):
    return f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{sw};stroke-linejoin:miter"/>'

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is VOID
    L = hexp(VIO if dark else P['line'], 0.9)
    RC = WHT if dark else BLK
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out.append(rect(x, y + 4, w_, 3, hexp(RC)))
        if n == 'topleft': out.append(rect(x + 10, y + 4, w_ - 10, 3, hexp(RC)))
        if n == 'topright': out.append(rule(x, y + 4, w_ - 10, 3, RC))
        if n == 'bottomleft': out.append(line(f'M{x + 6},{y + h_ - 6} L{x + 16},{y + h_ - 22} L{x + 26},{y + h_ - 6} Z', PNK, 0.9, 1.1))
        if n == 'bottomright': out.append(line(f'M{x + w_ - 4},{y + h_ - 18} L{x + w_ - 18},{y + h_ - 4}', GRN, 0.9, 1.1))
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, r=r, fill=cls('Background', 0.98), line=L, lw=1, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.18, 4, (40, 0, 60) if dark else (0, 0, 0)))
    return dict(
        dialog=box(0, 22, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=0, fill=cls('Background', 0.97), line=L, lw=1, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 1, w_, 1, hexp(PNK))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=0, fill=cls('Background', 0.97), line=L, lw=1, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 1, hexp(PNK))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 18))),
        panel=dict(borders=(12, 10, 12, 10), r=0, fill=cls('Background', 0.96), line=L, lw=1, margins=(12, 4, 12, 4),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 4, w_, 1, hexp(PNK, 0.8))] if n == 'bottom' else [], shadow=(10, 0, 0.5 if dark else 0.15, 2, (0, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.98), line=hexp(PNK), lw=1, margins=(12, 7, 12, 7)),
        widget=box(0, 24, (26, 26, 26, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, line=hexp(VIO), lw=1), focus=dict(r=0, line=hexp(PNK), lw=1),
                      selected=dict(r=0, fill=cls('Highlight', 0.45), line=hexp(VIO), lw=1), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.55), line=hexp(PNK), lw=1)}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is outlined in hairline violet with a pink underline
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=0, line=hexp(VIO), lw=1, extra=pill_extra(side, hexp(PNK), 2, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=0, line=hexp(VIO, 0.5), lw=1),
            'attention': dict(borders=task_borders(side, 10, 9), r=0, line=hexp(GRN), lw=1.5),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(GRN, 0.6), 1, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Hairline neon outlines, slanted white rules and a pink triangle.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is VOID
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 40, TRW=24 + 12, BH=32 + 1 + 12, rtop=0,
             shadow=(22, 0.6 if dark else 0.2, 0.12 if dark else 0.04, 4, VIO if dark else (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        RC = WHT if dark else BLK
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 1, bw, 1, hexp(PNK, a)))
        if nn == 'topleft':
            out += [rule(bx0 + 8, by0 + 14, 30, 4, RC, a),
                    line(f'M{bx0 + 44},{by0 + 8} L{bx0 + 58},{by0 + 8} L{bx0 + 51},{by0 + 22} Z', PNK, a, 1.1)]
        if nn == 'top':
            out.append(line(f'M{bx0},{by0 + TT - 5} L{bx0 + bw},{by0 + TT - 5}', VIO, 0.5 * a, 0.8))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(VIO if dark else P['line'], 0.9 if act else 0.35), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        col = PNK if kind == 'close' else (GRN if kind in ('maximize', 'restore') else VIO)
        lit = hov or prs
        out = [f'<circle cx="{cx}" cy="{cy}" r="7" style="fill:{hx(col) if lit else "none"};fill-opacity:{0.25 if lit else 0};stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.1"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{3 if lit else 2}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.1"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 4, (66, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A slanted white rule and a pink hairline triangle by the title; hairline ring buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.vectorline.{P['key']}.desktop", P['name'], 'Pure black, hairline neon outlines, white stencil numerals and slanted rules.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(WHT if P is VOID else BLK), hx(PNK), 'VECTORLINE', 'synchronising', 'Big Shoulders Stencil Display', 'bar', letter=10, weight='Font.ExtraBold', size=64))

install_widget(HERE, PKG, 'org.kde.vectorline.lines')
write_env(ROOT, 'Vectorline', 'vectorline', VARIANTS, 'void', 'dark=void light=draft',
          lambda P: P['plasma'], widgets='org.kde.vectorline.lines@120,100,460,440',
          extra={'WM_FONT': 'Big Shoulders Stencil Display,13,-1,5,800,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
