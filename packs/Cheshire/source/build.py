"""Cheshire — an anime night sky that has grown a face: violet starfields torn by ink-brush clouds, two huge glowing
red eyes and a crescent grin full of pale teeth hanging over a jagged black city. Dark 'Void' and light 'Dusk'."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
EYE, EYE2, TOOTH, INKV, CLOUD, TEAL = (255, 80, 90), (180, 20, 40), (250, 196, 200), (22, 14, 34), (214, 206, 232), (60, 170, 170)
VOID = dict(key='void', label='Void (dark)', id='CheshireVoid', name='Cheshire Void', plasma='CheshireVoid',
    win=(24, 18, 40), view=(14, 10, 26), surf=(40, 30, 64), header=(32, 24, 52), text=(240, 236, 250), muted=(170, 160, 200),
    accent=EYE, selbg=(210, 50, 70), seltext=(255, 255, 255), link=(250, 150, 170), visited=(200, 170, 240), pos=(110, 220, 200),
    neu=(250, 200, 120), neg=(255, 80, 90), hover=(210, 50, 70), comp_bg=(240, 236, 250), comp_text=INKV, icons='breeze-dark',
    solid='#1c142e', line=(110, 90, 150))
DUSK = dict(key='dusk', label='Dusk (light)', id='CheshireDusk', name='Cheshire Dusk', plasma='CheshireDusk',
    win=(238, 234, 246), view=(248, 246, 252), surf=(222, 214, 238), header=(230, 224, 244), text=INKV, muted=(100, 90, 130),
    accent=(190, 30, 50), selbg=(190, 30, 50), seltext=(255, 255, 255), link=(150, 30, 70), visited=(90, 50, 130), pos=(20, 120, 110),
    neu=(170, 110, 0), neg=(190, 30, 50), hover=(190, 30, 50), comp_bg=(24, 18, 40), comp_text=(240, 236, 250), icons='breeze',
    solid='#b4a8d2', line=INKV)
VARIANTS = (VOID, DUSK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is VOID:
        ansi = [((52, 42, 80), (124, 114, 156)), ((255, 90, 100), (255, 150, 156)), ((110, 220, 200), (170, 240, 226)), ((250, 200, 120), (252, 226, 176)),
                ((120, 140, 250), (176, 190, 255)), ((210, 120, 230), (232, 176, 244)), ((90, 200, 210), (160, 230, 236)), ((224, 220, 236), (255, 255, 255))]
    else:
        ansi = [((22, 14, 34), (100, 90, 130)), ((190, 30, 50), (216, 66, 80)), ((20, 120, 110), (40, 146, 136)), ((170, 110, 0), (200, 140, 20)),
                ((50, 60, 180), (80, 90, 206)), ((130, 50, 160), (160, 80, 190)), ((10, 110, 130), (30, 136, 156)), ((190, 184, 206), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

SP = 40
def stars(dark):
    rnd = random.Random(23)
    pts = [(rnd.uniform(1, SP - 1), rnd.uniform(1, SP - 1), rnd.choice((0.5, 0.7, 1.0)), rnd.uniform(0.3, 0.9)) for _ in range(6)]
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [f'<circle cx="{x + px:.2f}" cy="{y + py:.2f}" r="{r}" style="fill:{hx((255, 255, 255) if dark else INKV)};fill-opacity:{a * (0.75 if dark else 0.3):.2f}"/>' for px, py, r, a in pts]
    return ex
SK = 32
SKY = [(0, 12), (4, 7), (8, 16), (13, 4), (16, 10), (21, 14), (24, 6), (28, 11)]
def skyline(x, y, w_, col, a=1.0, scale=1.0):
    """a jagged city silhouette standing on y, repeating every 32 px"""
    out, k = [], x
    while k < x + w_:
        for i, (dx, hh) in enumerate(SKY):
            ww = (SKY[i + 1][0] if i + 1 < len(SKY) else SK) - dx
            if k + dx < x + w_: out.append(rect(k + dx, y - hh * scale, min(ww, x + w_ - k - dx), hh * scale, hexp(col, a)))
        k += SK
    return out
def eye(cx, cy, w_, h, a=1.0, right=False):
    """an almond eye slanting inward, glowing red with a bright highlight"""
    s = 1 if right else -1
    d = f'M{cx - w_ / 2},{cy + s * h * 0.2} Q{cx},{cy - h} {cx + w_ / 2},{cy - s * h * 0.2} Q{cx},{cy + h * 0.8} {cx - w_ / 2},{cy + s * h * 0.2} Z'
    return [path(d, hexp(EYE2, a)), path(d.replace(f'{cy - h}', f'{cy - h * 0.6}'), hexp(EYE, a)),
            f'<ellipse cx="{cx + w_ * 0.12}" cy="{cy + h * 0.15}" rx="{w_ * 0.16:.2f}" ry="{h * 0.08:.2f}" style="fill:#ffffff;fill-opacity:{0.9 * a}"/>']
def grin(cx, cy, w_, h, a=1.0, ink=INKV):
    """a crescent grin with a row of pale teeth"""
    out = [path(f'M{cx - w_ / 2},{cy - h * 0.3} Q{cx},{cy + h * 1.3} {cx + w_ / 2},{cy - h * 0.3} Q{cx},{cy + h * 0.5} {cx - w_ / 2},{cy - h * 0.3} Z', hexp(TOOTH, a))]
    out.append(f'<path d="M{cx - w_ / 2},{cy - h * 0.3} Q{cx},{cy + h * 1.3} {cx + w_ / 2},{cy - h * 0.3}" style="fill:none;stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1.4"/>')
    for i in range(1, 6):
        t = i / 6; tx = cx - w_ / 2 + w_ * t
        ty1 = cy - h * 0.3 + (h * 0.8) * 4 * t * (1 - t); ty2 = cy - h * 0.3 + (h * 1.6) * 4 * t * (1 - t) * 0.5 + (h * 0.8) * 4 * t * (1 - t) * 0.5
        out.append(f'<path d="M{tx:.2f},{ty1:.2f} L{tx:.2f},{ty1 + h * 0.4:.2f}" style="stroke:{hx(ink)};stroke-opacity:{a * 0.8};stroke-width:1"/>')
    return out

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is VOID
    L = hexp(P['line'], 0.95)
    CITY = (8, 4, 14) if dark else (60, 50, 86)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'bottom': out += skyline(x, y + h_ - 3, w_, CITY, 0.9 if dark else 0.55, 0.6)
        if n == 'bottomleft': out += skyline(x + 3, y + h_ - 3, w_ - 3, CITY, 0.9 if dark else 0.55, 0.6)
        if n == 'bottomright': out += skyline(x, y + h_ - 3, w_ - 3, CITY, 0.9 if dark else 0.55, 0.6)
        if n == 'topright': out += grin(x + w_ / 2 - 1, y + 8, 14, 5)
        return out
    box = lambda r, b, m: dict(borders=(b, b, b, b + 4), C=SP if False else SK, tile_center=True, r=r, fill=cls('Background', 0.96), line=L, lw=1.5, margins=m,
                               extra=chain(stars(dark), ex), shadow=(20, r, 0.6 if dark else 0.22, 4, (90, 0, 30) if dark else (30, 10, 60)))
    return dict(
        dialog=box(8, 20, (22, 22, 22, 26)),
        header=dict(header=dict(borders=(16, 16, 16, 3), C=SK, r=(8, 8, 0, 0), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (grin(x + w_ / 2 - 1, y + 8, 14, 5) if n == 'topright' else []) + ([rect(x, y + h_ - 2, w_, 2, hexp(EYE, 0.8))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 20), C=SK, r=(0, 0, 8, 8), fill=cls('Background', 0.96), line=L, lw=1.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 2, hexp(EYE, 0.8))] if n.startswith('top') else []) + ex(n, x, y, w_, h_), margins=(18, 14, 18, 24))),
        panel=dict(borders=(18, 12, 18, 12), C=SP, tile_center=True, r=12, fill=cls('Background', 0.95), line=L, lw=1.5, margins=(16, 5, 16, 5),
                   extra=stars(dark), shadow=(16, 12, 0.55 if dark else 0.2, 3, (90, 0, 30) if dark else (30, 10, 60))),
        tooltip=dict(borders=(10, 10, 10, 10), r=6, fill=cls('Background', 0.97), line=L, lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(10, 22, (26, 26, 26, 28)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=5, fill=cls('Highlight', 0.18)), focus=dict(r=5, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=5, fill=cls('Highlight', 0.42)), **{'selected+hover': dict(r=5, fill=cls('Highlight', 0.52))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app glows like an eye
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=10, fill=hexp(EYE, 0.22), extra=pill_extra(side, hexp(EYE), 3, 3, glow=[(0.4, 0, 7), (0.2, 0, 12)])),
            'hover': dict(borders=task_borders(side, 10, 9), r=10, fill=hexp(EYE, 0.12)),
            'attention': dict(borders=task_borders(side, 10, 9), r=10, fill=hexp(TOOTH, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(TOOTH, 0.6), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Starfields, a city skyline and a grin in the corner.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is VOID
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 56, TRW=24 + 14, BH=32 + 2 + 12, rtop=8,
             shadow=(26, 0.6 if dark else 0.24, 0.14 if dark else 0.08, 4, (255, 60, 80) if dark else (30, 10, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.3
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 2, bw, 2, hexp(EYE, 0.8 * a)))
        if nn == 'topleft':   # two glowing eyes peering out of the title bar
            out += eye(bx0 + 24, by0 + TT / 2, 18, 8, a) + eye(bx0 + 50, by0 + TT / 2, 18, 8, a, right=True)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.95 if act else 0.35), rtop=8, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        if hov or prs:   # pointing at a button makes it open its eye
            out = [f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:{hx(EYE)};fill-opacity:0.25"/>'] + eye(cx, cy, 16, 7, 1)
        else:
            col = EYE if kind == 'close' else (TOOTH if dark else P['line'])
            out = [f'<path d="M{cx - 7},{cy} Q{cx},{cy + 5} {cx + 7},{cy}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:2;stroke-linecap:round"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (72, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'Glowing red eyes in the title bar; buttons that open their eyes')

for P in VARIANTS:
    lnf(PKG, f"org.kde.cheshire.{P['key']}.desktop", P['name'], 'Violet starfields, ink clouds, red eyes and a grin over the city.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(TOOTH if P is VOID else INKV), hx(EYE), 'CHESHIRE', 'the sky is smiling', 'Shojumaru', 'bar', letter=6, size=60))

install_widget(HERE, PKG, 'org.kde.cheshire.grin')
write_env(ROOT, 'Cheshire', 'cheshire', VARIANTS, 'void', 'dark=void light=dusk night=void day=dusk',
          lambda P: P['plasma'], widgets='org.kde.cheshire.grin@120,100,460,460',
          extra={'WM_FONT': 'Shojumaru,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
