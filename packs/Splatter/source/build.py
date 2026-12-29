"""Splatter — a word sprayed through a typewriter stencil onto crumpled paper, and a splash of red paint that went
everywhere. Light 'Paper' (creased off-white, black overspray) and dark 'Ink' (charcoal sheet, white overspray)."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED = (196, 6, 20)
PAPER = dict(key='paper', label='Paper (light)', id='SplatterPaper', name='Splatter Paper', plasma='SplatterPaper',
    win=(228, 226, 222), view=(242, 240, 236), surf=(214, 212, 208), header=(222, 220, 216), text=(16, 16, 16), muted=(100, 98, 96),
    accent=RED, selbg=(186, 12, 26), seltext=(255, 255, 255), link=(40, 60, 110), visited=(120, 40, 60), pos=(60, 110, 50),
    neu=(176, 118, 20), neg=RED, hover=(186, 12, 26), comp_bg=(28, 27, 26), comp_text=(232, 230, 226), icons='breeze',
    solid='#dcd9d5', spray=(14, 14, 14))
INKV = dict(key='ink', label='Ink (dark)', id='SplatterInk', name='Splatter Ink', plasma='SplatterInk',
    win=(28, 27, 26), view=(19, 19, 18), surf=(40, 39, 37), header=(32, 31, 30), text=(232, 230, 226), muted=(150, 146, 140),
    accent=(232, 32, 42), selbg=(214, 24, 36), seltext=(255, 255, 255), link=(170, 190, 230), visited=(230, 150, 160), pos=(130, 200, 110),
    neu=(230, 180, 70), neg=(240, 60, 60), hover=(214, 24, 36), comp_bg=(228, 226, 222), comp_text=(16, 16, 16), icons='breeze-dark',
    solid='#1d1c1b', spray=(236, 234, 228))
VARIANTS = (PAPER, INKV)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is INKV:
        ansi = [((50, 48, 46), (120, 116, 110)), ((240, 60, 60), (255, 120, 110)), ((130, 200, 110), (176, 226, 150)), ((230, 180, 70), (246, 210, 130)),
                ((130, 160, 220), (170, 196, 240)), ((210, 120, 170), (232, 160, 200)), ((110, 190, 180), (150, 220, 210)), ((214, 212, 206), (255, 255, 250))]
    else:
        ansi = [((16, 16, 16), (100, 98, 96)), ((186, 10, 24), (214, 40, 50)), ((50, 100, 40), (70, 130, 56)), ((150, 100, 10), (180, 130, 30)),
                ((40, 60, 120), (66, 90, 150)), ((130, 40, 90), (160, 66, 120)), ((30, 100, 100), (50, 130, 126)), ((196, 194, 190), (255, 255, 252))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers: overspray, creases, splats
def spray_rect(x, y, w_, h_, rgb, a=1.0):
    """a sprayed bar: a soft halo of overspray around a solid core"""
    return [rect(x - 2, y - 2, w_ + 4, h_ + 4, hexp(rgb, 0.10 * a)), rect(x - 1, y - 1, w_ + 2, h_ + 2, hexp(rgb, 0.22 * a)), rect(x, y, w_, h_, hexp(rgb, 0.92 * a))]
def spray_dot(cx, cy, r, rgb, a=1.0):
    return [f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r + 2.2:.2f}" style="fill:{hx(rgb)};fill-opacity:{0.10 * a:.3f}"/>',
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r + 1:.2f}" style="fill:{hx(rgb)};fill-opacity:{0.25 * a:.3f}"/>',
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" style="fill:{hx(rgb)};fill-opacity:{0.95 * a:.3f}"/>']
def splat(cx, cy, s, rgb=RED, a=1.0, seed=4):
    """a paint splat: a lobed blot, a few droplets thrown outward and drips running down"""
    rnd = random.Random(seed); out = []
    pts = []
    for i in range(14):
        ang = 2 * math.pi * i / 14; rr = s * (3.2 + (1.6 if i % 3 == 0 else 0) * rnd.random())
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.85))
    out.append(f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" style="fill:{hx(rgb)};fill-opacity:{0.95 * a}"/>')
    for k in range(7):
        ang = rnd.uniform(-math.pi, math.pi * 0.3); dist = s * rnd.uniform(5, 8.5); r = s * rnd.uniform(0.35, 0.8)
        out.append(f'<circle cx="{cx + dist * math.cos(ang):.2f}" cy="{cy + dist * math.sin(ang):.2f}" r="{r:.2f}" style="fill:{hx(rgb)};fill-opacity:{0.95 * a}"/>')
    for dx, ln in ((-1.2, 6), (1.4, 9)):   # drips
        x = cx + dx * s; out.append(rect(x - 0.45 * s, cy, 0.9 * s, ln * s, hexp(rgb, 0.95 * a)))
        out.append(f'<circle cx="{x:.2f}" cy="{cy + ln * s:.2f}" r="{0.75 * s:.2f}" style="fill:{hx(rgb)};fill-opacity:{0.95 * a}"/>')
    return out
CP = 96
def creases(dark, seed=9):
    """crumpled-paper creases on a 48 px repeat: each a pale ridge beside a faint shadow (lines wrap, so tiles join)"""
    rnd = random.Random(seed)
    lines = []
    for _ in range(7):
        x0, y0 = rnd.uniform(0, CP), rnd.uniform(0, CP); ang = rnd.uniform(0, math.pi); L = rnd.uniform(40, 90)
        lines.append((x0, y0, x0 + L * math.cos(ang), y0 + L * math.sin(ang)))
    hi, lo = ((255, 255, 255), (0, 0, 0)) if not dark else ((255, 255, 255), (0, 0, 0))
    ahi, alo = (0.55, 0.08) if not dark else (0.07, 0.28)
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        out = []
        for x0, y0, x1, y1 in lines:
            for ox in (-CP, 0, CP):
                for oy in (-CP, 0, CP):
                    for dd, col, a in ((0, hi, ahi), (1, lo, alo)):
                        out.append(f'<path d="M{x + x0 + ox + dd:.2f},{y + y0 + oy:.2f} L{x + x1 + ox + dd:.2f},{y + y1 + oy:.2f}" '
                                   f'style="fill:none;stroke:{hx(col)};stroke-opacity:{a};stroke-width:1.2"/>')
        return out
    return ex
def edge_spray(rgb, sides=('top', 'bottom'), inset=3, th=2, a=0.85):
    def ex(n, x, y, w_, h_):
        if n == 'top' and 'top' in sides: return spray_rect(x, y + inset, w_, th, rgb, a)
        if n == 'bottom' and 'bottom' in sides: return spray_rect(x, y + h_ - inset - th, w_, th, rgb, a)
        return []
    return ex
def corner_splat(corner='bottomright', s=1.3, seed=4):
    def ex(n, x, y, w_, h_):
        if n != corner: return []
        return splat(x + w_ - 12, y + h_ - 15, s, seed=seed)
    return ex

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def red_spray(side):
    def ex(n, x, y, w_, h_):
        if side in 'tb' and n == ('bottom' if side == 'b' else 'top'):
            return spray_rect(x, y + h_ - 7 if side == 'b' else y + 4, w_, 3, RED)
        if side in 'lr' and n == ('right' if side == 'r' else 'left'):
            return spray_rect(x + w_ - 7 if side == 'r' else x + 4, y, 3, h_, RED)
        return []
    return ex
def look_for(P):
    dark = P is INKV
    S = P['spray']
    sheet = lambda b, m, extra=None: dict(borders=(b,) * 4, C=CP, tile_center=True, fill=cls('Background', 0.98), margins=m,
                                          extra=chain(creases(dark), edge_spray(S, ('top', 'bottom'), 4, 2.5), extra),
                                          shadow=(16, 0, 0.45 if dark else 0.22, 4, (0, 0, 0)))
    return dict(
        dialog=sheet(22, (22, 20, 22, 22), corner_splat(s=1.6)),
        header=dict(header=dict(borders=(14, 14, 14, 6), C=CP, fill=cls('Background', 0.97), margins=(16, 16, 16, 12),
                                extra=chain(creases(dark), edge_spray(S, ('bottom',), 2, 2))),
                    footer=dict(borders=(14, 6, 14, 14), C=CP, fill=cls('Background', 0.97), margins=(16, 12, 16, 16),
                                extra=chain(creases(dark), edge_spray(S, ('top',), 2, 2)))),
        panel=dict(borders=(10, 10, 10, 10), C=CP, tile_center=True, fill=cls('Background', 0.97), margins=(12, 4, 12, 4),
                   extra=chain(creases(dark), edge_spray(S, ('top', 'bottom'), 4, 2)), shadow=(12, 0, 0.4 if dark else 0.18, 2, (0, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), fill=cls('Background', 0.98), margins=(12, 7, 12, 7), extra=edge_spray(S, ('bottom',), 3, 1.5)),
        widget=sheet(24, (24, 22, 24, 24), corner_splat(s=1.7, seed=7)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(fill=cls('Highlight', 0.12)), focus=dict(line=cls('Highlight'), lw=1),
                      selected=dict(fill=cls('Highlight', 0.30)), **{'selected+hover': dict(fill=cls('Highlight', 0.40))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 10)),
            'focus': dict(borders=task_borders(side, 10, 10), fill=hexp(RED, 0.10), extra=red_spray(side)),
            'hover': dict(borders=task_borders(side, 10, 10), fill=cls('Text', 0.07)),
            'attention': dict(borders=task_borders(side, 10, 10), fill=cls('NeutralText', 0.30), extra=red_spray(side)),
            'minimized': dict(borders=task_borders(side, 10, 10), extra=edge_bar(side, cls('Text', 0.35), 2)),
        }[name],
    )
def edge_bar(side, paint, th):
    def ex(n, x, y, w_, h_):
        if side in 'tb' and n == ('bottom' if side == 'b' else 'top'):
            return [rect(x, y + h_ - 4 - th if side == 'b' else y + 4, w_, th, paint)]
        if side in 'lr' and n == ('right' if side == 'r' else 'left'):
            return [rect(x + w_ - 4 - th if side == 'r' else x + 4, y, th, h_, paint)]
        return []
    return ex
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Creased paper, black overspray and a splash of red paint.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a sprayed rule and a red splat; sprayed-dot buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is INKV
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 44, TRW=24 + 12, BH=32 + 1 + 12, rtop=0,
             shadow=(22, 0.55 if dark else 0.25, 0.1, 6, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += spray_rect(bx0, by0 + TT - 4, bw, 2.5, P['spray'], a)
        if nn == 'topleft':
            out += splat(bx0 + 22, by0 + 13, 1.9, RED, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['spray'], 0.25 if act else 0.12), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.3 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = RED if kind == 'close' else P['spray']
        r = 6.5 if (hov or prs) else 5
        out = spray_dot(cx, cy, r, col, op if not (hov or prs) else 1)
        G = {'close': f'M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
        if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["win"])};stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (48, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A sprayed rule under the title and a red splat; sprayed-dot buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.splatter.{P['key']}.desktop", P['name'], 'Typewriter stencil sprayed on crumpled paper, with red paint.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text']), hx(RED), 'splatter', 'shaking the can', 'Special Elite', 'bar', letter=4, size=56))

install_widget(HERE, PKG, 'org.kde.splatter.conditions')
write_env(ROOT, 'Splatter', 'splatter', VARIANTS, 'paper', 'light=paper dark=ink day=paper night=ink',
          lambda P: P['plasma'], widgets='org.kde.splatter.conditions@120,100,480,400',
          extra={'WM_FONT': 'Special Elite,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
