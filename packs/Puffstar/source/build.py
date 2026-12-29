"""Puffstar — a cartoon game-box cover: pitch black dotted with fat, ink-outlined yellow stars, candy pink, a gold
winged badge and lavender ribbon banners. Dark 'Night' (the black box) and light 'Pastel' (pink and cream)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
STAR, PINK, LAV, GOLD, INKC = (255, 222, 40), (255, 120, 170), (176, 160, 236), (240, 178, 40), (20, 14, 20)
NIGHT = dict(key='night', label='Night (dark)', id='PuffstarNight', name='Puffstar Night', plasma='PuffstarNight',
    win=(16, 12, 18), view=(8, 6, 10), surf=(34, 26, 38), header=(26, 20, 30), text=(255, 246, 250), muted=(190, 170, 190),
    accent=PINK, selbg=PINK, seltext=INKC, link=STAR, visited=LAV, pos=(120, 226, 130),
    neu=STAR, neg=(255, 80, 90), hover=PINK, comp_bg=(255, 240, 246), comp_text=(40, 20, 40), icons='breeze-dark',
    solid='#0e0a10', line=STAR)
PASTEL = dict(key='pastel', label='Pastel (light)', id='PuffstarPastel', name='Puffstar Pastel', plasma='PuffstarPastel',
    win=(255, 240, 246), view=(255, 250, 252), surf=(250, 224, 236), header=(255, 230, 240), text=(40, 20, 40), muted=(130, 96, 124),
    accent=(214, 60, 120), selbg=(240, 92, 150), seltext=(255, 255, 255), link=(150, 90, 0), visited=(110, 70, 170), pos=(30, 130, 60),
    neu=(190, 130, 0), neg=(210, 40, 60), hover=(240, 92, 150), comp_bg=(16, 12, 18), comp_text=(255, 246, 250), icons='breeze',
    solid='#ffc8de', line=INKC)
VARIANTS = (NIGHT, PASTEL)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((44, 36, 48), (120, 104, 124)), ((255, 90, 100), (255, 150, 156)), ((120, 226, 130), (176, 244, 180)), ((255, 222, 40), (255, 238, 140)),
                ((120, 160, 255), (176, 200, 255)), ((255, 120, 170), (255, 176, 206)), ((90, 220, 220), (160, 240, 240)), ((230, 220, 230), (255, 255, 255))]
    else:
        ansi = [((40, 20, 40), (130, 96, 124)), ((200, 40, 60), (226, 70, 86)), ((30, 120, 60), (50, 150, 80)), ((170, 110, 0), (200, 140, 0)),
                ((50, 80, 200), (80, 110, 226)), ((200, 50, 120), (226, 80, 150)), ((0, 120, 130), (20, 150, 156)), ((200, 180, 196), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ cartoon stars
def fatstar(cx, cy, r, fill, ink=INKC, a=1.0, rot=-90, lw=None):
    """a chubby five-point star: rounded by drawing it with a thick round-join ink stroke under a fill"""
    pts = []
    for i in range(10):
        ang = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.5
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z'
    lw = lw if lw is not None else max(1.5, r * 0.28)
    return [f'<path d="{d}" style="fill:{hx(ink)};fill-opacity:{a};stroke:{hx(ink)};stroke-opacity:{a};stroke-width:{lw:.2f};stroke-linejoin:round"/>',
            f'<path d="{d}" style="fill:{hx(fill)};fill-opacity:{a};stroke:{hx(fill)};stroke-opacity:{a};stroke-width:{lw * 0.3:.2f};stroke-linejoin:round"/>',
            f'<circle cx="{cx - r * 0.18:.2f}" cy="{cy - r * 0.22:.2f}" r="{r * 0.12:.2f}" style="fill:#ffffff;fill-opacity:{0.8 * a}"/>']
def ribbon(x, y, w_, h, fill, ink=INKC, a=1.0):
    """a banner ribbon with notched tails"""
    t = h * 0.6
    return [path(f'M{x - t},{y + h * 0.25} L{x + 2},{y + h * 0.25} L{x + 2},{y + h * 1.1} L{x - t},{y + h * 1.1} L{x - t * 0.6},{y + h * 0.68} Z', hexp(tuple(int(c * 0.8) for c in fill), a)),
            path(f'M{x + w_ + t},{y + h * 0.25} L{x + w_ - 2},{y + h * 0.25} L{x + w_ - 2},{y + h * 1.1} L{x + w_ + t},{y + h * 1.1} L{x + w_ + t * 0.6},{y + h * 0.68} Z', hexp(tuple(int(c * 0.8) for c in fill), a)),
            f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" rx="2" style="fill:{hx(fill)};fill-opacity:{a};stroke:{hx(ink)};stroke-opacity:{a};stroke-width:1.5"/>']
SP = 96
def star_scatter(dark):
    """stars scattered across the black, one tile of them repeated (centre tiles)"""
    if not dark: return lambda *a: []
    seeds = [(14, 18, 4.5, 0.55, -80), (70, 10, 2.2, 0.35, -95), (58, 58, 3.5, 0.45, -70), (22, 76, 2.0, 0.3, -100), (84, 84, 1.4, 0.3, -90)]
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        out = []
        for px, py, r, a, rot in seeds:
            pts = []
            for i in range(10):
                ang = math.radians(rot + i * 36); rr = r if i % 2 == 0 else r * 0.5
                pts.append(f'{x + px + rr * math.cos(ang):.2f},{y + py + rr * math.sin(ang):.2f}')
            out.append(f'<path d="M{" L".join(pts)} Z" style="fill:{hx(STAR)};fill-opacity:{a};stroke:{hx(STAR)};stroke-opacity:{a};stroke-width:{r * 0.3:.2f};stroke-linejoin:round"/>')
        return out
    return ex
def corner_star(r=7):
    def ex(n, x, y, w_, h_):
        if n == 'topleft': return fatstar(x + r + 2, y + r + 2, r, STAR, rot=-80, lw=2)
        return []
    return ex

# ------------------------------------------------------------------ plasma styles: thick round ink outline, star in the corner
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is NIGHT
    OUT = hexp(PINK if dark else INKC, 0.95)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=SP, tile_center=True, r=r, fill=cls('Background', 0.97), line=OUT, lw=3, margins=m,
                               extra=chain(star_scatter(dark), corner_star()), shadow=(16, r, 0.5 if dark else 0.0, 4, (40, 10, 40)))
    return dict(
        dialog=box(16, 20, (22, 22, 22, 22)),
        header=dict(header=dict(borders=(20, 20, 20, 3), r=(16, 16, 0, 0), fill=cls('Background', 0.96), line=OUT, lw=3, line_sides='ltr',
                                extra=chain(corner_star(), lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, hexp(PINK if not dark else LAV))] if n.startswith('bottom') else []), margins=(20, 20, 20, 14)),
                    footer=dict(borders=(20, 3, 20, 20), r=(0, 0, 16, 16), fill=cls('Background', 0.96), line=OUT, lw=3, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(PINK if not dark else LAV))] if n.startswith('top') else [], margins=(20, 14, 20, 20))),
        panel=dict(borders=(20, 14, 20, 14), C=SP, tile_center=True, r=20, fill=cls('Background', 0.97), line=OUT, lw=3, margins=(18, 6, 18, 6),
                   shadow=(14, 20, 0.5 if dark else 0.15, 3, (40, 10, 40))),
        tooltip=dict(borders=(12, 12, 12, 12), r=10, fill=cls('Background', 0.97), line=OUT, lw=2, margins=(12, 7, 12, 7)),
        widget=box(18, 22, (26, 26, 26, 24)),
        viewitem=dict(borders=(10, 10, 10, 10), margins=(10, 5, 10, 5),
                      hover=dict(r=8, fill=cls('Highlight', 0.18)), focus=dict(r=8, line=cls('Highlight'), lw=2),
                      selected=dict(r=8, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=8, fill=cls('Highlight', 0.55))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {   # a little star sits under the focused app
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(PINK, 0.24), line=hexp(PINK), lw=2,
                          extra=pill_extra(side, hexp(STAR), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(PINK, 0.14)),
            'attention': dict(borders=task_borders(side, 12, 10), r=12, fill=hexp(STAR, 0.4), line=hexp(STAR), lw=2),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, hexp(LAV, 0.7), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Thick round outlines, cartoon stars and candy pink.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a ribbon banner with a star, pink rule; star buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is NIGHT
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=3, TLW=24 + 54, TRW=24 + 16, BH=32 + 3 + 16, rtop=16,
             shadow=(24, 0.55 if dark else 0.22, 0.1, 6, (40, 10, 40)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            mx_ = n.startswith('max-')
            x0 = bx0 + (14 if nn == 'topleft' and not mx_ else 0); x1 = bx0 + bw - (14 if nn == 'topright' and not mx_ else 0)
            out.append(rect(x0, by0 + TT - 3, x1 - x0, 3, hexp(PINK, a)))
        if nn == 'topleft':
            out += ribbon(bx0 + 20, by0 + 10, 30, 16, LAV, a=a)
            out += fatstar(bx0 + 35, by0 + 18, 8, STAR, a=a, lw=2)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(PINK if dark else INKC, 1 if act else 0.4), rtop=16, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2 + 0.5
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        fill = PINK if kind == 'close' else (STAR if kind in ('maximize', 'restore') else LAV)
        r = 10.5 if (hov or prs) else 9
        out = fatstar(cx, cy, r, fill, a=op, lw=2.2)
        if prs: out.append(f'<circle cx="{cx}" cy="{cy}" r="2.5" style="fill:{hx(INKC)}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 26))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 26, 26, 26, 3, (58, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A ribbon banner with a star, a pink rule; cartoon star buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.puffstar.{P['key']}.desktop", P['name'], 'Black and pink, fat cartoon stars, ribbon banners.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(STAR if P is NIGHT else (214, 60, 120)), hx(PINK if P is NIGHT else INKC), 'PUFFSTAR', 'puffing up', 'Lilita One', 'bar', letter=4, size=72))

install_widget(HERE, PKG, 'org.kde.puffstar.menu')
write_env(ROOT, 'Puffstar', 'puffstar', VARIANTS, 'night', 'dark=night light=pastel pink=pastel black=night',
          lambda P: P['plasma'], widgets='org.kde.puffstar.menu@120,100,480,420',
          extra={'WM_FONT': 'Lilita One,12,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
