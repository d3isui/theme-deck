"""Critical — a giant robot seen through a command-centre HUD: a black screen ruled with orange-red technical
wireframe, corner brackets, tick scales, hexagon gauges, hazard triangles and stray purple and green readouts.
Dark 'Alert' and light 'Readout'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
HUD, HUDD, RED, PUR, GRN, BLK = (240, 96, 44), (150, 56, 30), (226, 40, 40), (140, 80, 196), (116, 226, 70), (10, 8, 10)
ALERT = dict(key='alert', label='Alert (dark)', id='CriticalAlert', name='Critical Alert', plasma='CriticalAlert',
    win=(12, 10, 12), view=(6, 4, 6), surf=(26, 20, 22), header=(18, 14, 16), text=(250, 226, 210), muted=(190, 130, 104),
    accent=HUD, selbg=(150, 50, 24), seltext=(255, 255, 255), link=(250, 160, 100), visited=(196, 160, 240), pos=GRN,
    neu=(250, 180, 50), neg=RED, hover=(150, 50, 24), comp_bg=(240, 232, 226), comp_text=BLK, icons='breeze-dark',
    solid='#0a080a', line=HUDD)
READ = dict(key='readout', label='Readout (light)', id='CriticalReadout', name='Critical Readout', plasma='CriticalReadout',
    win=(240, 234, 228), view=(248, 244, 240), surf=(226, 218, 210), header=(234, 226, 218), text=BLK, muted=(110, 80, 64),
    accent=(200, 70, 20), selbg=(200, 70, 20), seltext=(255, 255, 255), link=(170, 60, 20), visited=(110, 60, 150), pos=(50, 130, 30),
    neu=(170, 110, 0), neg=(190, 30, 30), hover=(200, 70, 20), comp_bg=(12, 10, 12), comp_text=(250, 226, 210), icons='breeze',
    solid='#2a1e1c', line=(200, 80, 30))
VARIANTS = (ALERT, READ)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is ALERT:
        ansi = [((50, 40, 40), (120, 104, 100)), ((240, 70, 60), (255, 136, 120)), ((116, 226, 70), (176, 244, 140)), ((250, 180, 50), (252, 214, 140)),
                ((110, 140, 240), (166, 190, 250)), ((160, 100, 220), (200, 160, 240)), ((70, 200, 200), (150, 230, 230)), ((226, 214, 206), (255, 250, 244))]
    else:
        ansi = [((12, 10, 12), (110, 80, 64)), ((190, 30, 30), (216, 66, 56)), ((50, 130, 30), (70, 156, 50)), ((170, 110, 0), (200, 140, 10)),
                ((40, 70, 170), (66, 96, 200)), ((120, 60, 160), (150, 90, 190)), ((0, 120, 130), (20, 146, 156)), ((196, 186, 180), (255, 252, 246))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

TK = 8
def ticks(x, y, w_, col, a=1.0, up=False):
    """a tick scale: short ticks every 8 px, a longer one every fourth"""
    out, k, i = [], x, 0
    while k < x + w_ - 0.01:
        h = 5 if i % 4 == 0 else 2.5
        out.append(rect(k, y - h if up else y, 1, h, hexp(col, a)))
        k += TK; i += 1
    return out
def bracket(x, y, sx, sy, col, a=1.0, L=12):
    return path(f'M{x},{y} L{x + sx * L},{y} L{x + sx * L},{y + sy * 2} L{x + sx * 2},{y + sy * 2} L{x + sx * 2},{y + sy * L} L{x},{y + sy * L} Z', hexp(col, a))
def hexo(cx, cy, r, col, a=1.0, sw=1.2, fill=None):
    pts = ' '.join(f'{cx + r * math.cos(math.radians(60 * i)):.2f},{cy + r * math.sin(math.radians(60 * i)):.2f}' for i in range(6))
    return f'<polygon points="{pts}" style="fill:{hx(fill) if fill else "none"};fill-opacity:{a};stroke:{hx(col)};stroke-opacity:{a};stroke-width:{sw}"/>'
def hazard(cx, cy, s, col, a=1.0, ink=BLK):
    return [path(f'M{cx},{cy - 5 * s} L{cx + 5.5 * s},{cy + 4.5 * s} L{cx - 5.5 * s},{cy + 4.5 * s} Z', hexp(col, a)),
            rect(cx - 0.6 * s, cy - 2 * s, 1.2 * s, 3.6 * s, hexp(ink, a)), rect(cx - 0.6 * s, cy + 2.4 * s, 1.2 * s, 1.1 * s, hexp(ink, a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is ALERT
    L = hexp(P['line'], 0.9)
    HC = HUD if dark else (200, 80, 30)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'topleft': out.append(bracket(x + 3, y + 3, 1, 1, HC))
        if n == 'topright': out += [bracket(x + w_ - 3, y + 3, -1, 1, HC)] + hazard(x + w_ - 26, y + 14, 1.1, RED)
        if n == 'bottomleft': out.append(bracket(x + 3, y + h_ - 3, 1, -1, HC))
        if n == 'bottomright': out.append(bracket(x + w_ - 3, y + h_ - 3, -1, -1, HC))
        if n == 'bottom': out += ticks(x, y + h_ - 6, w_, HC, 0.6, up=True)
        if n == 'left': out += [rect(x + 6, y, 1, h_, hexp(PUR, 0.5))]
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=TK * 4, r=r, fill=cls('Background', 0.97), line=L, lw=1, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.22, 4, (80, 20, 0) if dark else (0, 0, 0)))
    return dict(
        dialog=box(0, 22, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=0, fill=cls('Background', 0.96), line=L, lw=1, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 1.5, w_, 1.5, hexp(HC))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), C=TK * 4, r=0, fill=cls('Background', 0.96), line=L, lw=1, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 1.5, hexp(HC))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 18))),
        panel=dict(borders=(12, 10, 12, 10), C=TK * 4, r=0, fill=cls('Background', 0.96), line=L, lw=1, margins=(12, 4, 12, 4),
                   extra=lambda n, x, y, w_, h_: ticks(x, y + 2, w_, HC, 0.5) if n == 'top' else [], shadow=(10, 0, 0.5 if dark else 0.2, 2, (0, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.98), line=hexp(HC), lw=1, margins=(12, 7, 12, 7)),
        widget=box(0, 24, (26, 26, 26, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, line=hexp(HC, 0.7), lw=1), focus=dict(r=0, line=hexp(HC), lw=1),
                      selected=dict(r=0, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is bracketed in HUD orange
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(HUD, 0.15 if dark else 0.2), line=hexp(HC, 0.9), lw=1, extra=pill_extra(side, hexp(GRN if dark else (50, 130, 30)), 2, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=0, line=hexp(HC, 0.5), lw=1),
            'attention': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(RED, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(PUR, 0.8), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'HUD corner brackets, tick scales and a hazard triangle.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is ALERT
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 48, TRW=24 + 12, BH=32 + 1 + 12, rtop=0,
             shadow=(18, 0.65 if dark else 0.24, 0.1 if dark else 0.04, 4, HUD if dark else (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        HC = HUD if dark else (200, 80, 30)
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 1.5, bw, 1.5, hexp(HC, a))] + ticks(bx0, by0 + TT - 2, bw, HC, 0.5 * a, up=True)
        if nn == 'topleft':
            out += [hexo(bx0 + 20, by0 + 15, 9, HC, a, 1.4), hexo(bx0 + 20, by0 + 15, 4.5, GRN, a, 1, GRN)] + hazard(bx0 + 40, by0 + 16, 1.3, RED, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.9 if act else 0.35), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        lit = hov or prs
        if kind == 'close':
            return '\n'.join(hazard(cx, cy + 0.5, 1.4, RED if lit else (HUD if dark else (200, 80, 30)), op, BLK))
        col = GRN if kind in ('maximize', 'restore') else PUR
        return '\n'.join([hexo(cx, cy, 7.5, col, op, 1.4, col if lit else None), hexo(cx, cy, 3, col, op, 1, col)])
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 4, (64, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A hexagon gauge and a hazard triangle over a tick scale; hex and hazard buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.critical.{P['key']}.desktop", P['name'], 'Black HUD, orange wireframe, hexagon gauges and hazard triangles.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(HUD), hx(RED), 'CRITICAL', 'systems coming online', 'Share Tech Mono', 'bar', letter=10, size=56))

install_widget(HERE, PKG, 'org.kde.critical.readout')
write_env(ROOT, 'Critical', 'critical', VARIANTS, 'alert', 'dark=alert light=readout',
          lambda P: P['plasma'], widgets='org.kde.critical.readout@120,100,460,440',
          extra={'WM_FONT': 'Share Tech Mono,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
