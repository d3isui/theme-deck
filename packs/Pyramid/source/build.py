"""Pyramid — an arena show at full tilt: a light-rig pyramid over a wireframe floor, cyan neon in white outlines, hot
red-orange accents, chamfered steel. Dark 'Stage' (the lights in a black hall) and light 'Soundcheck' (the rig at noon)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
CYAN, HOT, WHITE = (36, 182, 240), (240, 84, 44), (255, 255, 255)
STAGE = dict(key='stage', label='Stage (dark)', id='PyramidStage', name='Pyramid Stage', plasma='PyramidStage',
    win=(8, 10, 16), view=(4, 6, 10), surf=(18, 22, 32), header=(10, 14, 22), text=(232, 246, 255), muted=(130, 150, 172),
    accent=CYAN, selbg=CYAN, seltext=(0, 8, 16), link=(96, 204, 250), visited=(244, 130, 96), pos=(90, 222, 160),
    neu=(250, 192, 60), neg=HOT, hover=CYAN, comp_bg=(236, 241, 245), comp_text=(10, 24, 36), icons='breeze-dark',
    solid='#05070c', edge=WHITE)
CHECK = dict(key='soundcheck', label='Soundcheck (light)', id='PyramidSoundcheck', name='Pyramid Soundcheck', plasma='PyramidSoundcheck',
    win=(236, 241, 245), view=(250, 252, 253), surf=(222, 230, 236), header=(228, 235, 240), text=(10, 24, 36), muted=(96, 112, 128),
    accent=(0, 140, 206), selbg=(0, 140, 206), seltext=(255, 255, 255), link=(0, 110, 180), visited=(200, 70, 40), pos=(0, 140, 90),
    neu=(200, 140, 0), neg=(220, 70, 40), hover=(0, 140, 206), comp_bg=(8, 10, 16), comp_text=(232, 246, 255), icons='breeze',
    solid='#dde5ea', edge=(10, 24, 36))
VARIANTS = (STAGE, CHECK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is STAGE:
        ansi = [((30, 36, 50), (100, 116, 140)), ((240, 84, 44), (255, 130, 96)), ((90, 222, 160), (150, 240, 200)), ((250, 192, 60), (255, 220, 130)),
                ((36, 182, 240), (120, 214, 250)), ((200, 110, 240), (226, 160, 250)), ((60, 230, 230), (150, 245, 245)), ((210, 224, 236), (255, 255, 255))]
    else:
        ansi = [((10, 24, 36), (96, 112, 128)), ((210, 60, 30), (236, 96, 60)), ((0, 130, 80), (0, 160, 100)), ((180, 120, 0), (210, 150, 20)),
                ((0, 110, 190), (40, 140, 220)), ((140, 60, 170), (170, 90, 200)), ((0, 130, 150), (0, 160, 176)), ((196, 206, 214), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: chamfered steel, a white edge and a cyan tube inside it
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def chamfer_line(cut, inset, paint, lw=1.5):
    """a second outline `inset` px inside a chamfered one, with its own 45° cuts"""
    c = max(cut - inset * (2 - 2 ** 0.5), 0.5)
    def ex(n, x, y, w_, h_):
        i = inset
        if n == 'topleft': return [corner_line(x + i, y + i, w_ - i, h_ - i, -c, 'tl', paint, lw)]
        if n == 'topright': return [corner_line(x, y + i, w_ - i, h_ - i, -c, 'tr', paint, lw)]
        if n == 'bottomleft': return [corner_line(x + i, y, w_ - i, h_ - i, -c, 'bl', paint, lw)]
        if n == 'bottomright': return [corner_line(x, y, w_ - i, h_ - i, -c, 'br', paint, lw)]
        if n == 'top': return [rect(x, y + i, w_, lw, paint)]
        if n == 'bottom': return [rect(x, y + h_ - i - lw, w_, lw, paint)]
        if n == 'left': return [rect(x + i, y, lw, h_, paint)]
        if n == 'right': return [rect(x + w_ - i - lw, y, lw, h_, paint)]
        return []
    return ex
def look_for(P):
    dark = P is STAGE
    EDGE = hexp(P['edge'], 0.95 if dark else 0.8)
    tube = lambda cut, b, m, fill=0.95: dict(borders=(b,) * 4, r=-cut, fill=cls('Background', fill), line=EDGE, lw=2, margins=m,
                                             extra=chamfer_line(cut, 5, cls('Highlight', 0.9 if dark else 0.8)),
                                             glow=(14, (cut,) * 4, 0.35, CYAN) if dark else None,
                                             shadow=None if dark else (14, 0, 0.18, 3, (10, 24, 36)))
    def clean(d):
        return {k: v for k, v in d.items() if v is not None}
    return dict(
        dialog=clean(tube(12, 16, (18, 18, 18, 18))),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(-12, -12, 0, 0), fill=cls('Background', 0.94), line=EDGE, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, cls('Highlight', 0.9))] if n.startswith('bottom') else [],
                                margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, -12, -12), fill=cls('Background', 0.94), line=EDGE, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, cls('Highlight', 0.9))] if n.startswith('top') else [],
                                margins=(18, 14, 18, 18))),
        panel=clean(tube(10, 14, (14, 6, 14, 6), 0.92)),
        tooltip=dict(borders=(10, 10, 10, 10), r=-6, fill=cls('Background', 0.96), line=EDGE, lw=1.5, margins=(12, 7, 12, 7)),
        widget=clean(tube(14, 18, (22, 22, 22, 20))),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=-4, fill=cls('Highlight', 0.16)), focus=dict(r=-4, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=-4, fill=cls('Highlight', 0.38)), **{'selected+hover': dict(r=-4, fill=cls('Highlight', 0.48))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=-6, fill=cls('Highlight', 0.18),
                          extra=pill_extra(side, cls('Highlight'), 2, 3, glow=[(0.3, 0, 5)] if dark else None)),
            'hover': dict(borders=task_borders(side, 10, 9), r=-6, fill=cls('Highlight', 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=-6, fill=hexp(HOT, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, INK(0.35), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Chamfered steel with a white edge and a cyan neon tube.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a light-rig pyramid on the left, an LED strip under the title; triangle buttons
def rig(cx, by, s, P, a):
    """a small pyramid lighting rig: outline, a cyan inner outline and lit bands"""
    edge = P['edge']
    out = [f'<path d="M{cx},{by - 20*s} L{cx + 16*s},{by} L{cx - 16*s},{by} Z" style="fill:none;stroke:{hx(edge)};stroke-opacity:{a};stroke-width:1.6;stroke-linejoin:miter"/>',
           f'<path d="M{cx},{by - 15*s} L{cx + 11.5*s},{by - 2.5*s} L{cx - 11.5*s},{by - 2.5*s} Z" style="fill:none;stroke:{hx(CYAN)};stroke-opacity:{a};stroke-width:1.2"/>']
    for yy, col in ((by - 6 * s, HOT), (by - 9.5 * s, CYAN)):
        hw = 11.5 * s * (yy - (by - 15 * s)) / (12.5 * s)
        out.append(f'<path d="M{cx - hw},{yy} L{cx + hw},{yy}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.4"/>')
    return out
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is STAGE
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 16, BH=32 + 2 + 12, rtop=-10, C=16,
             shadow=(26, 0.5 if dark else 0.22, 0.0 if dark else 0.08, 0 if dark else 6, CYAN if dark else (10, 24, 36)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (12 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (12 if nn == 'topright' and not mx_ else 0)
            out.append(rect(x0, by0 + TT - 2, x1 - x0, 2, hexp(CYAN, a)))
            if nn == 'top':   # an LED strip: a cyan light every 8 px, every other one hot
                for k in range(2):
                    out.append(rect(bx0 + 3 + 8 * k, by0 + TT - 6, 2, 2, hexp(HOT if k else CYAN, a * (0.9 if active else 0.5))))
        if nn == 'topleft':
            out += rig(bx0 + 30, by0 + TT - 8, 1.0, P, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['edge'], 0.95 if act else 0.35), rtop=-10, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = {'close': HOT, 'maximize': CYAN, 'restore': CYAN}.get(kind, P['edge'])
        down = kind in ('minimize',)
        tri = (f'M{cx},{cy + 6} L{cx + 7},{cy - 5} L{cx - 7},{cy - 5} Z' if down else f'M{cx},{cy - 6.5} L{cx + 7.5},{cy + 5.5} L{cx - 7.5},{cy + 5.5} Z')
        if kind == 'close': tri = f'M{cx - 6},{cy - 6} L{cx + 6},{cy - 6} L{cx + 6},{cy + 6} L{cx - 6},{cy + 6} Z'
        if hov or prs:
            out = [f'<path d="{tri}" style="fill:{hx(col)};fill-opacity:{0.8 if prs else 1};stroke:{hx(col)};stroke-width:2;stroke-linejoin:round"/>']
            if dark: out.insert(0, f'<path d="{tri}" style="fill:none;stroke:{hx(col)};stroke-opacity:0.3;stroke-width:6;stroke-linejoin:round"/>')
        else:
            out = [f'<path d="{tri}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.8;stroke-linejoin:round"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 6, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A light-rig pyramid and an LED strip; triangle buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.pyramid.{P['key']}.desktop", P['name'], 'Chamfered steel, cyan neon and a pyramid light rig.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text']), hx(CYAN), 'PYRAMID', 'lights up', 'Audiowide', 'blocks', letter=10, size=52))

install_widget(HERE, PKG, 'org.kde.pyramid.lightrig')
write_env(ROOT, 'Pyramid', 'pyramid', VARIANTS, 'stage', 'dark=stage light=soundcheck night=stage day=soundcheck',
          lambda P: P['plasma'], widgets='org.kde.pyramid.lightrig@120,100,420,440',
          extra={'WM_FONT': 'Audiowide,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
