"""Ensemble — a blockbuster team-up poster: a whole cast stacked in a pyramid against violet cosmic dust, blue and
magenta light beams slicing in diagonally, chrome italic lettering with a gold edge.
Dark 'Cosmic' and light 'Daybreak' (lavender haze)."""
import sys, os, random, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
VIO, BEAM, MAG, CHROME, EDGE = (124, 84, 232), (110, 170, 255), (220, 70, 200), (214, 220, 240), (226, 176, 80)
COSMIC = dict(key='cosmic', label='Cosmic (dark)', id='EnsembleCosmic', name='Ensemble Cosmic', plasma='EnsembleCosmic',
    win=(20, 14, 42), view=(12, 8, 28), surf=(34, 24, 66), header=(26, 18, 54), text=(238, 236, 252), muted=(160, 150, 204),
    accent=(150, 120, 255), selbg=(124, 84, 232), seltext=(255, 255, 255), link=BEAM, visited=(230, 150, 240), pos=(110, 220, 160),
    neu=EDGE, neg=(255, 80, 90), hover=(124, 84, 232), comp_bg=(238, 234, 252), comp_text=(28, 18, 60), icons='breeze-dark',
    solid='#1a1238', line=VIO)
DAYBREAK = dict(key='daybreak', label='Daybreak (light)', id='EnsembleDaybreak', name='Ensemble Daybreak', plasma='EnsembleDaybreak',
    win=(240, 236, 252), view=(250, 248, 255), surf=(226, 220, 246), header=(232, 226, 250), text=(28, 18, 60), muted=(100, 90, 140),
    accent=(96, 60, 200), selbg=(96, 60, 200), seltext=(255, 255, 255), link=(40, 90, 200), visited=(150, 50, 150), pos=(30, 130, 80),
    neu=(170, 120, 0), neg=(200, 40, 50), hover=(96, 60, 200), comp_bg=(20, 14, 42), comp_text=(238, 236, 252), icons='breeze',
    solid='#c8bcf0', line=(110, 80, 200))
VARIANTS = (COSMIC, DAYBREAK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is COSMIC:
        ansi = [((44, 34, 80), (112, 104, 160)), ((255, 86, 100), (255, 146, 156)), ((110, 220, 160), (170, 240, 200)), ((236, 190, 90), (250, 220, 150)),
                ((110, 160, 255), (170, 200, 255)), ((210, 100, 230), (234, 160, 246)), ((90, 210, 236), (160, 232, 250)), ((222, 220, 240), (255, 255, 255))]
    else:
        ansi = [((28, 18, 60), (100, 90, 140)), ((200, 40, 50), (226, 70, 80)), ((30, 130, 80), (50, 156, 100)), ((170, 116, 0), (200, 146, 20)),
                ((40, 80, 200), (70, 110, 226)), ((150, 50, 160), (180, 80, 190)), ((10, 120, 150), (30, 150, 176)), ((196, 190, 220), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

DS = 40
def dust(dark):
    rnd = random.Random(11)
    pts = [(rnd.uniform(1, DS - 1), rnd.uniform(1, DS - 1), rnd.choice((0.5, 0.8, 1.1)), rnd.uniform(0.25, 0.7), rnd.choice((CHROME, MAG, BEAM))) for _ in range(5)]
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [f'<circle cx="{x + px:.2f}" cy="{y + py:.2f}" r="{r}" style="fill:{hx(c if dark else VIO)};fill-opacity:{a * (1 if dark else 0.5):.2f}"/>' for px, py, r, a, c in pts]
    return ex
def beams(n, x, y, w_, h_, a=1.0):
    """two light beams slicing in from the top-right corner"""
    if n != 'topright': return []
    return [path(f'M{x + w_ - 2},{y + 3} L{x + w_ - 4},{y + 3} L{x},{y + h_ * 0.75} L{x},{y + h_ * 0.75 - 1.4} Z', hexp(BEAM, 0.75 * a)),
            path(f'M{x + w_ - 2},{y + 8} L{x + w_ - 3},{y + 8} L{x + w_ * 0.25},{y + h_} L{x + w_ * 0.25 - 1.2},{y + h_} Z', hexp(MAG, 0.6 * a))]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is COSMIC
    L = hexp(P['line'], 0.9)
    glow = lambda r: (lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, hexp(BEAM, 0.35)))
    box = lambda r, b, m: dict(borders=(b,) * 4, C=DS, tile_center=True, r=r, fill=cls('Background', 0.96), line=L, lw=1.5, margins=m,
                               extra=chain(dust(dark), glow(r), beams), shadow=(20, r, 0.55 if dark else 0.22, 4, (40, 20, 120)))
    return dict(
        dialog=box(8, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(8, 8, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=chain(beams, lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, hexp(EDGE, 0.8))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 8, 8), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(EDGE, 0.8))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(18, 12, 18, 12), C=DS, tile_center=True, r=12, fill=cls('Background', 0.95), line=L, lw=1.5, margins=(16, 5, 16, 5),
                   extra=chain(dust(dark), glow(12)), shadow=(16, 12, 0.5 if dark else 0.2, 3, (40, 20, 120))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(10, 22, (26, 26, 26, 24)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.18)), focus=dict(r=5, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=5, fill=cls('Highlight', 0.42)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.52))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is lit by a beam
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(VIO, 0.3), line=hexp(BEAM, 0.8), lw=1.2, extra=pill_extra(side, hexp(EDGE), 3, 3, glow=[(0.3, 0, 6)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(VIO, 0.18)),
            'attention': dict(borders=task_borders(side, 10, 9), r=8, fill=hexp(MAG, 0.4)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(BEAM, 0.5), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Cosmic dust, a beam glow and diagonal light.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is COSMIC
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 14, BH=32 + 2 + 12, rtop=8,
             shadow=(26, 0.6 if dark else 0.25, 0.14 if dark else 0.1, 4 if dark else 6, (110, 80, 255) if dark else (40, 20, 120)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (8 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (8 if nn == 'topright' and not mx_ else 0)
            out += [rect(x0, by0 + TT - 3, x1 - x0, 1.5, hexp(EDGE, a)), rect(x0, by0 + TT - 1.5, x1 - x0, 1.5, hexp(BEAM, 0.5 * a))]
        if nn == 'topleft':   # a slash of light from the corner
            out += [path(f'M{bx0 + 14},{by0 + TT - 6} L{bx0 + 36},{by0 + 6} L{bx0 + 39},{by0 + 6} L{bx0 + 17},{by0 + TT - 6} Z', hexp(BEAM, 0.85 * a)),
                    path(f'M{bx0 + 24},{by0 + TT - 6} L{bx0 + 46},{by0 + 6} L{bx0 + 48},{by0 + 6} L{bx0 + 26},{by0 + TT - 6} Z', hexp(MAG, 0.7 * a))]
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.95 if act else 0.35), rtop=8, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = (255, 90, 90) if kind == 'close' else (BEAM if kind in ('maximize', 'restore') else MAG)
        r = 8 if (hov or prs) else 7
        pts = ' '.join(f'{cx + r * math.cos(math.radians(30 + 60 * i)):.2f},{cy + r * math.sin(math.radians(30 + 60 * i)):.2f}' for i in range(6))
        out = []
        if hov or prs: out.append(f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(col)};fill-opacity:0.25"/>')
        out.append(f'<polygon points="{pts}" style="fill:{hx(col) if (hov or prs) else "none"};stroke:{hx(col)};stroke-opacity:{op};stroke-width:2;stroke-linejoin:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 3, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A slash of light by the title over a gold edge; hexagon buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.ensemble.{P['key']}.desktop", P['name'], 'Violet cosmic dust, light beams and chrome italic type.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(CHROME if P is COSMIC else P['text']), hx(EDGE), 'ENSEMBLE', 'everyone assembling', 'Russo One', 'bar', letter=8, size=64))

install_widget(HERE, PKG, 'org.kde.ensemble.roster')
write_env(ROOT, 'Ensemble', 'ensemble', VARIANTS, 'cosmic', 'dark=cosmic light=daybreak night=cosmic day=daybreak',
          lambda P: P['plasma'], widgets='org.kde.ensemble.roster@120,100,460,480',
          extra={'WM_FONT': 'Russo One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
