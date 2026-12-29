"""Scythe — a ghoulish cartoon about two kids who won a bet against death itself: a grungy sprayed lime backdrop, a
tattered black robe with a red lining, bone white, a steel scythe blade and a grin of skulls.
Light 'Limbo' and dark 'Underworld'."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
LIME, LIMED, ROBE, BONE, LINING, BLADE = (150, 200, 40), (96, 146, 20), (16, 16, 16), (242, 240, 230), (210, 40, 30), (150, 160, 180)
LIMBO = dict(key='limbo', label='Limbo (light)', id='ScytheLimbo', name='Scythe Limbo', plasma='ScytheLimbo',
    win=(246, 248, 236), view=(255, 255, 248), surf=(228, 238, 206), header=(236, 244, 218), text=ROBE, muted=(90, 100, 70),
    accent=(80, 130, 10), selbg=(110, 160, 20), seltext=(255, 255, 255), link=(30, 110, 20), visited=(110, 60, 120), pos=(60, 130, 10),
    neu=(170, 110, 0), neg=LINING, hover=(110, 160, 20), comp_bg=ROBE, comp_text=BONE, icons='breeze',
    solid='#8cc63c', line=ROBE)
UNDER = dict(key='underworld', label='Underworld (dark)', id='ScytheUnderworld', name='Scythe Underworld', plasma='ScytheUnderworld',
    win=(18, 20, 16), view=(10, 12, 8), surf=(32, 36, 28), header=(24, 28, 20), text=BONE, muted=(160, 170, 140),
    accent=LIME, selbg=(110, 160, 20), seltext=(255, 255, 255), link=(180, 230, 80), visited=(220, 170, 210), pos=LIME,
    neu=(240, 210, 80), neg=(240, 70, 60), hover=(110, 160, 20), comp_bg=BONE, comp_text=ROBE, icons='breeze-dark',
    solid='#121410', line=(60, 70, 50))
VARIANTS = (LIMBO, UNDER)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is UNDER:
        ansi = [((50, 56, 44), (120, 128, 110)), ((240, 80, 66), (255, 140, 126)), ((150, 200, 40), (196, 230, 120)), ((240, 210, 80), (250, 232, 150)),
                ((110, 150, 230), (166, 196, 246)), ((200, 120, 200), (226, 176, 226)), ((90, 200, 180), (156, 230, 214)), ((222, 222, 210), (255, 255, 250))]
    else:
        ansi = [((16, 16, 16), (90, 100, 70)), ((190, 30, 20), (216, 60, 50)), ((60, 130, 10), (80, 156, 30)), ((170, 110, 0), (200, 140, 10)),
                ((40, 70, 170), (66, 96, 200)), ((120, 40, 120), (150, 70, 150)), ((10, 110, 110), (30, 136, 136)), ((190, 194, 176), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

SP = 32
def spray(dark):
    rnd = random.Random(31)
    pts = [(rnd.uniform(1, SP - 1), rnd.uniform(1, SP - 1), rnd.uniform(0.4, 1.3), rnd.uniform(0.15, 0.4)) for _ in range(9)]
    col = LIME if dark else LIMED
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [f'<circle cx="{x + px:.2f}" cy="{y + py:.2f}" r="{r:.2f}" style="fill:{hx(col)};fill-opacity:{a * (0.5 if dark else 0.6):.2f}"/>' for px, py, r, a in pts]
    return ex
TP = 16
def tatters(x, y, w_, col, a=1.0, d=6):
    """the robe's tattered hem hanging along a line: uneven ragged points, repeating every 16 px"""
    pd = f'M{x},{y - 2}'
    k = x
    while k < x + w_ - 0.01:
        pd += f' L{k + 3},{y + d * 0.6} L{k + 5},{y + 1} L{k + 9},{y + d} L{k + 12},{y + 1.5} L{k + 14},{y + d * 0.45} L{k + 16},{y}'
        k += TP
    return path(pd + f' L{x + w_},{y - 2} Z', hexp(col, a))
def blade(x, y, s, a=1.0, handle=ROBE):
    """a scythe: a long dark handle and a sweeping steel blade"""
    return [path(f'M{x},{y} Q{x + 9 * s},{y - 5 * s} {x + 16 * s},{y + 1 * s} Q{x + 9 * s},{y - 2.6 * s} {x + 1 * s},{y + 1.6 * s} Z', hexp(BLADE, a)),
            path(f'M{x + 0.4 * s},{y + 0.4 * s} Q{x + 8 * s},{y - 3.6 * s} {x + 14 * s},{y + 0.2 * s}', hexp(BONE, 0)) ,
            f'<path d="M{x + 0.5 * s},{y - 0.4 * s} L{x - 1 * s},{y + 9 * s}" style="stroke:{hx(handle)};stroke-opacity:{a};stroke-width:{1.3 * s:.2f};stroke-linecap:round"/>']
def skull(cx, cy, r, a=1.0, bone=BONE, ink=ROBE):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(bone)};fill-opacity:{a};stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1.2"/>',
            f'<rect x="{cx - r * 0.55:.2f}" y="{cy + r * 0.45:.2f}" width="{r * 1.1:.2f}" height="{r * 0.55:.2f}" style="fill:{hx(bone)};fill-opacity:{a};stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1"/>',
            f'<ellipse cx="{cx - r * 0.38:.2f}" cy="{cy - r * 0.05:.2f}" rx="{r * 0.26:.2f}" ry="{r * 0.16:.2f}" style="fill:{hx(ink)};fill-opacity:{a}"/>',
            f'<ellipse cx="{cx + r * 0.38:.2f}" cy="{cy - r * 0.05:.2f}" rx="{r * 0.26:.2f}" ry="{r * 0.16:.2f}" style="fill:{hx(ink)};fill-opacity:{a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is UNDER
    L = hexp(ROBE if not dark else (4, 4, 4), 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'bottom': out.append(tatters(x, y + h_ - 10, w_, ROBE if not dark else (2, 2, 2)))
        if n == 'bottomleft': out.append(tatters(x + 3, y + h_ - 10, w_ - 3, ROBE if not dark else (2, 2, 2)))
        if n == 'bottomright': out.append(tatters(x, y + h_ - 10, w_ - 3, ROBE if not dark else (2, 2, 2)))
        if n == 'top': out.append(rect(x, y + 3, w_, 2, hexp(LINING, 0.9)))
        if n == 'topright': out += skull(x + w_ - 11, y + 11, 5)
        return out
    box = lambda r, b, m: dict(borders=(b, b, b, b + 4), C=TP if False else SP, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m,
                               extra=chain(spray(dark), ex), shadow=(16, r, 0.6 if dark else 0.25, 5, (20, 30, 0)))
    return dict(
        dialog=box(6, 20, (22, 22, 22, 26)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(6, 6, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(LINING))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 20), C=SP, r=(0, 0, 6, 6), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 3, hexp(LINING))] if n.startswith('top') else []) + (ex(n, x, y, w_, h_) if n.startswith('bottom') else []), margins=(18, 14, 18, 24))),
        panel=dict(borders=(16, 12, 16, 12), C=SP, tile_center=True, r=6, fill=cls('Background', 0.96), line=L, lw=2, margins=(16, 5, 16, 5),
                   extra=spray(dark), shadow=(12, 6, 0.55 if dark else 0.22, 3, (20, 30, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=5, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(8, 22, (26, 26, 26, 28)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.18)), focus=dict(r=4, line=hexp(LINING), lw=1.5),
                      selected=dict(r=4, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app gets the red robe lining
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(LIME, 0.3 if dark else 0.4), extra=pill_extra(side, hexp(LINING), 3, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(LIME, 0.15 if dark else 0.22)),
            'attention': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(LINING, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(BLADE, 0.8), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Sprayed lime grunge, a tattered robe hem and a skull.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is UNDER
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 12, BH=32 + 2 + 12, rtop=6,
             shadow=(22, 0.6 if dark else 0.26, 0.08, 6, (20, 30, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 5, bw, 2, hexp(LINING, a)), rect(bx0, by0 + TT - 3, bw, 3, hexp(ROBE if not dark else (2, 2, 2), a))]
        if nn == 'topleft':
            out += blade(bx0 + 16, by0 + 12, 2.0, a, ROBE if not dark else (200, 200, 190))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(ROBE if not dark else (4, 4, 4), 1 if act else 0.4), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 - 1
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        if hov or prs:   # pointing at a button turns it into a little skull (a red one for close)
            return '\n'.join(skull(cx, cy, 6.5, 1, (255, 200, 190) if kind == 'close' else BONE))
        col = LINING if kind == 'close' else (LIMED if not dark else LIME)
        return f'<circle cx="{cx}" cy="{cy + 1}" r="5.5" style="fill:{hx(col)};fill-opacity:{op};stroke:{hx(ROBE)};stroke-opacity:{op};stroke-width:1.3"/>'
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A scythe by the title over red and black rules; buttons that turn into skulls')

for P in VARIANTS:
    lnf(PKG, f"org.kde.scythe.{P['key']}.desktop", P['name'], 'Sprayed lime, a black robe, red lining, a scythe and skulls.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(ROBE if P is LIMBO else LIME), hx(LINING), 'Scythe', 'best two out of three?', 'Griffy', 'bar', letter=2, size=84))

install_widget(HERE, PKG, 'org.kde.scythe.graveyard')
write_env(ROOT, 'Scythe', 'scythe', VARIANTS, 'limbo', 'light=limbo dark=underworld',
          lambda P: P['plasma'], widgets='org.kde.scythe.graveyard@120,100,460,420',
          extra={'WM_FONT': 'Griffy,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
