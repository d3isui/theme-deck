"""Doomscroll — a battered 80s sci-fi VHS cover about someone who never logs off: a deep purple void cracked by
white-hot lightning and light-speed streaks, a chrome helmet visor reflecting a glowing beige computer, mint-green
brush script, spaced-out magenta capitals and an orange price sticker. Dark 'Rewind' and light 'Faded'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
VOID, MINT, MAG, STICK, CRT, BOLTC, INKC = (34, 18, 52), (90, 240, 180), (240, 70, 220), (240, 160, 40), (236, 226, 196), (200, 220, 255), (18, 10, 28)
REWIND = dict(key='rewind', label='Rewind (dark)', id='DoomscrollRewind', name='Doomscroll Rewind', plasma='DoomscrollRewind',
    win=(24, 14, 38), view=(14, 8, 24), surf=(42, 26, 64), header=(34, 20, 52), text=(244, 238, 250), muted=(180, 160, 210),
    accent=MINT, selbg=(170, 40, 170), seltext=(255, 255, 255), link=MINT, visited=(240, 160, 230), pos=MINT,
    neu=STICK, neg=(255, 80, 100), hover=(170, 40, 170), comp_bg=(240, 236, 226), comp_text=INKC, icons='breeze-dark',
    solid='#1a0e2c', line=(90, 60, 130))
FADED = dict(key='faded', label='Faded (light)', id='DoomscrollFaded', name='Doomscroll Faded', plasma='DoomscrollFaded',
    win=(242, 236, 228), view=(250, 246, 240), surf=(228, 220, 212), header=(236, 228, 220), text=INKC, muted=(100, 84, 110),
    accent=(170, 20, 150), selbg=(110, 40, 150), seltext=(255, 255, 255), link=(10, 130, 100), visited=(110, 50, 120), pos=(10, 130, 100),
    neu=(190, 110, 0), neg=(200, 30, 60), hover=(110, 40, 150), comp_bg=(24, 14, 38), comp_text=(244, 238, 250), icons='breeze',
    solid='#5a3a7a', line=(70, 50, 90))
VARIANTS = (REWIND, FADED)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is REWIND:
        ansi = [((60, 44, 84), (130, 116, 156)), ((255, 90, 110), (255, 150, 164)), ((90, 240, 180), (166, 248, 214)), ((240, 170, 60), (250, 206, 140)),
                ((120, 140, 250), (176, 190, 255)), ((240, 70, 220), (250, 156, 240)), ((80, 220, 230), (160, 240, 246)), ((228, 220, 236), (255, 255, 255))]
    else:
        ansi = [((18, 10, 28), (100, 84, 110)), ((200, 30, 60), (226, 66, 90)), ((10, 130, 100), (30, 156, 126)), ((180, 110, 0), (206, 140, 20)),
                ((50, 60, 180), (80, 90, 206)), ((170, 20, 150), (196, 60, 180)), ((0, 120, 140), (20, 146, 166)), ((196, 186, 196), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

def bolt(x, y, s, col=BOLTC, a=1.0):
    d = f'M{x},{y} L{x + 4 * s},{y + 4 * s} L{x + 2.4 * s},{y + 5 * s} L{x + 7 * s},{y + 10 * s} L{x + 4.2 * s},{y + 9 * s} L{x + 6 * s},{y + 14 * s}'
    return [f'<path d="{d}" style="fill:none;stroke:{hx(MAG)};stroke-opacity:{0.4 * a};stroke-width:{2.6 * s:.2f};stroke-linejoin:miter"/>',
            f'<path d="{d}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:{1.0 * s:.2f};stroke-linejoin:miter"/>']
def sticker(cx, cy, r, a=1.0):
    """a curling orange price sticker"""
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(STICK)};fill-opacity:{a}"/>',
            path(f'M{cx + r * 0.5},{cy - r * 0.87} Q{cx + r * 1.05},{cy - r * 0.6} {cx + r * 0.87},{cy - r * 0.2} L{cx + r * 0.55},{cy - r * 0.45} Z', hexp((250, 220, 150), a)),
            rect(cx - r * 0.5, cy - r * 0.15, r, r * 0.12, hexp(INKC, 0.7 * a)), rect(cx - r * 0.4, cy + r * 0.12, r * 0.8, r * 0.12, hexp(INKC, 0.7 * a))]
def visor(cx, cy, s, a=1.0):
    """a chrome helmet with a dark visor reflecting a glowing computer"""
    return [f'<ellipse cx="{cx}" cy="{cy}" rx="{9 * s:.2f}" ry="{8 * s:.2f}" style="fill:#1a1424;fill-opacity:{a};stroke:#c8c8d8;stroke-opacity:{a};stroke-width:{1.2 * s:.2f}"/>',
            path(f'M{cx - 7 * s},{cy - 1 * s} Q{cx},{cy - 5 * s} {cx + 7 * s},{cy - 1 * s} L{cx + 6 * s},{cy + 4 * s} Q{cx},{cy + 6 * s} {cx - 6 * s},{cy + 4 * s} Z', hexp((40, 30, 70), a)),
            rect(cx - 2.6 * s, cy - 1.6 * s, 5.2 * s, 3.8 * s, hexp(CRT, a)), rect(cx - 1.8 * s, cy - 1 * s, 3.6 * s, 2.4 * s, hexp((120, 200, 220), a)),
            f'<path d="M{cx - 5 * s},{cy - 3 * s} Q{cx - 2 * s},{cy - 4.6 * s} {cx + 2 * s},{cy - 4 * s}" style="fill:none;stroke:#ffffff;stroke-opacity:{0.7 * a};stroke-width:{0.8 * s:.2f}"/>']
SP = 32
def streaks(dark):
    """light-speed streaks radiating across the middle"""
    col, a = (BOLTC, 0.1) if dark else (MAG, 0.07)
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [f'<path d="M{x + 2},{y + 6} L{x + 14},{y + 8} M{x + 18},{y + 22} L{x + 30},{y + 25} M{x + 6},{y + 26} L{x + 12},{y + 27}" style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.2;stroke-linecap:round"/>']
    return ex

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is REWIND
    L = hexp(P['line'], 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += [rect(x, y + 3, w_, 2, hexp(MAG)), rect(x, y + 6, w_, 1, hexp(MINT))]
        if n == 'topleft': out += [rect(x + 8, y + 3, w_ - 8, 2, hexp(MAG)), rect(x + 8, y + 6, w_ - 8, 1, hexp(MINT))]
        if n == 'topright': out += [rect(x, y + 3, w_ - 8, 2, hexp(MAG)), rect(x, y + 6, w_ - 8, 1, hexp(MINT))] + sticker(x + w_ - 13, y + 15, 7)
        if n == 'bottomleft': out += bolt(x + 8, y + h_ - 20, 1.1)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=SP, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=1.5, margins=m,
                               extra=chain(streaks(dark), ex), shadow=(18, r, 0.6 if dark else 0.24, 5, (60, 0, 80)))
    return dict(
        dialog=box(4, 22, (24, 24, 24, 24)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(4, 4, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(MINT))] if n.startswith('bottom') else []), margins=(18, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 4, 4), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(MINT))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), C=SP, tile_center=True, r=3, fill=cls('Background', 0.96), line=L, lw=1.2, margins=(14, 4, 14, 4),
                   extra=chain(streaks(dark), lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 2, hexp(MAG))] if n == 'top' else []), shadow=(12, 3, 0.55 if dark else 0.22, 2, (60, 0, 80))),
        tooltip=dict(borders=(10, 10, 10, 10), r=3, fill=cls('Background', 0.97), line=hexp(MAG), lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(5, 24, (26, 28, 26, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=2, fill=cls('Highlight', 0.18)), focus=dict(r=2, line=hexp(MINT), lw=1.5),
                      selected=dict(r=2, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=2, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is lit magenta with a mint line
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(MAG, 0.28 if dark else 0.18), extra=pill_extra(side, hexp(MINT), 3, 0, glow=[(0.35, 0, 6)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(MAG, 0.14 if dark else 0.1)),
            'attention': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(STICK, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(MAG, 0.6), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Light-speed streaks, magenta and mint rules, a price sticker and a bolt.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is REWIND
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 48, TRW=24 + 12, BH=32 + 1 + 12, rtop=4,
             shadow=(24, 0.6 if dark else 0.26, 0.14 if dark else 0.08, 4, MAG if dark else (60, 0, 80)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 4, bw, 2, hexp(MAG, a)), rect(bx0, by0 + TT - 2, bw, 1.5, hexp(MINT, a))]
        if nn == 'topleft':
            out += visor(bx0 + 24, by0 + TT / 2 - 2, 1.5, a) + bolt(bx0 + 40, by0 + 5, 1.4, BOLTC if dark else MAG, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=4, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # VCR transport keys: stop to close, fast-forward to maximise, rewind to minimise
        col = STICK if kind == 'close' else (MINT if kind in ('maximize', 'restore') else MAG)
        lit = hov or prs
        out = [f'<rect x="{cx - 8}" y="{cy - 6}" width="16" height="12" rx="2" style="fill:{hx(col) if lit else "none"};fill-opacity:{op};stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.5"/>']
        ink = INKC if lit else col
        if kind == 'close': out.append(f'<rect x="{cx - 2.5}" y="{cy - 2.5}" width="5" height="5" style="fill:{hx(ink)};fill-opacity:{op}"/>')
        elif kind in ('maximize', 'restore'): out.append(f'<path d="M{cx - 4},{cy - 3} L{cx},{cy} L{cx - 4},{cy + 3} Z M{cx},{cy - 3} L{cx + 4},{cy} L{cx},{cy + 3} Z" style="fill:{hx(ink)};fill-opacity:{op}"/>')
        else: out.append(f'<path d="M{cx + 4},{cy - 3} L{cx},{cy} L{cx + 4},{cy + 3} Z M{cx},{cy - 3} L{cx - 4},{cy} L{cx},{cy + 3} Z" style="fill:{hx(ink)};fill-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (62, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A helmet visor reflecting a computer and a lightning bolt by the title; VCR buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.doomscroll.{P['key']}.desktop", P['name'], 'Purple void, lightning, a CRT in a visor, mint script and magenta caps.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(MINT), hx(MAG), 'Doomscroll', 'just one more refresh', 'Yellowtail', 'bar', letter=1, size=84))

install_widget(HERE, PKG, 'org.kde.doomscroll.feed')
write_env(ROOT, 'Doomscroll', 'doomscroll', VARIANTS, 'rewind', 'dark=rewind light=faded',
          lambda P: P['plasma'], widgets='org.kde.doomscroll.feed@120,100,460,460',
          extra={'WM_FONT': 'Yellowtail,14,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
