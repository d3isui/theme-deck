"""Drive — a modern fighter's HUD: thin slanted lifebars in hot crimson-pink and electric blue, a magenta timer, a row of
slanted green drive segments, small down-arrow player markers and chrome lettering split into cyan and red like a
glitching broadcast. Dark 'Stage' and light 'Overcast'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PINK, BLUE, GREEN, LIME, MAG, NAVY, CYANAB, REDAB = (232, 36, 96), (40, 110, 230), (130, 220, 40), (210, 244, 70), (236, 80, 200), (16, 18, 34), (0, 220, 255), (255, 40, 80)
STAGE = dict(key='stage', label='Stage (dark)', id='DriveStage', name='Drive Stage', plasma='DriveStage',
    win=(18, 20, 34), view=(12, 14, 26), surf=(30, 34, 54), header=(24, 26, 44), text=(240, 242, 250), muted=(150, 156, 186),
    accent=MAG, selbg=(200, 40, 110), seltext=(255, 255, 255), link=(120, 180, 255), visited=(230, 150, 240), pos=GREEN,
    neu=(250, 200, 60), neg=(255, 70, 90), hover=(200, 40, 110), comp_bg=(240, 242, 248), comp_text=NAVY, icons='breeze-dark',
    solid='#141626', line=(6, 8, 16))
OVERCAST = dict(key='overcast', label='Overcast (light)', id='DriveOvercast', name='Drive Overcast', plasma='DriveOvercast',
    win=(244, 246, 250), view=(255, 255, 255), surf=(230, 234, 242), header=(238, 240, 246), text=(16, 18, 32), muted=(100, 106, 130),
    accent=(200, 30, 90), selbg=(40, 100, 220), seltext=(255, 255, 255), link=(30, 90, 210), visited=(150, 40, 150), pos=(60, 150, 20),
    neu=(190, 140, 0), neg=(210, 30, 70), hover=(40, 100, 220), comp_bg=NAVY, comp_text=(244, 246, 250), icons='breeze',
    solid='#d4dae8', line=(16, 18, 34))
VARIANTS = (STAGE, OVERCAST)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is STAGE:
        ansi = [((50, 54, 80), (130, 136, 166)), ((255, 70, 110), (255, 140, 170)), ((130, 220, 40), (190, 244, 120)), ((250, 200, 60), (255, 230, 140)),
                ((80, 140, 250), (160, 196, 255)), ((236, 80, 200), (246, 160, 230)), ((0, 210, 240), (130, 236, 250)), ((226, 228, 238), (255, 255, 255))]
    else:
        ansi = [((16, 18, 32), (100, 106, 130)), ((210, 30, 70), (232, 70, 110)), ((60, 150, 20), (80, 176, 40)), ((180, 126, 0), (206, 156, 10)),
                ((30, 90, 210), (60, 120, 236)), ((170, 40, 150), (200, 80, 180)), ((0, 140, 170), (20, 166, 196)), ((190, 194, 206), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def split_line(x, y, w_, h, col, a=1.0):
    """a bar with a cyan ghost above and a red ghost below, like a glitching broadcast"""
    return [rect(x, y - 1.5, w_, 1, hexp(CYANAB, 0.8 * a)), rect(x, y, w_, h, hexp(col, a)), rect(x, y + h + 0.5, w_, 1, hexp(REDAB, 0.6 * a))]
def drive(x, y, w_, a=1.0, h=6, period=24):
    """slanted green drive segments, one per 24 px"""
    out, k = [], x
    while k < x + w_ - 0.01:
        e = min(k + period - 4, x + w_)
        if e - k > 6: out.append(path(f'M{k + 3},{y} L{e},{y} L{e - 3},{y + h} L{k},{y + h} Z', hexp(GREEN if (k - x) % 48 < 24 else LIME, a)))
        k += period
    return out
def chip(x, y, w_, h, col, a=1.0):
    return [path(f'M{x + h * 0.5},{y} L{x + w_},{y} L{x + w_ - h * 0.5},{y + h} L{x},{y + h} Z', hexp(col, a))]
def marker(x, y, a=1.0, col=(255, 255, 255)):
    return [path(f'M{x},{y} L{x + 8},{y} L{x + 4},{y + 5} Z', hexp(col, a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is STAGE
    L = hexp(P['line'], 1)
    MK = (255, 255, 255) if dark else NAVY
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += split_line(x, y + 6, w_, 3, PINK)
        if n == 'topleft': out += split_line(x + 6, y + 6, w_ - 6, 3, PINK)
        if n == 'topright': out += split_line(x, y + 6, w_ - 6, 3, PINK) + marker(x + 8, y + 14, 1, MK)
        if n == 'bottom': out += drive(x, y + h_ - 12, w_)
        if n == 'bottomleft': out += chip(x + 6, y + h_ - 13, 18, 8, PINK)
        if n == 'bottomright': out += chip(x, y + h_ - 13, 14, 8, BLUE)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=24, r=r, fill=cls('Background', 0.97), line=L, lw=1.5, margins=m, extra=ex,
                               shadow=(14, r, 0.6 if dark else 0.25, 5, (10, 10, 40)))
    return dict(
        dialog=box(3, 24, (22, 26, 22, 24)),
        header=dict(header=dict(borders=(16, 18, 16, 3), C=24, r=(3, 3, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: ex(n, x, y, w_, h_) if n.startswith('top') else [], margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 18), C=24, r=(0, 0, 3, 3), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: drive(x, y + h_ - 11, w_, h=5) if n == 'bottom' else [], margins=(18, 14, 18, 20))),
        panel=dict(borders=(14, 10, 14, 10), r=3, fill=cls('Background', 0.94), line=L, lw=1.5, margins=(14, 4, 14, 4),
                   extra=lambda n, x, y, w_, h_: split_line(x, y + 3, w_, 2, PINK) if n == 'top' else [], shadow=(12, 3, 0.55 if dark else 0.2, 3, (10, 10, 40))),
        tooltip=dict(borders=(10, 10, 10, 10), r=2, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(4, 26, (28, 28, 28, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(MAG), lw=1.5),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a pink wash with a split pink underline
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(PINK, 0.24 if dark else 0.16), line=hexp(PINK), lw=1.2, extra=chain(pill_extra(side, hexp(PINK), 3, 4), pill_extra(side, hexp(CYANAB, 0.8), 1, 8))),
            'hover': dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(PINK, 0.12)),
            'attention': dict(borders=task_borders(side, 10, 10), r=2, fill=hexp(LIME, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=pill_extra(side, hexp(BLUE, 0.95), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Thin split lifebars, slanted drive segments and player markers.', stylemap(P), look_for(P))

TITLE_ON, TITLE_OFF = (244, 246, 252), (130, 136, 160)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is STAGE
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 50, TRW=24 + 14, BH=32 + 2 + 12, rtop=3,
             shadow=(20, 0.6 if dark else 0.28, 0.08, 6, (10, 10, 40)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (3 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (3 if nn == 'topright' and not mx_ else 0)
            out += split_line(x0, by0 + TT - 6, x1 - x0, 3, PINK, a)
        if nn == 'topleft':
            out += chip(bx0 + 10, by0 + 9, 32, 12, PINK, a) + chip(bx0 + 12, by0 + 11, 8, 8, (255, 255, 255), a) + marker(bx0 + 38, by0 + 5, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.45), rtop=3, extras=extras,
                       title_fill=lambda active, by0, TT: ([], hexp(NAVY if active else (70, 74, 96))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 1
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        col = PINK if kind == 'close' else (GREEN if kind in ('maximize', 'restore') else BLUE)
        hw, hh = (9, 6) if (hov or prs) else (8, 5)
        def par(dx, c, o): return f'<path d="M{cx - hw + 3 + dx},{cy - hh} L{cx + hw + dx},{cy - hh} L{cx + hw - 3 + dx},{cy + hh} L{cx - hw + dx},{cy + hh} Z" style="fill:{hx(c)};fill-opacity:{o}"/>'
        out = []
        if hov or prs: out += [par(-2, CYANAB, 0.7 * op), par(2, REDAB, 0.7 * op)]
        out.append(par(0, col, op))
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(TITLE_ON, TITLE_OFF, 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 4, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A navy HUD title bar with a thin split pink lifebar, a player chip and a down-arrow marker; slanted buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.drive.{P['key']}.desktop", P['name'], 'A modern fighter HUD: thin split lifebars, a magenta timer, drive segments and glitching chrome.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(MAG), hx(GREEN), 'DRIVE', 'ready', 'Saira ExtraCondensed', 'bar', letter=10, weight='Font.Bold', size=96))

install_widget(HERE, PKG, 'org.kde.drive.gauge')
write_env(ROOT, 'Drive', 'drive', VARIANTS, 'stage', 'dark=stage light=overcast',
          lambda P: P['plasma'], widgets='org.kde.drive.gauge@120,100,480,380',
          extra={'WM_FONT': 'Saira ExtraCondensed,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
