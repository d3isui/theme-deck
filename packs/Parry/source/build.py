"""Parry — a late-90s 2D arcade fighter's HUD: steel-framed green lifebars with a yellow damage tail, a big yellow round
timer in a boxed frame, orange combo call-outs with cyan points, blue super-art meters with numbered stock boxes.
Dark 'Arcade' and light 'Cabinet'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
STEEL, STEELL, STEELD = (160, 166, 182), (230, 234, 244), (64, 68, 88)
GREEN, GREENL, YEL, ORANGE, CYAN, BLUE, RED, NAVY, INK = (60, 220, 70), (176, 255, 170), (252, 222, 40), (255, 132, 20), (60, 230, 220), (40, 150, 255), (222, 40, 40), (22, 26, 44), (10, 12, 20)
ARCADE = dict(key='arcade', label='Arcade (dark)', id='ParryArcade', name='Parry Arcade', plasma='ParryArcade',
    win=(24, 28, 46), view=(16, 18, 32), surf=(36, 42, 66), header=(30, 34, 56), text=(236, 240, 250), muted=(150, 160, 190),
    accent=YEL, selbg=(40, 110, 220), seltext=(255, 255, 255), link=CYAN, visited=(200, 160, 250), pos=GREEN,
    neu=YEL, neg=(255, 80, 70), hover=(40, 110, 220), comp_bg=(232, 236, 244), comp_text=NAVY, icons='breeze-dark',
    solid='#1c2038', line=INK)
CABINET = dict(key='cabinet', label='Cabinet (light)', id='ParryCabinet', name='Parry Cabinet', plasma='ParryCabinet',
    win=(240, 242, 248), view=(252, 252, 255), surf=(224, 228, 238), header=(232, 236, 244), text=(20, 24, 40), muted=(96, 104, 130),
    accent=(220, 100, 0), selbg=(30, 100, 210), seltext=(255, 255, 255), link=(20, 100, 200), visited=(120, 60, 170), pos=(30, 150, 40),
    neu=(190, 140, 0), neg=(210, 40, 40), hover=(30, 100, 210), comp_bg=NAVY, comp_text=(240, 242, 248), icons='breeze',
    solid='#b8bfd6', line=INK)
VARIANTS = (ARCADE, CABINET)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is ARCADE:
        ansi = [((56, 62, 90), (130, 140, 170)), ((255, 80, 70), (255, 140, 130)), ((60, 220, 70), (150, 250, 150)), ((252, 222, 40), (255, 240, 140)),
                ((40, 150, 255), (140, 196, 255)), ((200, 120, 250), (226, 180, 255)), ((60, 230, 220), (160, 246, 240)), ((226, 230, 240), (255, 255, 255))]
    else:
        ansi = [((20, 24, 40), (96, 104, 130)), ((210, 40, 40), (232, 80, 70)), ((30, 150, 40), (50, 176, 60)), ((180, 126, 0), (206, 154, 10)),
                ((20, 100, 200), (50, 130, 226)), ((120, 60, 170), (150, 90, 200)), ((0, 140, 150), (20, 166, 176)), ((186, 190, 204), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def lifebar(x, y, w_, a=1.0, h=8):
    """a steel-rimmed lifebar: dark rim, green fill with a bright upper highlight"""
    return [rect(x, y, w_, h, hexp(STEELD, a)), rect(x, y + 1.5, w_, h - 3, hexp(GREEN, a)), rect(x, y + 1.5, w_, 1.4, hexp(GREENL, a))]
def steel(x, y, w_, h, a=1.0):
    return [rect(x, y, w_, h, hexp(STEEL, a)), rect(x, y, w_, 1, hexp(STEELL, a)), rect(x, y + h - 1, w_, 1, hexp(STEELD, a))]
def seg8(x, y, s, col, a=1.0):
    """a seven-segment '8' for the little timer box"""
    t = 1.6 * s
    return [rect(x + t, y, 4 * s, t, hexp(col, a)), rect(x + t, y + 4.5 * s, 4 * s, t, hexp(col, a)), rect(x + t, y + 9 * s, 4 * s, t, hexp(col, a)),
            rect(x, y + t, t, 3 * s, hexp(col, a)), rect(x + 4 * s + t, y + t, t, 3 * s, hexp(col, a)),
            rect(x, y + 4.5 * s + t, t, 3 * s, hexp(col, a)), rect(x + 4 * s + t, y + 4.5 * s + t, t, 3 * s, hexp(col, a))]
def timerbox(x, y, a=1.0):
    return [rect(x, y, 26, 20, hexp(STEEL, a)), rect(x + 1.5, y + 1.5, 23, 17, hexp(INK, a))] + seg8(x + 4, y + 4, 1.1, YEL, a) + seg8(x + 14, y + 4, 1.1, YEL, a)
def stock(x, y, a=1.0):
    """the orange stock-counter wedge from the bottom corners"""
    return [path(f'M{x},{y + 14} L{x + 14},{y} L{x + 14},{y + 14} Z', hexp(ORANGE, a)), rect(x + 8, y + 6, 4, 6, hexp(YEL, a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is ARCADE
    L = hexp(INK if dark else STEELD, 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += steel(x, y + 3, w_, 4) + lifebar(x, y + 8, w_)
        if n == 'topleft': out += steel(x + 10, y + 3, w_ - 10, 4) + lifebar(x + 10, y + 8, w_ - 10)
        if n == 'topright': out += steel(x, y + 3, w_ - 10, 4) + lifebar(x, y + 8, w_ - 10)
        if n == 'bottom': out += [rect(x, y + h_ - 12, w_, 7, hexp(STEELD)), rect(x, y + h_ - 11, w_, 5, hexp(BLUE))]
        if n == 'bottomleft': out += stock(x + 5, y + h_ - 22) + [rect(x + 20, y + h_ - 12, w_ - 20, 7, hexp(STEELD)), rect(x + 20, y + h_ - 11, w_ - 20, 5, hexp(BLUE))]
        if n == 'bottomright': out += [rect(x, y + h_ - 12, w_ - 10, 7, hexp(STEELD)), rect(x, y + h_ - 11, w_ - 10, 5, hexp(BLUE))]
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.98), line=L, lw=2, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.25, 5, (10, 12, 30)))
    return dict(
        dialog=box(4, 26, (24, 28, 24, 26)),
        header=dict(header=dict(borders=(16, 20, 16, 3), C=24, r=(4, 4, 0, 0), fill=cls('Background', 0.97), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else [], margins=(18, 24, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 4, 4), fill=cls('Background', 0.97), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x + (6 if n == 'bottomleft' else 0), y + h_ - 10, w_ - (6 if n in ('bottomleft', 'bottomright') else 0), 5, hexp(BLUE))] if n.startswith('bottom') else [], margins=(18, 14, 18, 20))),
        panel=dict(borders=(14, 12, 14, 12), r=4, fill=cls('Background', 0.96), line=L, lw=2, margins=(14, 5, 14, 5),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 3, hexp(GREEN))] if n == 'top' else ([rect(x, y + h_ - 5, w_, 2, hexp(BLUE))] if n == 'bottom' else []), shadow=(12, 4, 0.55 if dark else 0.2, 3, (10, 12, 30))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(6, 28, (28, 30, 28, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.2)), focus=dict(r=2, line=hexp(YEL), lw=2),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a steel-framed slot with a green lifebar under it
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(BLUE, 0.25 if dark else 0.18), line=hexp(STEEL), lw=2, extra=pill_extra(side, hexp(GREEN), 4, 3)),
            'hover': dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(STEEL, 0.22)),
            'attention': dict(borders=task_borders(side, 10, 10), r=3, fill=hexp(ORANGE, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(YEL, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Steel-framed lifebars, a blue super meter and an orange stock wedge.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = (240, 244, 252), (130, 136, 160)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is ARCADE
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 14, BH=32 + 2 + 12, rtop=4,
             shadow=(20, 0.6 if dark else 0.28, 0.08, 6, (10, 12, 30)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (4 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (4 if nn == 'topright' and not mx_ else 0)
            out += steel(x0, by0 + TT - 12, x1 - x0, 3, a) + lifebar(x0, by0 + TT - 9, x1 - x0, a)
        if nn == 'topleft':
            out += timerbox(bx0 + 12, by0 + 3, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, dark=dark: hexp(INK if dark else STEELD, 1 if act else 0.45), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp(NAVY if active else (70, 74, 96))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = RED if kind == 'close' else (GREEN if kind in ('maximize', 'restore') else BLUE)
        hw, hh = (9, 7.5) if (hov or prs) else (8, 6.5)
        out = [f'<rect x="{cx - hw}" y="{cy - hh}" width="{2 * hw}" height="{2 * hh}" rx="2" style="fill:{hx(STEEL)};fill-opacity:{op}"/>',
               f'<rect x="{cx - hw + 1.5}" y="{cy - hh + 1.5}" width="{2 * hw - 3}" height="{2 * hh - 3}" rx="1" style="fill:{hx(col if (hov or prs) else INK)};fill-opacity:{op}"/>']
        gc = '#ffffff' if (hov or prs) else hx(col)
        gs = f'stroke:{gc};stroke-opacity:{op};stroke-width:2;fill:none'
        if kind == 'close': out.append(f'<path d="M{cx - 2.6},{cy - 2.6} L{cx + 2.6},{cy + 2.6} M{cx + 2.6},{cy - 2.6} L{cx - 2.6},{cy + 2.6}" style="{gs}"/>')
        elif kind in ('maximize', 'restore'): out.append(f'<rect x="{cx - 2.6}" y="{cy - 2.6}" width="5.2" height="5.2" style="{gs}"/>')
        else: out.append(f'<path d="M{cx - 3},{cy + 1.5} L{cx + 3},{cy + 1.5}" style="{gs}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (54, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A navy HUD title bar with a steel-rimmed green lifebar and a little yellow timer box; steel badge buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.parry.{P['key']}.desktop", P['name'], 'A 2D arcade fighter HUD: steel lifebars, a yellow round timer, combo call-outs and super meters.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(YEL), hx(GREEN), 'PARRY', 'round one', 'Changa One', 'bar', letter=6, size=80))

install_widget(HERE, PKG, 'org.kde.parry.round')
write_env(ROOT, 'Parry', 'parry', VARIANTS, 'arcade', 'dark=arcade light=cabinet',
          lambda P: P['plasma'], widgets='org.kde.parry.round@120,100,480,380',
          extra={'WM_FONT': 'Changa One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
