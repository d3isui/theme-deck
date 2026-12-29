"""Stencil — a spray-painted hangar wall on aged sepia stock: stencil type, chunky [ brackets ], grain and a
numbered track-list feel. Dark 'Night' (khaki on near-black) and light 'Kraft' (ink on sepia card)."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
NIGHT = dict(key='night', label='Night (dark)', id='StencilNight', name='Stencil Night', plasma='StencilNight',
    win=(22, 20, 17), view=(15, 14, 12), surf=(34, 31, 26), header=(28, 26, 22), text=(222, 200, 152), muted=(150, 134, 104),
    accent=(204, 156, 84), selbg=(204, 156, 84), seltext=(20, 16, 10), link=(224, 184, 112), visited=(204, 144, 124), pos=(152, 182, 100),
    neu=(232, 182, 80), neg=(222, 92, 62), hover=(204, 156, 84), comp_bg=(222, 206, 170), comp_text=(28, 22, 14), icons='breeze-dark',
    solid='#16140f', mark=(204, 172, 112))
KRAFT = dict(key='kraft', label='Kraft (light)', id='StencilKraft', name='Stencil Kraft', plasma='StencilKraft',
    win=(222, 206, 170), view=(236, 226, 200), surf=(208, 190, 150), header=(190, 164, 116), text=(28, 22, 14), muted=(98, 82, 58),
    accent=(112, 76, 34), selbg=(112, 76, 34), seltext=(242, 232, 208), link=(100, 64, 18), visited=(120, 58, 58), pos=(70, 100, 40),
    neu=(170, 110, 10), neg=(160, 40, 24), hover=(112, 76, 34), comp_bg=(22, 20, 17), comp_text=(222, 200, 152), icons='breeze',
    solid='#c8ad7c', mark=(28, 22, 14))
VARIANTS = (NIGHT, KRAFT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((44, 40, 34), (112, 102, 84)), ((214, 96, 64), (236, 136, 100)), ((152, 182, 100), (190, 210, 140)), ((226, 182, 92), (244, 210, 140)),
                ((130, 150, 170), (170, 186, 204)), ((190, 130, 140), (216, 166, 176)), ((130, 170, 150), (170, 200, 184)), ((210, 194, 160), (248, 238, 214))]
    else:
        ansi = [((28, 22, 14), (98, 82, 58)), ((150, 40, 22), (180, 70, 44)), ((64, 94, 34), (90, 120, 54)), ((150, 96, 0), (180, 124, 20)),
                ((50, 70, 100), (76, 96, 130)), ((110, 54, 70), (140, 80, 96)), ((44, 90, 80), (66, 116, 104)), ((176, 160, 126), (250, 242, 222))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: [ bracketed ] panels on grainy stock
GP = 32   # grain repeat
def grain(paint, density=0.06, seed=3):
    rnd = random.Random(seed)
    dots = [(rnd.uniform(0, GP), rnd.uniform(0, GP), rnd.choice((0.8, 1.0, 1.4)), rnd.uniform(0.3, 1)) for _ in range(int(GP * GP * density))]
    def ex(n, x, y, w_, h_):
        out = []
        for dx, dy, s, a in dots:
            for kx in range(0, int(w_ // GP) + 1):
                for ky in range(0, int(h_ // GP) + 1):
                    px, py = x + dx + kx * GP, y + dy + ky * GP
                    if px + s <= x + w_ and py + s <= y + h_:
                        out.append(rect(px, py, s, s, Paint(paint.kind, paint.val, paint.op * a)))
        return out
    return ex
def brackets(paint, th=3, tick=10, inset=1):
    """a [ on the left edge and a ] on the right: vertical bars with ticks at the top and bottom"""
    def ex(n, x, y, w_, h_):
        out = []
        if n in ('topleft', 'left', 'bottomleft'):
            out.append(rect(x + inset, y + (inset if n == 'topleft' else 0), th, h_ - (inset if n in ('topleft', 'bottomleft') else 0), paint))
            if n == 'topleft': out.append(rect(x + inset, y + inset, min(tick, w_ - inset), th, paint))
            if n == 'bottomleft': out.append(rect(x + inset, y + h_ - inset - th, min(tick, w_ - inset), th, paint))
        if n in ('topright', 'right', 'bottomright'):
            out.append(rect(x + w_ - inset - th, y + (inset if n == 'topright' else 0), th, h_ - (inset if n in ('topright', 'bottomright') else 0), paint))
            if n == 'topright': out.append(rect(x + w_ - min(tick, w_ - inset) - inset, y + inset, min(tick, w_ - inset), th, paint))
            if n == 'bottomright': out.append(rect(x + w_ - min(tick, w_ - inset) - inset, y + h_ - inset - th, min(tick, w_ - inset), th, paint))
        return out
    return ex
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NIGHT
    MARK = hexp(P['mark'], 0.95)
    GR = hexp((255, 240, 210) if dark else (40, 28, 10), 0.10 if dark else 0.12)
    card = lambda b, m, tick=14: dict(borders=(b,) * 4, C=GP, tile_center=True, fill=cls('Background', 0.98), line=INKL(0.18), lw=1, margins=m,
                                      extra=chain(grain(GR), brackets(MARK, 3, tick)), shadow=(16, 0, 0.45 if dark else 0.2, 4, (10, 8, 4)))
    return dict(
        dialog=card(16, (20, 18, 20, 18)),
        header=dict(header=dict(borders=(14, 14, 14, 3), C=GP, fill=cls('Background', 0.97), line=INKL(0.18), line_sides='t',
                                extra=chain(grain(GR), lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, MARK)] if n.startswith('bottom') else []),
                                margins=(16, 16, 16, 12)),
                    footer=dict(borders=(14, 3, 14, 14), C=GP, fill=cls('Background', 0.97), line=INKL(0.18), line_sides='b',
                                extra=chain(grain(GR), lambda n, x, y, w_, h_: [rect(x, y, w_, 2, MARK)] if n.startswith('top') else []),
                                margins=(16, 12, 16, 16))),
        panel=dict(borders=(14, 6, 14, 6), C=GP, tile_center=True, fill=cls('Background', 0.96), margins=(16, 4, 16, 4),
                   extra=chain(grain(GR), brackets(MARK, 3, 9)), shadow=(12, 0, 0.4 if dark else 0.18, 2, (10, 8, 4))),
        tooltip=dict(borders=(10, 10, 10, 10), fill=cls('Background', 0.97), margins=(14, 7, 14, 7), extra=brackets(MARK, 2, 6)),
        widget=card(18, (24, 22, 24, 20), 18),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(fill=cls('Highlight', 0.15)), focus=dict(line=cls('Highlight'), lw=1),
                      selected=dict(fill=cls('Highlight', 0.36)), **{'selected+hover': dict(fill=cls('Highlight', 0.46))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), fill=cls('Highlight', 0.14), extra=chain(brackets(MARK, 2, 5), edge_bar(side, MARK, 3))),
            'hover': dict(borders=task_borders(side, 10, 9), fill=cls('Highlight', 0.10), extra=brackets(hexp(P['mark'], 0.4), 2, 5)),
            'attention': dict(borders=task_borders(side, 10, 9), fill=cls('NeutralText', 0.35), extra=brackets(MARK, 2, 5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=edge_bar(side, hexp(P['mark'], 0.4), 2)),
        }[name],
    )
INKL = lambda a=1.0: cls('Text', a)
def edge_bar(side, paint, th):
    """a square-ended bar along the screen-edge side, in the straight piece only"""
    def ex(n, x, y, w_, h_):
        if side in 'tb' and n == ('bottom' if side == 'b' else 'top'):
            return [rect(x, y + h_ - 3 - th if side == 'b' else y + 3, w_, th, paint)]
        if side in 'lr' and n == ('right' if side == 'r' else 'left'):
            return [rect(x + w_ - 3 - th if side == 'r' else x + 3, y, th, h_, paint)]
        return []
    return ex
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Bracketed panels on grainy sepia stock, stencil-sprayed.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a dark band, a bracket and tally marks; stencil-cut square buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NIGHT
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 44, TRW=24 + 12, BH=32 + 1 + 12, rtop=0,
             shadow=(22, 0.55 if dark else 0.25, 0.1, 6, (10, 8, 4)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 3, bw, 1, hexp(P['mark'], 0.9 * a)))
            out.append(rect(bx0, by0 + TT - 1, bw, 1, hexp(P['mark'], 0.4 * a)))
        if nn == 'topleft':   # [ ||||
            bx = bx0 + 10
            out += [rect(bx, by0 + 8, 3, TT - 16, hexp(P['mark'], a)), rect(bx, by0 + 8, 7, 3, hexp(P['mark'], a)), rect(bx, by0 + TT - 11, 7, 3, hexp(P['mark'], a))]
            for k in range(4):
                out.append(rect(bx + 13 + k * 4, by0 + 12, 2, TT - 24, hexp(P['mark'], a * (0.9 if k < 3 else 0.45))))
        return out
    head = (24, 22, 18) if dark else (40, 32, 20)
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['mark'], 0.4 if act else 0.2), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        m = P['mark'] if kind != 'close' or not (hov or prs) else P['neg']
        s_ = 7.5; gap = 1.6
        # a stencil-cut square: four bars with bridges at the middle of each side
        out = []
        for d in (f'M{cx-s_},{cy-s_} L{cx-gap},{cy-s_}', f'M{cx+gap},{cy-s_} L{cx+s_},{cy-s_}', f'M{cx-s_},{cy+s_} L{cx-gap},{cy+s_}', f'M{cx+gap},{cy+s_} L{cx+s_},{cy+s_}',
                  f'M{cx-s_},{cy-s_} L{cx-s_},{cy-gap}', f'M{cx-s_},{cy+gap} L{cx-s_},{cy+s_}', f'M{cx+s_},{cy-s_} L{cx+s_},{cy-gap}', f'M{cx+s_},{cy+gap} L{cx+s_},{cy+s_}'):
            out.append(f'<path d="{d}" style="fill:none;stroke:{hx(m)};stroke-opacity:{op};stroke-width:2.4;stroke-linecap:butt"/>')
        if hov or prs:
            out.insert(0, f'<rect x="{cx-s_+2}" y="{cy-s_+2}" width="{2*s_-4}" height="{2*s_-4}" style="fill:{hx(m)};fill-opacity:{0.35 if prs else 0.22}"/>')
        G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'maximize': f'M{cx-3},{cy+1.5} L{cx},{cy-2} L{cx+3},{cy+1.5}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy-1.5} L{cx},{cy+2} L{cx+3},{cy-1.5}'}.get(kind)
        if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(m)};stroke-opacity:{op};stroke-width:1.8;stroke-linecap:butt"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (5, 5), (16, 16), 24, 24, 24, 5, (54, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A dark band, a bracket and tally marks; stencil-cut square buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.stencil.{P['key']}.desktop", P['name'], 'Stencil type, brackets and grain on sepia.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['mark'] if P is NIGHT else P['text']), hx(P['accent']), '[ STENCIL ]', 'spraying', 'Saira Stencil One', 'blocks', letter=6, size=58))

install_widget(HERE, PKG, 'org.kde.stencil.tracklist')
write_env(ROOT, 'Stencil', 'stencil', VARIANTS, 'night', 'dark=night light=kraft night=night day=kraft',
          lambda P: P['plasma'], widgets='org.kde.stencil.tracklist@120,100,460,420',
          extra={'WM_FONT': 'Saira Stencil One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
