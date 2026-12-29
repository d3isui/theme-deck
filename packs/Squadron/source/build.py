"""Squadron — a 90s game-magazine cover about a space fighter squad: deep purple nebula, white stars, italic
yellow speed-stripe lettering with a red drop, jacket-white panels. Dark 'Hyperspace' and light 'Hangar'."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
YEL, RED, SKY, INKC = (255, 214, 0), (226, 36, 44), (90, 220, 255), (20, 12, 36)
HYPER = dict(key='hyperspace', label='Hyperspace (dark)', id='SquadronHyperspace', name='Squadron Hyperspace', plasma='SquadronHyperspace',
    win=(18, 13, 44), view=(11, 8, 30), surf=(32, 25, 70), header=(24, 17, 56), text=(242, 242, 255), muted=(162, 162, 204),
    accent=YEL, selbg=YEL, seltext=INKC, link=SKY, visited=(230, 160, 255), pos=(110, 230, 150),
    neu=(255, 190, 60), neg=(255, 60, 70), hover=YEL, comp_bg=(236, 238, 246), comp_text=(20, 22, 48), icons='breeze-dark',
    solid='#2a1c66', line=YEL)
HANGAR = dict(key='hangar', label='Hangar (light)', id='SquadronHangar', name='Squadron Hangar', plasma='SquadronHangar',
    win=(236, 238, 246), view=(250, 250, 255), surf=(220, 224, 236), header=(228, 232, 244), text=(20, 22, 48), muted=(90, 96, 130),
    accent=(214, 30, 40), selbg=(214, 30, 40), seltext=(255, 255, 255), link=(40, 100, 210), visited=(130, 50, 170), pos=(20, 130, 70),
    neu=(200, 140, 0), neg=(214, 30, 40), hover=(214, 30, 40), comp_bg=(18, 13, 44), comp_text=(242, 242, 255), icons='breeze',
    solid='#dcdff0', line=(40, 30, 110))
VARIANTS = (HYPER, HANGAR)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is HYPER:
        ansi = [((40, 34, 86), (112, 106, 160)), ((255, 70, 80), (255, 130, 136)), ((110, 230, 150), (170, 246, 196)), ((255, 214, 0), (255, 232, 110)),
                ((100, 140, 255), (160, 186, 255)), ((210, 110, 255), (230, 170, 255)), ((90, 220, 255), (170, 240, 255)), ((220, 220, 240), (255, 255, 255))]
    else:
        ansi = [((20, 22, 48), (90, 96, 130)), ((200, 30, 40), (226, 60, 66)), ((20, 120, 70), (40, 150, 90)), ((170, 120, 0), (200, 150, 0)),
                ((40, 80, 200), (70, 110, 226)), ((140, 50, 180), (170, 80, 210)), ((0, 120, 160), (0, 150, 186)), ((190, 194, 214), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
def stripes(x, y, w_, a=1.0, skew=6, red=True):
    """the magazine speed stripes: four italic yellow bars getting thinner, each with a red drop below"""
    out, yy = [], y
    for h in (5, 4, 3, 2):
        if red: out.append(path(f'M{x + skew + 1.5},{yy + 1.5} L{x + w_ + skew + 1.5},{yy + 1.5} L{x + w_ + 1.5},{yy + h + 1.5} L{x + 1.5},{yy + h + 1.5} Z', hexp(RED, a)))
        out.append(path(f'M{x + skew},{yy} L{x + w_ + skew},{yy} L{x + w_},{yy + h} L{x},{yy + h} Z', hexp(YEL, a)))
        yy += h + 2.5
    return out
SP = 32
def starfield(dark, seed=5):
    rnd = random.Random(seed)
    pts = [(rnd.uniform(1, SP - 1), rnd.uniform(1, SP - 1), rnd.choice((0.5, 0.7, 1.0)), rnd.uniform(0.3, 0.9)) for _ in range(7)]
    def ex(n, x, y, w_, h_):
        if n != 'center' or not dark: return []
        return [f'<circle cx="{x + px:.2f}" cy="{y + py:.2f}" r="{r}" style="fill:#ffffff;fill-opacity:{a:.2f}"/>' for px, py, r, a in pts]
    return ex
def corner_stripes(n, x, y, w_, h_):
    if n == 'topleft': return stripes(x + 4, y + 4, 10, skew=3)
    return []

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def italic_bar(side, paint, th=3):
    """the active window: an italic yellow bar with a red drop along the edge"""
    def ex(n, x, y, w_, h_):
        if side in 'tb' and n == ('bottom' if side == 'b' else 'top'):
            yy = y + h_ - 4 - th if side == 'b' else y + 3
            return [rect(x, yy + 1.5, w_, th, hexp(RED)), rect(x, yy, w_, th, paint)]
        if side in 'lr' and n == ('right' if side == 'r' else 'left'):
            xx = x + w_ - 4 - th if side == 'r' else x + 3
            return [rect(xx, y, th, h_, paint)]
        return []
    return ex
def look_for(P):
    dark = P is HYPER
    L = hexp(P['line'], 0.9)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=SP, tile_center=True, r=r, fill=cls('Background', 0.96), line=L, lw=2, margins=m,
                               extra=chain(starfield(dark), corner_stripes), shadow=(18, r, 0.55 if dark else 0.22, 4, (30, 10, 80)))
    return dict(
        dialog=box(8, 18, (20, 22, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(8, 8, 0, 0), fill=cls('Background', 0.95), line=L, lw=2, line_sides='ltr',
                                extra=chain(corner_stripes, lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, hexp(RED))] if n.startswith('bottom') else []), margins=(18, 20, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 8, 8), fill=cls('Background', 0.95), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(RED))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), C=SP, tile_center=True, r=6, fill=cls('Background', 0.95), line=L, lw=1.5, margins=(14, 4, 14, 4),
                   extra=starfield(dark), shadow=(12, 6, 0.5 if dark else 0.2, 2, (30, 10, 80))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(10, 20, (24, 26, 24, 22)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=4, fill=cls('Highlight', 0.18)), focus=dict(r=4, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=4, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=4, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(YEL, 0.16 if dark else 0.3), extra=italic_bar(side, hexp(YEL))),
            'hover': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(YEL, 0.1 if dark else 0.18)),
            'attention': dict(borders=task_borders(side, 10, 9), r=5, fill=hexp(RED, 0.4), extra=italic_bar(side, hexp(RED))),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, cls('Text', 0.35), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Speed stripes, stars and an italic yellow edge.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: speed stripes by the title; italic pill buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is HYPER
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 12, BH=32 + 2 + 12, rtop=8,
             shadow=(24, 0.6 if dark else 0.24, 0.1, 6, (30, 10, 80)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += [rect(bx0, by0 + TT - 3, bw, 1.5, hexp(RED, a)), rect(bx0, by0 + TT - 4.5, bw, 1.5, hexp(YEL, a))]
        if nn == 'topleft':
            out += stripes(bx0 + 8, by0 + 8, 30, a, skew=5)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.9 if act else 0.35), rtop=8, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = RED if kind == 'close' else (YEL if dark else P['line'])
        shape = f'M{cx - 5},{cy - 5} L{cx + 8},{cy - 5} Q{cx + 9},{cy - 5} {cx + 8.4},{cy - 3.6} L{cx + 5.6},{cy + 4} Q{cx + 5},{cy + 5} {cx + 4},{cy + 5} L{cx - 8},{cy + 5} Q{cx - 9},{cy + 5} {cx - 8.4},{cy + 3.6} L{cx - 5.6},{cy - 4} Q{cx - 5},{cy - 5} {cx - 4},{cy - 5} Z'
        G = {'close': f'M{cx-2.4},{cy-2.4} L{cx+2.4},{cy+2.4} M{cx+2.4},{cy-2.4} L{cx-2.4},{cy+2.4}', 'maximize': f'M{cx},{cy-2.8} L{cx},{cy+2.8} M{cx-2.8},{cy} L{cx+2.8},{cy}',
             'restore': f'M{cx-2.8},{cy} L{cx+2.8},{cy}', 'minimize': f'M{cx-2.8},{cy} L{cx+2.8},{cy}'}.get(kind)
        if hov or prs:
            out = [f'<path d="{shape}" transform="translate(1.5,1.5)" style="fill:{hx(RED if kind != "close" else INKC)};fill-opacity:0.8"/>',
                   f'<path d="{shape}" style="fill:{hx(col)}"/>']
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(INKC if col == YEL else (255, 255, 255))};stroke-width:1.8;stroke-linecap:round"/>')
        else:
            out = [f'<path d="{shape}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.6"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 22, 24, 22, 3, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Italic speed stripes by the title; italic pill buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.squadron.{P['key']}.desktop", P['name'], 'Purple space, stars and yellow speed stripes.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(YEL if P is HYPER else P['line']), hx(RED), 'SQUADRON', 'all wings report in', 'Racing Sans One', 'bar', letter=4, size=64))

install_widget(HERE, PKG, 'org.kde.squadron.status')
write_env(ROOT, 'Squadron', 'squadron', VARIANTS, 'hyperspace', 'dark=hyperspace light=hangar night=hyperspace day=hangar',
          lambda P: P['plasma'], widgets='org.kde.squadron.status@120,100,460,420',
          extra={'WM_FONT': 'Racing Sans One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
