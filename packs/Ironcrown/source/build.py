"""Ironcrown — a grim dark-fantasy cover: a towering iron king in a storm, tarnished gold filigree framing everything,
blackened iron with rivets, crows wheeling and a drop of blood red. Dark 'Storm' and light 'Ash'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
GOLD, GOLDD, IRON, BLOOD, STORMB = (196, 160, 96), (120, 92, 50), (52, 56, 62), (150, 20, 24), (70, 96, 130)
STORM = dict(key='storm', label='Storm (dark)', id='IroncrownStorm', name='Ironcrown Storm', plasma='IroncrownStorm',
    win=(20, 24, 30), view=(12, 15, 20), surf=(32, 38, 46), header=(26, 30, 38), text=(226, 222, 210), muted=(150, 150, 146),
    accent=GOLD, selbg=(130, 30, 32), seltext=(255, 244, 230), link=(170, 196, 226), visited=(196, 170, 200), pos=(130, 190, 120),
    neu=GOLD, neg=(220, 70, 60), hover=(130, 30, 32), comp_bg=(226, 222, 212), comp_text=(20, 24, 30), icons='breeze-dark',
    solid='#161b22', line=GOLDD)
ASH = dict(key='ash', label='Ash (light)', id='IroncrownAsh', name='Ironcrown Ash', plasma='IroncrownAsh',
    win=(226, 222, 212), view=(238, 235, 228), surf=(210, 204, 192), header=(216, 211, 200), text=(24, 24, 26), muted=(96, 94, 90),
    accent=(130, 96, 30), selbg=(130, 24, 26), seltext=(255, 248, 236), link=(50, 70, 110), visited=(100, 60, 100), pos=(40, 100, 40),
    neu=(140, 100, 10), neg=(150, 20, 24), hover=(130, 24, 26), comp_bg=(20, 24, 30), comp_text=(226, 222, 210), icons='breeze',
    solid='#a8a49a', line=(90, 70, 40))
VARIANTS = (STORM, ASH)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is STORM:
        ansi = [((46, 52, 60), (116, 120, 126)), ((220, 76, 66), (240, 136, 126)), ((130, 190, 120), (176, 220, 166)), ((210, 176, 100), (236, 210, 150)),
                ((110, 146, 200), (160, 190, 226)), ((176, 130, 180), (210, 176, 214)), ((100, 170, 176), (156, 206, 210)), ((210, 206, 196), (250, 248, 240))]
    else:
        ansi = [((24, 24, 26), (96, 94, 90)), ((150, 20, 24), (180, 50, 50)), ((40, 100, 40), (60, 126, 60)), ((130, 96, 20), (160, 126, 40)),
                ((40, 60, 120), (66, 90, 150)), ((100, 50, 100), (130, 80, 130)), ((20, 100, 106), (40, 126, 130)), ((180, 176, 166), (250, 248, 240))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

RP = 24
def filigree(n, x, y, w_, h_, a=1.0):
    """gold corner filigree: a bracket with a spike and a curl, mirrored to each corner"""
    if n not in ('topleft', 'topright', 'bottomleft', 'bottomright'): return []
    sx = 1 if 'left' in n else -1; sy = 1 if n.startswith('top') else -1
    ox = x + (3 if sx > 0 else w_ - 3); oy = y + (3 if sy > 0 else h_ - 3)
    P_ = lambda dx, dy: f'{ox + sx * dx:.2f},{oy + sy * dy:.2f}'
    return [path(f'M{P_(0, 0)} L{P_(16, 0)} L{P_(16, 2)} L{P_(2, 2)} L{P_(2, 16)} L{P_(0, 16)} Z', hexp(GOLD, a)),
            path(f'M{P_(4, 4)} L{P_(11, 4)} L{P_(4, 11)} Z', hexp(GOLD, a)),
            f'<path d="M{P_(6, 2)} Q{P_(9, 8)} {P_(14, 6)}" style="fill:none;stroke:{hx(GOLD)};stroke-opacity:{a};stroke-width:1"/>',
            f'<path d="M{P_(2, 6)} Q{P_(8, 9)} {P_(6, 14)}" style="fill:none;stroke:{hx(GOLD)};stroke-opacity:{a};stroke-width:1"/>']
def rivets(n, x, y, w_, h_, col, a=1.0):
    """rivets along the iron edge, one every 24 px"""
    if n == 'top': return [f'<circle cx="{x + 12}" cy="{y + 7}" r="1.6" style="fill:{hx(col)};fill-opacity:{a}"/>']
    if n == 'bottom': return [f'<circle cx="{x + 12}" cy="{y + h_ - 7}" r="1.6" style="fill:{hx(col)};fill-opacity:{a}"/>']
    if n == 'left': return [f'<circle cx="{x + 7}" cy="{y + 12}" r="1.6" style="fill:{hx(col)};fill-opacity:{a}"/>']
    if n == 'right': return [f'<circle cx="{x + w_ - 7}" cy="{y + 12}" r="1.6" style="fill:{hx(col)};fill-opacity:{a}"/>']
    return []
def crow(x, y, s, col, a=1.0):
    """a crow in flight: two angled wings"""
    return path(f'M{x},{y} Q{x + 3 * s},{y - 3 * s} {x + 6 * s},{y - 1 * s} Q{x + 7 * s},{y - 0.4 * s} {x + 7.5 * s},{y + 0.6 * s} Q{x + 8 * s},{y - 0.4 * s} {x + 9 * s},{y - 1 * s} Q{x + 12 * s},{y - 3 * s} {x + 15 * s},{y} Q{x + 11 * s},{y - 1 * s} {x + 7.5 * s},{y + 2 * s} Q{x + 4 * s},{y - 1 * s} {x},{y} Z', hexp(col, a))
def gem(cx, cy, r, col, a=1.0):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r + 2}" style="fill:{hx(GOLDD)};fill-opacity:{a}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r + 2}" style="fill:none;stroke:{hx(GOLD)};stroke-opacity:{a};stroke-width:1.2"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{a}"/>',
            f'<circle cx="{cx - r * 0.35:.2f}" cy="{cy - r * 0.35:.2f}" r="{r * 0.3:.2f}" style="fill:#ffffff;fill-opacity:{0.6 * a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is STORM
    L = hexp(GOLDD if dark else (60, 50, 34), 1)
    RV = (110, 116, 124) if dark else (90, 86, 80)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=RP, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m,
                               extra=chain(lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 5, hexp(GOLD, 0.45)), filigree, lambda n, x, y, w_, h_: rivets(n, x, y, w_, h_, RV, 0.8)),
                               shadow=(20, r, 0.65 if dark else 0.3, 6, (0, 0, 0)))
    return dict(
        dialog=box(2, 20, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(18, 18, 18, 3), r=(2, 2, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: filigree(n, x, y, w_, h_) + ([rect(x, y + h_ - 2, w_, 2, hexp(GOLD, 0.8))] if n.startswith('bottom') else []), margins=(20, 20, 20, 14)),
                    footer=dict(borders=(18, 3, 18, 18), r=(0, 0, 2, 2), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: filigree(n, x, y, w_, h_) + ([rect(x, y, w_, 2, hexp(GOLD, 0.8))] if n.startswith('top') else []), margins=(20, 14, 20, 20))),
        panel=dict(borders=(18, 12, 18, 12), C=RP, r=2, fill=cls('Background', 0.96), line=L, lw=2, margins=(18, 5, 18, 5),
                   extra=chain(filigree, lambda n, x, y, w_, h_: [rect(x, y + 4, w_, 1, hexp(GOLD, 0.4))] if n == 'top' else []), shadow=(14, 2, 0.6 if dark else 0.25, 3, (0, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=2, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(2, 22, (28, 28, 28, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=1, fill=cls('Highlight', 0.18)), focus=dict(r=1, line=hexp(GOLD), lw=1.2),
                      selected=dict(r=1, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=1, fill=cls('Highlight', 0.6))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is set in a gold frame with a blood-red bar
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=2, fill=hexp(BLOOD, 0.25), line=hexp(GOLD, 0.8), lw=1.2, extra=pill_extra(side, hexp(GOLD), 2, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=2, fill=hexp(GOLD, 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=2, fill=hexp(BLOOD, 0.55)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(GOLDD, 0.8), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Gold filigree corners, iron rivets and a gold inner rule.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is STORM
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 20, BH=32 + 2 + 20, rtop=2,
             shadow=(26, 0.7 if dark else 0.3, 0.06, 8, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 4, bw, 1, hexp(GOLD, 0.6 * a)), rect(bx0, by0 + TT - 2, bw, 2, hexp(GOLD, a))]
        if nn in ('topleft', 'topright') and not n.startswith('max-'):
            out += filigree(nn, bx0, by0, bw, 22, a)
        if nn == 'topleft':
            ccol = (10, 12, 16) if dark else (40, 40, 44)
            out += [crow(bx0 + 26, by0 + 18, 1.3, ccol if not dark else (150, 156, 166), a), crow(bx0 + 48, by0 + 12, 0.9, ccol if not dark else (120, 126, 136), a * 0.8)]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(GOLDD if dark else (60, 50, 34), 1 if act else 0.4), rtop=2, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # gems in gold sockets: blood for close, storm-blue for the rest; pointing at one makes it glow
        col = BLOOD if kind == 'close' else STORMB
        if hov or prs: col = tuple(min(255, int(c * 1.6) + 30) for c in col)
        out = gem(cx, cy, 4.5, col, op)
        if hov or prs: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:{hx(col)};fill-opacity:0.3"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(GOLD if dark else (90, 66, 20), P['muted'], 'Center'), rc_layout(g, (8, 8), (18, 18), 22, 22, 22, 4, (72, 72)))
    aurorae_meta(AU, P['id'], P['name'], 'Gold filigree and crows in the title bar; gems in gold sockets')

for P in VARIANTS:
    lnf(PKG, f"org.kde.ironcrown.{P['key']}.desktop", P['name'], 'Blackened iron, tarnished gold filigree, storm blue, crows and blood red.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(GOLD if P is STORM else (60, 46, 20)), hx(BLOOD), 'IRONCROWN', 'the crown is heavy', 'IM FELL English SC', 'bar', letter=8, size=64))

install_widget(HERE, PKG, 'org.kde.ironcrown.flasks')
write_env(ROOT, 'Ironcrown', 'ironcrown', VARIANTS, 'storm', 'dark=storm light=ash night=storm day=ash',
          lambda P: P['plasma'], widgets='org.kde.ironcrown.flasks@120,100,460,440',
          extra={'WM_FONT': 'IM FELL English SC,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
