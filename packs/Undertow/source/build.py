"""Undertow — aqua ink pouring through black: slashed corners, white type, a red armband stripe, and a clock that
keeps an eye on the moon and the hour after midnight. Dark 'Tide' (black water) and light 'Shallows' (bright aqua)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
AQUA, RED, WHITE = (40, 190, 255), (226, 40, 52), (255, 255, 255)
TIDE = dict(key='tide', label='Tide (dark)', id='UndertowTide', name='Undertow Tide', plasma='UndertowTide',
    win=(8, 12, 26), view=(4, 7, 18), surf=(16, 24, 46), header=(10, 16, 34), text=(226, 244, 255), muted=(120, 150, 182),
    accent=AQUA, selbg=(20, 160, 240), seltext=(0, 10, 20), link=(110, 210, 255), visited=(220, 130, 160), pos=(80, 220, 170),
    neu=(250, 200, 70), neg=RED, hover=(20, 160, 240), comp_bg=(226, 244, 252), comp_text=(6, 14, 30), icons='breeze-dark',
    solid='#060a18', line=AQUA)
SHAL = dict(key='shallows', label='Shallows (light)', id='UndertowShallows', name='Undertow Shallows', plasma='UndertowShallows',
    win=(228, 245, 252), view=(246, 252, 255), surf=(206, 234, 248), header=(214, 238, 250), text=(6, 14, 30), muted=(70, 100, 130),
    accent=(0, 138, 220), selbg=(0, 138, 220), seltext=(255, 255, 255), link=(0, 100, 180), visited=(150, 40, 80), pos=(0, 130, 90),
    neu=(190, 120, 0), neg=(210, 30, 40), hover=(0, 138, 220), comp_bg=(8, 12, 26), comp_text=(226, 244, 255), icons='breeze',
    solid='#2abef5', line=(6, 14, 30))
VARIANTS = (TIDE, SHAL)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is TIDE:
        ansi = [((24, 34, 60), (100, 120, 156)), ((236, 60, 70), (255, 120, 120)), ((80, 220, 170), (150, 240, 210)), ((250, 200, 70), (255, 226, 140)),
                ((40, 160, 255), (120, 200, 255)), ((190, 120, 255), (220, 170, 255)), ((40, 210, 230), (140, 236, 246)), ((206, 224, 240), (255, 255, 255))]
    else:
        ansi = [((6, 14, 30), (70, 100, 130)), ((200, 30, 40), (226, 60, 66)), ((0, 120, 80), (0, 150, 100)), ((170, 110, 0), (200, 140, 20)),
                ((0, 100, 200), (30, 130, 226)), ((120, 50, 190), (150, 80, 216)), ((0, 120, 150), (0, 150, 176)), ((180, 200, 214), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: slashed corners, an aqua edge and a red armband stripe
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def armband(n, x, y, w_, h_):
    """a short red parallelogram in the top-left corner"""
    if n != 'topleft': return []
    return [path(f'M{x + 6},{y + 4} L{x + w_},{y + 4} L{x + w_ - 4},{y + 8} L{x + 2},{y + 8} Z', hexp(RED))]
def slash(side, paint, th=3):
    """the active task: a bar along the edge with slanted ends"""
    def ex(n, x, y, w_, h_):
        if side in 'tb':
            yy = y + h_ - 3 - th if side == 'b' else y + 3
            if n == ('bottom' if side == 'b' else 'top'): return [rect(x, yy, w_, th, paint)]
            if n == ('bottomleft' if side == 'b' else 'topleft'): return [path(f'M{x + w_ - 5},{yy + th} L{x + w_ - 5 + th},{yy} L{x + w_},{yy} L{x + w_},{yy + th} Z', paint)]
            if n == ('bottomright' if side == 'b' else 'topright'): return [path(f'M{x},{yy} L{x + 5},{yy} L{x + 5 - th},{yy + th} L{x},{yy + th} Z', paint)]
        else:
            xx = x + w_ - 3 - th if side == 'r' else x + 3
            if n == ('right' if side == 'r' else 'left'): return [rect(xx, y, th, h_, paint)]
        return []
    return ex
def look_for(P):
    dark = P is TIDE
    L = hexp(P['line'])
    box = lambda c, b, m: dict(borders=(b,) * 4, r=(0, -c, -c, 0), fill=cls('Background', 0.96), line=L, lw=2, margins=m, extra=armband,
                               shadow=(16, 0, 0.5 if dark else 0.25, 4, (0, 20, 50)))
    return dict(
        dialog=box(14, 16, (18, 18, 18, 18)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(0, -14, 0, 0), fill=cls('Background', 0.95), line=L, lw=2, line_sides='ltr',
                                extra=chain(armband, lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, cls('Highlight'))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, -14, 0), fill=cls('Background', 0.95), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, cls('Highlight'))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), r=(0, -10, -10, 0), fill=cls('Background', 0.95), line=L, lw=2, margins=(14, 4, 14, 4), extra=armband,
                   shadow=(12, 0, 0.5 if dark else 0.25, 2, (0, 20, 50))),
        tooltip=dict(borders=(10, 10, 10, 10), r=(0, -6, -6, 0), fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(18, 20, (24, 22, 24, 22)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=(0, -4, -4, 0), fill=cls('Highlight', 0.16)), focus=dict(r=(0, -4, -4, 0), line=cls('Highlight'), lw=1.5),
                      selected=dict(r=(0, -4, -4, 0), fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=(0, -4, -4, 0), fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=(0, -6, -6, 0), fill=cls('Highlight', 0.2), extra=slash(side, cls('Highlight'))),
            'hover': dict(borders=task_borders(side, 10, 9), r=(0, -6, -6, 0), fill=cls('Highlight', 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=(0, -6, -6, 0), fill=hexp(RED, 0.4), extra=slash(side, hexp(RED))),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=slash(side, cls('Text', 0.35), 2)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Slashed corners, an aqua edge and a red armband stripe.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: an aqua slash and a red band by the title; slanted buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is TIDE
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 14, BH=32 + 2 + 12, rtop=0,
             shadow=(24, 0.55 if dark else 0.25, 0.1, 6, (0, 20, 50)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 3, bw, 3, hexp(AQUA if dark else P['line'], a)))
        if nn == 'topleft':
            out.append(path(f'M{bx0 + 8},{by0 + TT - 3} L{bx0 + 22},{by0 + 5} L{bx0 + 52},{by0 + 5} L{bx0 + 38},{by0 + TT - 3} Z', hexp(AQUA, a)))
            out.append(path(f'M{bx0 + 30},{by0 + TT - 3} L{bx0 + 44},{by0 + 5} L{bx0 + 50},{by0 + 5} L{bx0 + 36},{by0 + TT - 3} Z', hexp(RED, a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(AQUA if (P is TIDE) else P['line'], 0.9 if act else 0.35), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = RED if kind == 'close' else (AQUA if dark else P['line'])
        shape = f'M{cx - 7},{cy + 6} L{cx - 3},{cy - 6} L{cx + 7},{cy - 6} L{cx + 3},{cy + 6} Z'
        G = {'close': f'M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
        if hov or prs:
            out = [f'<path d="{shape}" style="fill:{hx(col)};fill-opacity:{0.8 if prs else 1}"/>']
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["win"])};stroke-width:1.8;stroke-linecap:square"/>')
        else:
            out = [f'<path d="{shape}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.8;stroke-linejoin:miter"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 4, (60, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'An aqua slash and a red band by the title; slanted buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.undertow.{P['key']}.desktop", P['name'], 'Aqua ink, black water, a red stripe and the moon.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(WHITE if P is TIDE else P['text']), hx(RED), 'UNDERTOW', 'the hour after midnight', 'Oxanium', 'bar', letter=10, weight='Font.DemiBold', size=52))

install_widget(HERE, PKG, 'org.kde.undertow.tideclock')
write_env(ROOT, 'Undertow', 'undertow', VARIANTS, 'tide', 'dark=tide light=shallows night=tide day=shallows',
          lambda P: P['plasma'], widgets='org.kde.undertow.tideclock@120,100,440,440',
          extra={'WM_FONT': 'Oxanium,11,-1,5,600,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
