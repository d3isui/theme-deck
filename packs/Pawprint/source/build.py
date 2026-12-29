"""Pawprint — a little black-and-tan dog on the couch: glossy black fur, warm tan eyebrows and muzzle, huge radar
ears, a cream chest, soft grey blankets, paw prints everywhere and a bone for good behaviour.
Light 'Couch' and dark 'Nap'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
FUR, TAN, TANL, CREAMC, GREYB, PILLOW, INKC = (30, 26, 24), (190, 124, 66), (226, 176, 120), (238, 224, 202), (150, 150, 154), (170, 40, 50), (30, 26, 24)
COUCH = dict(key='couch', label='Couch (light)', id='PawprintCouch', name='Pawprint Couch', plasma='PawprintCouch',
    win=(246, 242, 236), view=(252, 250, 246), surf=(230, 226, 220), header=(238, 234, 228), text=INKC, muted=(110, 100, 92),
    accent=(170, 100, 40), selbg=(170, 100, 40), seltext=(255, 255, 255), link=(150, 80, 30), visited=(120, 60, 90), pos=(60, 130, 60),
    neu=(180, 120, 0), neg=PILLOW, hover=(170, 100, 40), comp_bg=(30, 26, 24), comp_text=CREAMC, icons='breeze',
    solid='#9a9a9e', line=(110, 96, 86))
NAP = dict(key='nap', label='Nap (dark)', id='PawprintNap', name='Pawprint Nap', plasma='PawprintNap',
    win=(30, 26, 24), view=(20, 18, 16), surf=(46, 40, 36), header=(38, 33, 30), text=(240, 230, 216), muted=(176, 156, 136),
    accent=TANL, selbg=(170, 100, 40), seltext=(255, 255, 255), link=TANL, visited=(210, 170, 180), pos=(150, 200, 130),
    neu=(240, 200, 110), neg=(240, 90, 90), hover=(170, 100, 40), comp_bg=CREAMC, comp_text=INKC, icons='breeze-dark',
    solid='#1e1a18', line=(80, 66, 56))
VARIANTS = (COUCH, NAP)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NAP:
        ansi = [((60, 52, 46), (130, 118, 108)), ((240, 100, 100), (250, 150, 146)), ((150, 200, 130), (190, 226, 170)), ((236, 190, 110), (248, 220, 170)),
                ((120, 160, 220), (170, 196, 236)), ((210, 140, 180), (230, 186, 210)), ((110, 190, 180), (166, 222, 214)), ((228, 218, 204), (255, 250, 240))]
    else:
        ansi = [((30, 26, 24), (110, 100, 92)), ((170, 40, 50), (196, 70, 76)), ((60, 120, 50), (80, 146, 70)), ((170, 110, 20), (200, 140, 40)),
                ((40, 80, 150), (66, 106, 180)), ((130, 60, 110), (160, 90, 140)), ((20, 110, 110), (40, 136, 136)), ((196, 190, 182), (255, 252, 246))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def paw(cx, cy, s, col, a=1.0, rot=0):
    """a paw print: a big pad and four toes"""
    out = [f'<ellipse cx="{cx}" cy="{cy + 1.5 * s}" rx="{3 * s:.2f}" ry="{2.4 * s:.2f}" style="fill:{hx(col)};fill-opacity:{a}"/>']
    for dx, dy in ((-3.2, -1.6), (-1.2, -3.6), (1.2, -3.6), (3.2, -1.6)):
        out.append(f'<ellipse cx="{cx + dx * s:.2f}" cy="{cy + dy * s:.2f}" rx="{1.1 * s:.2f}" ry="{1.4 * s:.2f}" style="fill:{hx(col)};fill-opacity:{a}"/>')
    if rot: out = [f'<g transform="rotate({rot} {cx} {cy})">' + ''.join(out) + '</g>']
    return out
PP = 48
def prints(dark):
    """a trail of faint paw prints across the middle"""
    col, a = (TANL, 0.09) if dark else (TAN, 0.1)
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return paw(x + 12, y + 14, 1.5, col, a) + paw(x + 34, y + 36, 1.5, col, a)
    return ex
def ears(x, y, s, a=1.0, fur=FUR):
    """two big upright radar ears, black with tan inside"""
    out = []
    for ex_ in (x, x + 13 * s):
        out += [path(f'M{ex_},{y} L{ex_ + 2 * s},{y - 13 * s} L{ex_ + 9 * s},{y} Z', hexp(fur, a)),
                path(f'M{ex_ + 2.2 * s},{y - 1 * s} L{ex_ + 3 * s},{y - 9.5 * s} L{ex_ + 7 * s},{y - 1 * s} Z', hexp(TANL, a))]
    return out
def bone(cx, cy, s, col, a=1.0):
    return [rect(cx - 5 * s, cy - 1.2 * s, 10 * s, 2.4 * s, hexp(col, a))] + [f'<circle cx="{cx + dx * s:.2f}" cy="{cy + dy * s:.2f}" r="{1.7 * s:.2f}" style="fill:{hx(col)};fill-opacity:{a}"/>' for dx, dy in ((-5, -1.3), (-5, 1.3), (5, -1.3), (5, 1.3))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NAP
    L = hexp(P['line'], 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out.append(rect(x, y + 4, w_, 3, hexp(TAN)))
        if n == 'topleft': out.append(rect(x + 8, y + 4, w_ - 8, 3, hexp(TAN)))
        if n == 'topright': out.append(rect(x, y + 4, w_ - 8, 3, hexp(TAN)))
        if n == 'bottomright': out += paw(x + w_ - 13, y + h_ - 13, 1.6, TAN if not dark else TANL, 0.8, 20)
        if n == 'bottomleft': out += bone(x + 14, y + h_ - 12, 0.9, CREAMC if dark else TANL)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=PP, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=1.5, margins=m,
                               extra=chain(prints(dark), ex), shadow=(18, r, 0.5 if dark else 0.2, 5, (40, 20, 10)))
    return dict(
        dialog=box(14, 22, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(18, 18, 18, 3), r=(14, 14, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(TAN))] if n.startswith('bottom') else []), margins=(20, 20, 20, 14)),
                    footer=dict(borders=(18, 3, 18, 18), r=(0, 0, 14, 14), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, hexp(TAN))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(20, 14, 20, 20))),
        panel=dict(borders=(20, 14, 20, 14), C=PP, tile_center=True, r=18, fill=cls('Background', 0.95), line=L, lw=1.5, margins=(18, 6, 18, 6),
                   shadow=(14, 18, 0.45 if dark else 0.18, 3, (40, 20, 10))),
        tooltip=dict(borders=(12, 12, 12, 12), r=10, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(16, 24, (28, 28, 28, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.16)), focus=dict(r=6, line=hexp(TAN), lw=1.5),
                      selected=dict(r=6, fill=cls('Highlight', 0.4)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.5))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # the focused app gets a tan collar
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(TAN, 0.25 if dark else 0.22), extra=pill_extra(side, hexp(PILLOW if not dark else TANL), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(TAN, 0.13)),
            'attention': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(PILLOW, 0.4)),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(GREYB, 0.8), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Paw-print trails, a tan collar, a bone and a paw.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NAP
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 44, TRW=24 + 14, BH=32 + 1 + 14, rtop=14,
             shadow=(22, 0.55 if dark else 0.22, 0.08, 6, (40, 20, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (14 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (14 if nn == 'topright' and not mx_ else 0)
            out.append(rect(x0, by0 + TT - 3, x1 - x0, 3, hexp(TAN, a)))
        if nn == 'topleft':   # a pair of ears peeking up over the title
            out += ears(bx0 + 14, by0 + TT - 5, 1.6, a, (96, 84, 76) if dark else FUR)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=14, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 + 0.5
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # paw buttons: pink-red to close, tan otherwise; they press down when you point at them
        col = PILLOW if kind == 'close' else (TAN if not dark else TANL)
        s_ = 1.55 if (hov or prs) else 1.3
        out = paw(cx, cy, s_, col, op)
        if hov or prs: out.insert(0, f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:{hx(col)};fill-opacity:0.2"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A pair of big ears peeking over the title; paw-print buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.pawprint.{P['key']}.desktop", P['name'], 'Black and tan fur, big ears, cosy grey blankets and paw prints.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(CREAMC if P is NAP else FUR), hx(TAN), 'Pawprint', 'getting off the couch…', 'Mali', 'bar', letter=2, weight='Font.Bold', size=72))

install_widget(HERE, PKG, 'org.kde.pawprint.pup')
write_env(ROOT, 'Pawprint', 'pawprint', VARIANTS, 'couch', 'light=couch dark=nap',
          lambda P: P['plasma'], widgets='org.kde.pawprint.pup@120,100,460,440',
          extra={'WM_FONT': 'Mali,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
