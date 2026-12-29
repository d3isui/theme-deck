"""Revenge — a late-2000s fighter's HUD painted with a sumi brush: glossy orange-to-red lifebars in polished silver
frames, a red K.O. badge over the timer, sweeping ink strokes and splatters, round revenge gauges in green and pink and
segmented blue super bars. Dark 'Ink' and light 'Rice'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
INK, SILVER, SILVERL, SILVERD = (16, 14, 14), (196, 198, 204), (244, 244, 248), (96, 98, 108)
BARO, BARR, KORED, GOLD, GREENR, PINKR, SUPERB, PAPER = (255, 162, 40), (220, 36, 20), (196, 18, 18), (232, 182, 60), (110, 210, 60), (240, 120, 160), (60, 160, 250), (246, 242, 232)
INKV = dict(key='ink', label='Ink (dark)', id='RevengeInk', name='Revenge Ink', plasma='RevengeInk',
    win=(28, 26, 26), view=(20, 18, 18), surf=(42, 40, 40), header=(36, 34, 34), text=(240, 236, 230), muted=(170, 164, 158),
    accent=BARO, selbg=(190, 40, 30), seltext=(255, 255, 255), link=(110, 180, 255), visited=(230, 150, 190), pos=GREENR,
    neu=GOLD, neg=(255, 80, 60), hover=(190, 40, 30), comp_bg=PAPER, comp_text=INK, icons='breeze-dark',
    solid='#1a1818', line=(6, 4, 4))
RICE = dict(key='rice', label='Rice (light)', id='RevengeRice', name='Revenge Rice', plasma='RevengeRice',
    win=PAPER, view=(252, 250, 244), surf=(236, 230, 216), header=(242, 238, 226), text=(26, 22, 20), muted=(116, 108, 98),
    accent=(200, 40, 24), selbg=(180, 36, 24), seltext=(255, 255, 255), link=(30, 100, 200), visited=(140, 50, 110), pos=(50, 140, 30),
    neu=(180, 120, 0), neg=(200, 40, 24), hover=(180, 36, 24), comp_bg=(28, 26, 26), comp_text=PAPER, icons='breeze',
    solid='#ddd5c2', line=INK)
VARIANTS = (INKV, RICE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is INKV:
        ansi = [((60, 56, 56), (130, 124, 120)), ((255, 80, 60), (255, 140, 120)), ((110, 210, 60), (170, 236, 130)), ((255, 162, 40), (255, 206, 120)),
                ((90, 170, 250), (160, 206, 255)), ((240, 120, 160), (250, 180, 206)), ((80, 200, 210), (150, 230, 236)), ((226, 222, 216), (255, 255, 255))]
    else:
        ansi = [((26, 22, 20), (116, 108, 98)), ((200, 40, 24), (226, 80, 60)), ((50, 140, 30), (70, 166, 50)), ((180, 116, 0), (206, 146, 10)),
                ((30, 100, 200), (60, 130, 226)), ((170, 50, 110), (200, 90, 140)), ((0, 130, 140), (20, 156, 166)), ((190, 184, 172), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def glossbar(x, y, w_, a=1.0, h=8):
    """a polished silver rim round a two-tone glossy lifebar, orange over red"""
    return [rect(x, y, w_, h + 2, hexp(SILVERD, a)), rect(x, y, w_, 1, hexp(SILVERL, a)), rect(x, y + 1, w_, h / 2, hexp(BARO, a)),
            rect(x, y + 1 + h / 2, w_, h / 2, hexp(BARR, a)), rect(x, y + 2, w_, 1.2, hexp((255, 226, 160), a))]
def brush(x, y, w_, h, a=1.0, col=INK):
    """a tapered sumi stroke with a dry tail and a few splatters"""
    return [path(f'M{x:.2f},{y + h * 0.55:.2f} Q{x + w_ * 0.3:.2f},{y:.2f} {x + w_:.2f},{y + h * 0.25:.2f} L{x + w_ * 0.86:.2f},{y + h * 0.62:.2f} '
                 f'Q{x + w_ * 0.45:.2f},{y + h:.2f} {x:.2f},{y + h * 0.55:.2f} Z', hexp(col, a)),
            rect(x + w_ * 0.55, y + h * 0.78, w_ * 0.3, 0.9, hexp(col, 0.7 * a)),
            f'<circle cx="{x + w_ * 1.02:.2f}" cy="{y + h * 0.75:.2f}" r="{max(h * 0.09, 0.9):.2f}" style="fill:{hx(col)};fill-opacity:{a}"/>',
            f'<circle cx="{x + w_ * 0.95:.2f}" cy="{y + h * 0.95:.2f}" r="{max(h * 0.06, 0.7):.2f}" style="fill:{hx(col)};fill-opacity:{a}"/>']
def segments(x, y, w_, a=1.0, h=6, period=24):
    out, k = [], x
    while k < x + w_ - 0.01:
        out += [rect(k, y, min(period - 4, x + w_ - k), h, hexp(SUPERB, a)), rect(k, y, min(period - 4, x + w_ - k), 1.2, hexp((190, 226, 255), a))]
        k += period
    return out
def ring(cx, cy, r, col, a=1.0):
    t = 0.75 * 2 * math.pi
    x1, y1 = cx + r * math.sin(t), cy - r * math.cos(t)
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(INK)};fill-opacity:{a};stroke:{hx(SILVER)};stroke-opacity:{a};stroke-width:1.4"/>',
            f'<path d="M{cx},{cy - r + 2.6} A{r - 2.6},{r - 2.6} 0 1 1 {cx - r + 2.6},{cy}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:3"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is INKV
    L = hexp(P['line'], 1)
    BR = (8, 6, 6) if not dark else (236, 230, 220)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += glossbar(x, y + 5, w_)
        if n == 'topleft': out += glossbar(x + 10, y + 5, w_ - 10)
        if n == 'topright': out += glossbar(x, y + 5, w_ - 10)
        if n == 'bottom': out += segments(x, y + h_ - 12, w_)
        if n == 'bottomleft': out += brush(x + 4, y + h_ - 20, 20, 10, 0.85, BR)
        if n == 'bottomright': out += segments(x, y + h_ - 12, w_ - 12, period=24)[:2]
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.98), line=L, lw=2, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.25, 5, (20, 10, 10)))
    return dict(
        dialog=box(6, 26, (24, 28, 24, 26)),
        header=dict(header=dict(borders=(16, 20, 16, 3), C=24, r=(6, 6, 0, 0), fill=cls('Background', 0.97), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else [], margins=(18, 24, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 6, 6), fill=cls('Background', 0.97), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: segments(x, y + h_ - 10, w_, h=4) if n == 'bottom' else [], margins=(18, 14, 18, 20))),
        panel=dict(borders=(14, 12, 14, 12), r=6, fill=cls('Background', 0.96), line=L, lw=2, margins=(14, 5, 14, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 2, hexp(BARO)), rect(x, y + 5, w_, 2, hexp(BARR))] if n == 'top' else [], shadow=(12, 6, 0.55 if dark else 0.2, 3, (20, 10, 10))),
        tooltip=dict(borders=(10, 10, 10, 10), r=4, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(8, 28, (28, 30, 28, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.18)), focus=dict(r=3, line=hexp(BARO), lw=2),
                      selected=dict(r=3, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a red wash with a glossy orange underline
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(BARR, 0.28), line=hexp(SILVER), lw=1.6, extra=pill_extra(side, hexp(BARO), 4, 3)),
            'hover': dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(BARR, 0.14)),
            'attention': dict(borders=task_borders(side, 10, 10), r=4, fill=hexp(GOLD, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(SUPERB, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Glossy silver-rimmed lifebars, sumi brush strokes and segmented super bars.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = (246, 242, 236), (140, 136, 132)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is INKV
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 14, BH=32 + 2 + 12, rtop=6,
             shadow=(20, 0.6 if dark else 0.28, 0.08, 6, (20, 10, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (6 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (6 if nn == 'topright' and not mx_ else 0)
            out += glossbar(x0, by0 + TT - 9, x1 - x0, a, h=6)
        if nn == 'topleft':
            out += brush(bx0 + 6, by0 + 3, 44, 20, 0.9 * a, (236, 230, 220)) + ring(bx0 + 20, by0 + 13, 9, GREENR, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp((22, 20, 20) if active else (90, 86, 84))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = KORED if kind == 'close' else (BARO if kind in ('maximize', 'restore') else SUPERB)
        r = 8.5 if (hov or prs) else 7.5
        out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(GOLD)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r - 2}" style="fill:{hx(INK)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r - 4 + (1 if hov or prs else 0)}" style="fill:{hx(col)};fill-opacity:{op}"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'An ink-black title bar with a glossy orange-red lifebar, a brush stroke and a revenge ring; medallion buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.revenge.{P['key']}.desktop", P['name'], 'A brush-painted fighter HUD: glossy lifebars, a K.O. badge, ink strokes and revenge gauges.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(BARR), hx(BARO), 'Revenge', 'the rematch is on', 'Caveat Brush', 'bar', letter=2, size=92))

install_widget(HERE, PKG, 'org.kde.revenge.ko')
write_env(ROOT, 'Revenge', 'revenge', VARIANTS, 'ink', 'dark=ink light=rice',
          lambda P: P['plasma'], widgets='org.kde.revenge.ko@120,100,480,380',
          extra={'WM_FONT': 'Caveat Brush,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
