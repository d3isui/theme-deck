"""Breakcore — a high-octane soundtrack sleeve: plum and bone white, red warning stickers, sharp blackletter, crosshair
marks, barcodes and tick strips. Dark 'Plum' and light 'Static'."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, PLUM, BONE, INKC, LAV = (226, 34, 56), (110, 56, 110), (240, 236, 240), (14, 8, 14), (190, 150, 200)
PLUMV = dict(key='plum', label='Plum (dark)', id='BreakcorePlum', name='Breakcore Plum', plasma='BreakcorePlum',
    win=(26, 14, 26), view=(16, 8, 16), surf=(42, 24, 42), header=(34, 18, 34), text=BONE, muted=(176, 146, 180),
    accent=RED, selbg=RED, seltext=(255, 255, 255), link=(240, 120, 150), visited=LAV, pos=(140, 220, 160),
    neu=(240, 200, 80), neg=(255, 70, 90), hover=RED, comp_bg=BONE, comp_text=INKC, icons='breeze-dark',
    solid='#1e0f1e', line=(130, 80, 130))
STATIC = dict(key='static', label='Static (light)', id='BreakcoreStatic', name='Breakcore Static', plasma='BreakcoreStatic',
    win=BONE, view=(252, 250, 252), surf=(226, 218, 228), header=(234, 228, 236), text=INKC, muted=(110, 86, 110),
    accent=(196, 20, 44), selbg=PLUM, seltext=(255, 255, 255), link=(170, 20, 50), visited=(100, 50, 110), pos=(30, 120, 60),
    neu=(170, 120, 0), neg=(196, 20, 44), hover=PLUM, comp_bg=(26, 14, 26), comp_text=BONE, icons='breeze',
    solid='#8a4a8a', line=INKC)
VARIANTS = (PLUMV, STATIC)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PLUMV:
        ansi = [((56, 36, 56), (126, 100, 126)), ((255, 70, 90), (255, 140, 154)), ((140, 220, 160), (190, 240, 204)), ((240, 200, 80), (250, 226, 150)),
                ((130, 150, 240), (176, 190, 250)), ((210, 130, 220), (234, 180, 240)), ((110, 210, 210), (170, 236, 236)), ((222, 214, 224), (255, 255, 255))]
    else:
        ansi = [((14, 8, 14), (110, 86, 110)), ((196, 20, 44), (220, 56, 76)), ((30, 120, 60), (50, 146, 80)), ((160, 110, 0), (190, 140, 10)),
                ((40, 60, 170), (70, 90, 200)), ((120, 50, 130), (150, 80, 160)), ((10, 110, 120), (30, 136, 146)), ((190, 180, 192), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

TP = 16
TICKS = [(0, 1.2, 6), (3, 0.8, 3), (5, 2, 6), (9, 0.8, 4), (11, 0.8, 3), (13, 1.6, 6)]
def ticks(x, y, w_, col, a=1.0):
    """a barcode / tick strip repeating every 16 px"""
    out, k = [], x
    while k < x + w_:
        for dx, ww, hh in TICKS:
            if k + dx < x + w_: out.append(rect(k + dx, y, ww, hh, hexp(col, a)))
        k += TP
    return out
def crosshair(cx, cy, r, col, a=1.0, sw=1.4):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{sw}"/><path d="M{cx - r - 2},{cy} L{cx + r + 2},{cy} M{cx},{cy - r - 2} L{cx},{cy + r + 2}" style="stroke:{hx(col)};stroke-opacity:{a};stroke-width:{sw}"/>'
def sticker(x, y, w_, h, a=1.0):
    """a red warning sticker: a red tab with a white hazard triangle"""
    return [rect(x, y, w_, h, hexp(RED, a)),
            path(f'M{x + h * 0.5},{y + h * 0.2} L{x + h * 0.85},{y + h * 0.8} L{x + h * 0.15},{y + h * 0.8} Z', hexp((255, 255, 255), a)),
            rect(x + h * 0.47, y + h * 0.38, h * 0.06, h * 0.22, hexp(RED, a))] + ticks(x + h + 2, y + h * 0.25, w_ - h - 4, (255, 255, 255), 0.85 * a)

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is PLUMV
    L = hexp(P['line'], 0.95)
    TK = LAV if dark else PLUM
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += ticks(x, y + 4, w_, TK, 0.55)
        if n == 'topleft': out += sticker(x + 4, y + 4, w_ - 4, 10)
        if n == 'bottomright': out.append(crosshair(x + w_ - 10, y + h_ - 10, 4, TK, 0.8))
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=TP, r=r, fill=cls('Background', 0.97), line=L, lw=1.5, margins=m, extra=ex,
                               shadow=(16, r, 0.55 if dark else 0.22, 4, (40, 0, 40)))
    return dict(
        dialog=box(2, 20, (22, 24, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), C=TP, r=(2, 2, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(RED))] if n.startswith('bottom') else []), margins=(18, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 2, 2), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(RED))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        # the barcode is a short hem under the content now (full-height ticks used to run under every icon)
        panel=dict(borders=(12, 10, 12, 10), C=TP, r=0, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 4, 12, 7),
                   extra=lambda n, x, y, w_, h_: [clip_rect(t, x, y + h_ - 5, w_, 3) for t in ticks(x, y + h_ - 5, w_, TK, 0.32)] if n == 'bottom' else [], shadow=(10, 0, 0.5 if dark else 0.2, 2, (40, 0, 40))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(2, 22, (26, 28, 26, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, fill=cls('Highlight', 0.18)), focus=dict(r=0, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=0, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app gets a red sticker strip
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(RED, 0.2), extra=pill_extra(side, hexp(RED), 4, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(RED, 0.1)),
            'attention': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(RED, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(TK, 0.6), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Warning stickers, tick strips and crosshairs.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is PLUMV
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 52, TRW=24 + 12, BH=32 + 1 + 12, rtop=2,
             shadow=(22, 0.6 if dark else 0.24, 0.08, 6, (40, 0, 40)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 2, bw, 2, hexp(RED, a)))
            out += ticks(bx0, by0 + TT - 9, bw, LAV if dark else PLUM, 0.35 * a)
        if nn == 'topleft':
            out += sticker(bx0 + 10, by0 + 9, 44, 14, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.95 if act else 0.35), rtop=2, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        col = RED if (kind == 'close' or hov or prs) else (LAV if dark else PLUM)
        out = [crosshair(cx, cy, 5.5 if (hov or prs) else 5, col, op, 1.8)]
        if hov or prs: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="5" style="fill:{hx(RED)};fill-opacity:0.3"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (64, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A red warning sticker by the title over a tick strip; crosshair buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.breakcore.{P['key']}.desktop", P['name'], 'Plum and bone, red warning stickers, blackletter and barcodes.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(BONE), hx(RED), 'Breakcore', 'high octane, turn it up', 'Pirata One', 'bar', letter=2, size=84))

install_widget(HERE, PKG, 'org.kde.breakcore.tracklist')
write_env(ROOT, 'Breakcore', 'breakcore', VARIANTS, 'plum', 'dark=plum light=static',
          lambda P: P['plasma'], widgets='org.kde.breakcore.tracklist@120,100,460,460',
          extra={'WM_FONT': 'Pirata One,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
