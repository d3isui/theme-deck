"""Bauhaus — primary red, yellow and blue on paper or charcoal: heavy black rules, circle/square/triangle
buttons, a geometric poster for a desktop. Light 'Paper', dark 'Charcoal'."""
import sys, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PAPER = dict(key='paper', label='Paper (light)', id='BauhausPaper', name='Bauhaus Paper',
    win=(240, 235, 222), view=(248, 245, 236), surf=(228, 221, 204), header=(240, 235, 222), text=(24, 22, 20), muted=(108, 102, 94),
    accent=(22, 77, 160), selbg=(22, 77, 160), seltext=(255, 255, 255), link=(22, 77, 160), visited=(120, 60, 140), pos=(30, 120, 70),
    neu=(206, 146, 0), neg=(205, 40, 28), hover=(213, 43, 30), comp_bg=(30, 29, 28), comp_text=(240, 235, 222), icons='breeze',
    red=(213, 43, 30), yel=(242, 184, 0), blu=(22, 77, 160), ink=(24, 22, 20))
CHARCOAL = dict(key='charcoal', label='Charcoal (dark)', id='BauhausCharcoal', name='Bauhaus Charcoal',
    win=(30, 29, 28), view=(22, 21, 20), surf=(46, 44, 41), header=(30, 29, 28), text=(240, 235, 222), muted=(160, 154, 144),
    accent=(250, 196, 20), selbg=(250, 196, 20), seltext=(20, 20, 20), link=(110, 160, 240), visited=(200, 140, 220), pos=(90, 190, 120),
    neu=(250, 196, 20), neg=(238, 70, 52), hover=(232, 64, 48), comp_bg=(240, 235, 222), comp_text=(24, 22, 20), icons='breeze-dark',
    red=(232, 64, 48), yel=(250, 196, 20), blu=(64, 120, 210), ink=(240, 235, 222))
VARIANTS = (PAPER, CHARCOAL)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PAPER:
        ansi = [((24, 22, 20), (108, 102, 94)), ((205, 40, 28), (232, 80, 60)), ((30, 120, 70), (60, 150, 96)), ((196, 140, 0), (232, 176, 20)),
                ((22, 77, 160), (60, 116, 196)), ((140, 50, 120), (176, 90, 156)), ((20, 120, 140), (50, 156, 176)), ((200, 194, 180), (252, 250, 244))]
    else:
        ansi = [((46, 44, 41), (120, 114, 106)), ((238, 70, 52), (255, 120, 100)), ((90, 190, 120), (140, 220, 160)), ((250, 196, 20), (255, 220, 110)),
                ((64, 120, 210), (120, 164, 236)), ((200, 110, 190), (226, 160, 220)), ((70, 180, 196), (130, 214, 226)), ((210, 204, 192), (255, 252, 244))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: heavy rules, primary corner marks
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
RED, YEL, BLU = cls('NegativeText'), cls('NeutralText'), cls('LinkText')
def heavy(n, x, y, w_, h_):
    return inner_line(n, x, y, w_, h_, 0, 0, INK()) + inner_line(n, x, y, w_, h_, 0, 1, INK()) + inner_line(n, x, y, w_, h_, 0, 2, INK())
def marks(n, x, y, w_, h_):
    if n == 'topleft': return [rect(x + 6, y + 6, 6, 6, RED)]
    if n == 'bottomright': return [path(f'M{x+w_-6},{y+h_-12} L{x+w_-6},{y+h_-6} L{x+w_-12},{y+h_-6} Z', BLU)]
    return []
look = dict(
    dialog=dict(borders=(14, 14, 14, 14), r=0, fill=cls('Background', 0.99), extra=chain(heavy, marks), margins=(16, 16, 16, 16)),
    header=dict(header=dict(borders=(14, 14, 14, 4), r=0, fill=cls('Background', 0.99),
                            extra=lambda n, x, y, w_, h_: (heavy(n, x, y, w_, h_ + 8) + marks(n, x, y, w_, h_ + 8) if not n.startswith('bottom')
                                                           else [rect(x, y + h_ - 3, w_, 3, INK())]),
                            margins=(16, 16, 16, 16)),
                footer=dict(borders=(14, 4, 14, 14), r=0, fill=cls('Background', 0.99),
                            extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 3, INK())] if n.startswith('top') else heavy(n, x, y - 8, w_, h_ + 8) + marks(n, x, y - 8, w_, h_ + 8)),
                            margins=(16, 16, 16, 16))),
    panel=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.98), extra=heavy, margins=(8, 3, 8, 3)),
    tooltip=dict(borders=(8, 8, 8, 8), r=0, fill=cls('Background'), extra=heavy, margins=(10, 7, 10, 7)),
    widget=dict(borders=(14, 14, 14, 14), r=0, fill=cls('Background', 0.96), extra=chain(heavy, marks), margins=(18, 18, 18, 18)),
    viewitem=dict(borders=(6, 6, 6, 6), margins=(9, 5, 9, 5),
                  hover=dict(r=0, line=INK(0.5)), focus=dict(r=0, line=INK()),
                  selected=dict(r=0, fill=cls('Highlight')), **{'selected+hover': dict(r=0, fill=cls('Highlight'), line=INK())}),
    task_pad=(6, 2),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 10, 8)),
        'focus': dict(borders=task_borders(side, 10, 8), r=0, line=INK(), extra=pill_extra(side, RED, 4, 0)),
        'hover': dict(borders=task_borders(side, 10, 8), r=0, line=INK(0.5)),
        'attention': dict(borders=task_borders(side, 10, 8), r=0, fill=YEL),
        'minimized': dict(borders=task_borders(side, 10, 8), extra=pill_extra(side, INK(0.3), 2, 0)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Bauhaus'
STYLE_SVGS = style_pack(DT, 'Bauhaus', 'Bauhaus', 'Heavy black rules and primary corner marks. Follows your colour scheme.', stylemap(PAPER), look)

# ------------------------------------------------------------------ aurorae: heavy frame, shape buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=8, PR=8, PT=6, PB=10, TT=36, BORD=3, TLW=8 + 74, TRW=8 + 12, BH=10 + 3 + 6, rtop=0,
             shadow=(10, 0.30, 0.14, 4, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        out = []
        nn = n[4:] if n.startswith('max-') else n
        ink = P['ink'] if active else P['muted']
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + 36 - 3, bw, 3, hexp(ink)))
        if not n.startswith('max-'):   # 3px frame
            if nn in ('topleft', 'top', 'topright'): out.append(rect(bx0, by0, bw, 3, hexp(ink)))
            if nn in ('topleft', 'left', 'bottomleft'): out.append(rect(bx0, by0, 3, bh, hexp(ink)))
            if nn in ('topright', 'right', 'bottomright'): out.append(rect(bx0 + bw - 3, by0, 3, bh, hexp(ink)))
            if nn.startswith('bottom'): out.append(rect(bx0, by0 + bh - 3, bw, 3, hexp(ink)))
        if nn == 'topleft':   # the composition
            a = 1 if active else 0.35
            x0 = bx0 + (12 if not n.startswith('max-') else 10); cy = by0 + 17
            out.append(f'<circle cx="{x0+8}" cy="{cy}" r="8" style="fill:{hx(P["red"])};fill-opacity:{a}"/>')
            out.append(f'<rect x="{x0+20}" y="{cy-8}" width="16" height="16" style="fill:{hx(P["yel"])};fill-opacity:{a}"/>')
            out.append(f'<path d="M{x0+40},{cy+8} L{x0+49},{cy-8} L{x0+58},{cy+8} Z" style="fill:{hx(P["blu"])};fill-opacity:{a}"/>')
            out.append(rect(x0 + 66, by0 + 3, 3, 30, hexp(ink)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=None, rtop=0, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def shape(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        col = {'close': P['red'], 'minimize': P['yel'], 'maximize': P['blu'], 'restore': P['blu']}.get(kind, P['muted'])
        if dim: col = P['muted']
        op = 0.35 if st.startswith('deactivated') else 1
        if kind == 'close': body = f'<circle cx="{cx}" cy="{cy}" r="8.5" style="fill:{hx(col)};fill-opacity:{op}"/>'
        elif kind == 'minimize': body = f'<path d="M{cx-9},{cy+7.5} L{cx},{cy-8.5} L{cx+9},{cy+7.5} Z" style="fill:{hx(col)};fill-opacity:{op}"/>'
        elif kind in ('maximize', 'restore'): body = f'<rect x="{cx-8}" y="{cy-8}" width="16" height="16" style="fill:{hx(col)};fill-opacity:{op}"/>'
        else: body = f'<rect x="{cx-6}" y="{cy-6}" width="12" height="12" style="fill:none;stroke:{hx(col)};stroke-width:2;stroke-opacity:{op}"/>'
        out = [body]
        if hov or prs:
            k = '#141414' if kind == 'minimize' else '#ffffff'
            G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'minimize': f'M{cx-3},{cy+3} L{cx+3},{cy+3}',
                 'maximize': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+3.5} L{cx-3.5},{cy+3.5} Z',
                 'restore': f'M{cx-3.5},{cy-1} L{cx+1},{cy-1} L{cx+1},{cy+3.5} L{cx-3.5},{cy+3.5} Z'}.get(kind, '')
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{k};stroke-width:{2.2 if prs else 1.8};stroke-linecap:square"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, shape, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['ink'], P['muted'], 'Left'),
               rc_layout(g, (7, 7), (10, 10), 22, 22, 22, 8, (86, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'Heavy frame, a circle-square-triangle mark and shape buttons')

# ------------------------------------------------------------------ wallpaper: a poster composition
import cv2
def wall(P):
    def make(W, H):
        s_ = H / 1440; AA = cv2.LINE_AA
        img = np.zeros((H, W, 3), np.uint8) + np.array(P['win'], np.uint8)
        C = lambda c: [int(v) for v in c]
        ink = C(P['ink'])
        cv2.circle(img, (int(0.70 * W), int(0.42 * H)), int(330 * s_), C(P['red']), -1, AA)
        cv2.rectangle(img, (int(0.50 * W), int(0.56 * H)), (int(0.62 * W), int(0.86 * H)), C(P['blu']), -1, AA)
        tri = np.array([(int(0.80 * W), int(0.92 * H)), (int(0.90 * W), int(0.62 * H)), (int(1.00 * W), int(0.92 * H))])
        cv2.fillPoly(img, [tri], C(P['yel']), AA)
        cv2.circle(img, (int(0.36 * W), int(0.70 * H)), int(110 * s_), C(P['yel']), -1, AA)
        # heavy rules
        cv2.rectangle(img, (int(0.30 * W), int(0.20 * H)), (int(0.95 * W), int(0.20 * H) + int(10 * s_)), ink, -1)
        cv2.rectangle(img, (int(0.44 * W), int(0.10 * H)), (int(0.44 * W) + int(10 * s_), int(0.95 * H)), ink, -1)
        cv2.line(img, (int(0.28 * W), int(0.98 * H)), (int(0.82 * W), int(0.12 * H)), ink, max(2, int(4 * s_)), AA)
        cv2.circle(img, (int(0.70 * W), int(0.42 * H)), int(420 * s_), ink, max(1, int(3 * s_)), AA)
        # grain
        img = np.clip(img.astype(np.int16) + np.random.default_rng(2).normal(0, 3, (H, W, 1)).astype(np.int16), 0, 255).astype(np.uint8)
        return Image.fromarray(img)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.bauhaus.{P['key']}.desktop", P['name'], 'Primary colours, heavy rules, shape buttons.', P['id'], 'Bauhaus', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['ink']), hx(P['red']), 'bauhaus', '', 'Jost', 'blocks', letter=2, weight='Font.Bold', size=60))

install_widget(HERE, PKG, 'org.kde.bauhaus.composition')
write_env(ROOT, 'Bauhaus', 'bauhaus', VARIANTS, 'paper', 'light=paper dark=charcoal day=paper night=charcoal', lambda P: 'Bauhaus',
          widgets='org.kde.bauhaus.composition@60,80,420,360',
          extra={'WM_FONT': 'Jost,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
