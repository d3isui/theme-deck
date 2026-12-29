"""Mulberry — a silk dye-works: skeins dipped in mulberry, plum and lilac, a twisted thread along every edge and the
tide-line a dye bath leaves behind. Purple is one of the rarest accents in the deck; this one is dusty, not neon.
Dark 'Vat' and light 'Skein'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
MULB, PLUM, LILAC, DAMSON, MADDER, MORDANT, SILK = (138, 63, 142), (96, 52, 120), (196, 160, 212), (58, 30, 70), (192, 88, 122), (214, 176, 96), (244, 236, 242)
VAT = dict(key='vat', label='Vat (dark)', id='MulberryVat', name='Mulberry Vat', plasma='MulberryVat',
    win=(40, 26, 44), view=(30, 19, 33), surf=(56, 38, 60), header=(48, 32, 52), text=(240, 228, 238), muted=(172, 148, 170),
    accent=LILAC, selbg=(122, 64, 132), seltext=(255, 255, 255), link=(206, 172, 232), visited=(232, 170, 200), pos=(150, 210, 150),
    neu=MORDANT, neg=(240, 112, 124), hover=(122, 64, 132), comp_bg=SILK, comp_text=(30, 19, 33), icons='breeze-dark',
    solid='#3a2340', line=(18, 10, 20))
SKEIN = dict(key='skein', label='Skein (light)', id='MulberrySkein', name='Mulberry Skein', plasma='MulberrySkein',
    win=(244, 236, 242), view=(251, 247, 250), surf=(232, 220, 230), header=(238, 228, 236), text=(46, 24, 48), muted=(124, 100, 122),
    accent=(122, 58, 132), selbg=(124, 62, 134), seltext=(255, 255, 255), link=(104, 58, 160), visited=(150, 50, 100), pos=(50, 130, 60),
    neu=(150, 104, 20), neg=(180, 40, 60), hover=(124, 62, 134), comp_bg=(40, 26, 44), comp_text=(244, 236, 242), icons='breeze',
    solid='#9a7fa3', line=(104, 72, 108))
VARIANTS = (VAT, SKEIN)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is VAT:
        ansi = [((66, 48, 70), (128, 108, 130)), ((240, 112, 124), (250, 160, 170)), ((150, 210, 150), (196, 236, 190)), ((214, 176, 96), (236, 210, 150)),
                ((130, 150, 230), (176, 190, 246)), ((196, 140, 214), (226, 190, 236)), ((110, 196, 196), (170, 226, 226)), ((226, 214, 224), (255, 255, 255))]
    else:
        ansi = [((46, 24, 48), (124, 100, 122)), ((180, 40, 60), (206, 76, 92)), ((50, 130, 60), (70, 156, 80)), ((150, 104, 20), (176, 130, 40)),
                ((60, 70, 170), (90, 100, 196)), ((124, 62, 134), (156, 96, 166)), ((20, 120, 124), (40, 146, 150)), ((196, 184, 194), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
def thread(x, y, w_, amp=1.6, period=24, cols=(LILAC, MULB), a=1.0, sw=1.3, t0=0):
    """a twisted two-ply thread: two sine strands half a period apart (whole periods per tile, so tiles join)"""
    out = []
    for i, col in enumerate(cols):
        ph = math.pi * i
        pts = [(x + t, y + amp * math.sin(2 * math.pi * (t + t0) / period + ph)) for t in [k * w_ / max(2, int(w_ / 2)) for k in range(int(max(2, w_ / 2)) + 1)]]
        d = 'M' + ' L'.join(f'{px:.2f},{py:.2f}' for px, py in pts)
        out.append(f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{sw};stroke-linecap:round"/>')
    return out
def tideline(x, y, w_, col, period=24, a=0.55, t0=0):
    """the wavy line a dye bath leaves, with a faint wash under it"""
    pts = [(x + t, y + 1.4 * math.sin(2 * math.pi * (t + t0) / period)) for t in [k * w_ / max(2, int(w_ / 2)) for k in range(int(max(2, w_ / 2)) + 1)]]
    d = 'M' + ' L'.join(f'{px:.2f},{py:.2f}' for px, py in pts)
    return [rect(x, y + 1, w_, 4, hexp(col, a * 0.28)),
            f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.4;stroke-linecap:round"/>']
def skein(cx, top, s, col, a=1.0):
    """a small hanging skein: a long twisted loop"""
    return [f'<path d="M{cx:.2f},{top:.2f} C{cx - 6 * s:.2f},{top + 4 * s:.2f} {cx - 5 * s:.2f},{top + 14 * s:.2f} {cx:.2f},{top + 16 * s:.2f} '
            f'C{cx + 5 * s:.2f},{top + 14 * s:.2f} {cx + 6 * s:.2f},{top + 4 * s:.2f} {cx:.2f},{top:.2f} Z" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{1.6 * s:.2f}"/>',
            f'<path d="M{cx - 2.6 * s:.2f},{top + 11 * s:.2f} Q{cx:.2f},{top + 17 * s:.2f} {cx + 2.6 * s:.2f},{top + 11 * s:.2f}" style="fill:{hx(MULB)};fill-opacity:{a}"/>']
def drop(cx, cy, r, col, a=1.0):
    """a dye drop, point up"""
    return f'<path d="M{cx:.2f},{cy - r * 1.6:.2f} C{cx - r * 0.3:.2f},{cy - r * 0.9:.2f} {cx - r:.2f},{cy - r * 0.4:.2f} {cx - r:.2f},{cy + r * 0.2:.2f} A{r:.2f},{r:.2f} 0 0,0 {cx + r:.2f},{cy + r * 0.2:.2f} C{cx + r:.2f},{cy - r * 0.4:.2f} {cx + r * 0.3:.2f},{cy - r * 0.9:.2f} {cx:.2f},{cy - r * 1.6:.2f} Z" style="fill:{hx(col)};fill-opacity:{a}"/>'

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is VAT
    L = hexp(P['line'], 1)
    DYE = LILAC if dark else MULB
    def ex(n, x, y, w_, h_):   # popups: a twisted thread across the top, a skein hanging in the top-right corner, a dye tide-line at the bottom
        out = []
        if n == 'top': out += thread(x, y + 9, w_)
        if n == 'topleft': out += thread(x + 12, y + 9, w_ - 12, t0=-(w_ - 12)) + [f'<circle cx="{x + 12}" cy="{y + 9}" r="2.4" style="fill:{hx(MULB)}"/>']
        if n == 'topright': out += thread(x, y + 9, w_ - 12) + skein(x + w_ - 12, y + 9, 0.78, LILAC if dark else PLUM)
        if n == 'bottom': out += tideline(x, y + h_ - 10, w_, DYE)
        if n == 'bottomleft': out += tideline(x + 12, y + h_ - 10, w_ - 12, DYE, t0=-(w_ - 12))
        if n == 'bottomright': out += tideline(x, y + h_ - 10, w_ - 12, DYE)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.97), line=L, lw=1.2, margins=m, extra=ex,
                               shadow=(16, r, 0.55 if dark else 0.22, 5, (40, 14, 44)))
    def panel_ex(n, x, y, w_, h_):   # just a fine thread along the top edge; nothing behind the icons
        if n == 'top': return thread(x, y + 3, w_, amp=1.1, sw=1.1)
        if n == 'topleft': return thread(x + 10, y + 3, w_ - 10, amp=1.1, sw=1.1, t0=-(w_ - 10))
        if n == 'topright': return thread(x, y + 3, w_ - 10, amp=1.1, sw=1.1)
        return []
    return dict(
        dialog=box(10, 24, (22, 24, 22, 22)),
        header=dict(header=dict(borders=(16, 18, 16, 3), C=24, r=(10, 10, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else ([rect(x, y + h_ - 2, w_, 1, hexp(DYE, 0.6))] if n.startswith('bottom') else []),
                                margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 10, 10), fill=cls('Background', 0.96), line=L, lw=1.2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('bottom') else ([rect(x, y, w_, 1, hexp(DYE, 0.6))] if n.startswith('top') else []),
                                margins=(18, 14, 18, 20))),
        panel=dict(borders=(14, 8, 14, 8), C=24, r=4, fill=cls('Background', 0.96), line=L, lw=1.2, margins=(14, 4, 14, 4), extra=panel_ex,
                   shadow=(12, 4, 0.5 if dark else 0.2, 3, (40, 14, 44))),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(12, 26, (26, 28, 26, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.16)), focus=dict(r=6, line=hexp(DYE), lw=1.4),
                      selected=dict(r=6, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.6))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app is dipped: a lilac wash with a mulberry dye line beneath
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=7, fill=hexp(LILAC, 0.22 if dark else 0.34), extra=pill_extra(side, hexp(MULB if not dark else LILAC), 3, 4)),
            'hover': dict(borders=task_borders(side, 10, 10), r=7, fill=hexp(LILAC, 0.12 if dark else 0.2)),
            'attention': dict(borders=task_borders(side, 10, 10), r=7, fill=hexp(MORDANT, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(DYE, 0.6), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Dusty plum and lilac with a twisted silk thread and a dye tide-line.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a damson title band with a thread under it and a skein by the corner; dye-drop buttons
TITLE_ON = (244, 232, 242)
TITLE_OFF = {'vat': (168, 140, 166), 'skein': (78, 54, 82)}   # inactive titles stay readable on each variant's pale or deep band
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is VAT
    TT = 36
    BAND = DAMSON if dark else (110, 60, 120)
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 14, BH=32 + 2 + 12, rtop=10, C=24,
             shadow=(22, 0.55 if dark else 0.26, 0.08, 6, (40, 14, 44)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (10 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (10 if nn == 'topright' and not mx_ else 0)
            out += thread(x0, by0 + TT - 3.5, x1 - x0, amp=1.3, a=a, cols=(LILAC, (210, 120, 200)), t0=-(x1 - x0) if nn == 'topleft' else 0)
        if nn == 'topleft':
            out += skein(bx0 + 20, by0 + 6, 1.05, LILAC, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=10, extras=extras,
                       title_fill=lambda active, by0, TT, BAND=BAND, dark=dark: ([], hexp(BAND if active else ((70, 52, 74) if dark else (204, 186, 208)))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 + 1.5
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = MADDER if kind == 'close' else (MORDANT if kind in ('maximize', 'restore') else LILAC)
        r = 6.4 if (hov or prs) else 5.8
        return '\n'.join([drop(cx, cy, r, col, op), f'<circle cx="{cx - r * 0.35:.2f}" cy="{cy - r * 0.05:.2f}" r="{r * 0.24:.2f}" style="fill:#ffffff;fill-opacity:{op * 0.6:.2f}"/>'])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF[P['key']], 'Center'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A damson title band with a twisted lilac thread and a hanging skein; dye-drop buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.mulberry.{P['key']}.desktop", P['name'], 'A silk dye-works: mulberry, plum and lilac, a twisted thread and a dye tide-line.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(SILK if P is VAT else (40, 20, 42)), hx(LILAC if P is VAT else MULB), 'Mulberry', 'the dye takes', 'Alegreya', 'bar', letter=2, weight='Font.DemiBold', size=76))

install_widget(HERE, PKG, 'org.kde.mulberry.vats')
write_env(ROOT, 'Mulberry', 'mulberry', VARIANTS, 'vat', 'dark=vat light=skein',
          lambda P: P['plasma'], widgets='org.kde.mulberry.vats@120,100,460,380',
          extra={'WM_FONT': 'Alegreya,12,-1,5,600,1,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
