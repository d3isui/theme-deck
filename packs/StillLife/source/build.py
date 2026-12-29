"""Still Life — quiet bottles, boxes and jugs in dusty, chalky colours on a table. Soft rounded cards, vessel-shaped
window buttons, a table-ledge bar. Light 'Morning' and dark 'Umber' (the same table by lamplight)."""
import sys, os, math
import numpy as np
import cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
BONE, TAUPE, ROSE, SAGE, SLATE, OCHRE, UMBER = (214, 204, 186), (178, 166, 148), (188, 134, 124), (142, 156, 136), (122, 133, 148), (206, 178, 132), (112, 100, 90)
MORNING = dict(key='morning', label='Morning (light)', id='StillLifeMorning', name='Still Life Morning',
    win=(236, 230, 219), view=(244, 240, 232), surf=(226, 218, 204), header=(232, 225, 212), text=(62, 56, 50), muted=(138, 128, 116),
    accent=ROSE, selbg=(122, 133, 128), seltext=(250, 246, 238), link=(90, 104, 132), visited=(150, 96, 110), pos=(108, 130, 96),
    neu=(176, 140, 80), neg=(170, 92, 82), hover=ROSE, comp_bg=(46, 41, 37), comp_text=(226, 218, 204), icons='breeze',
    wall=(222, 214, 200), table=(200, 188, 168), light=1.0)
UMBERV = dict(key='umber', label='Umber (dark)', id='StillLifeUmber', name='Still Life Umber',
    win=(44, 40, 36), view=(36, 33, 30), surf=(56, 51, 46), header=(48, 43, 39), text=(228, 220, 206), muted=(156, 146, 132),
    accent=(206, 156, 144), selbg=(150, 160, 146), seltext=(36, 33, 30), link=(160, 176, 204), visited=(210, 160, 170), pos=(156, 180, 140),
    neu=(214, 180, 120), neg=(214, 130, 118), hover=(206, 156, 144), comp_bg=(236, 230, 219), comp_text=(62, 56, 50), icons='breeze-dark',
    wall=(54, 47, 41), table=(78, 68, 58), light=0.62)
VARIANTS = (MORNING, UMBERV)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is UMBERV:
        ansi = [((60, 54, 48), (130, 120, 108)), ((214, 130, 118), (232, 168, 156)), ((156, 180, 140), (190, 208, 176)), ((214, 180, 120), (232, 206, 160)),
                ((150, 166, 196), (184, 196, 220)), ((190, 150, 176), (214, 184, 204)), ((136, 176, 172), (176, 206, 200)), ((214, 206, 192), (244, 238, 228))]
    else:
        ansi = [((62, 56, 50), (138, 128, 116)), ((160, 82, 72), (186, 116, 104)), ((96, 120, 84), (124, 148, 110)), ((150, 114, 52), (180, 144, 84)),
                ((84, 98, 128), (112, 126, 156)), ((136, 88, 116), (164, 118, 144)), ((76, 116, 112), (104, 144, 140)), ((196, 188, 174), (250, 246, 238))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: soft chalky cards; the bar is a table ledge
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
soft = lambda r, m, fill=0.98: dict(borders=(r + 2,) * 4, r=r, fill=cls('Background', fill), line=INK(0.07), lw=1, margins=m,
                                    shadow=(22, r, 0.16, 6, (70, 56, 44)))
def ledge(face):
    """the front edge of a table: a lit lip on the side facing the room, a soft shade under it"""
    def ex(n, x, y, w_, h_):
        if face == 't' and n.startswith('top'): return [rect(x, y, w_, 2, cls('ViewBackground', 0.9)), rect(x, y + 2, w_, 1, INK(0.10)), rect(x, y + 3, w_, 4, INK(0.03))]
        if face == 'b' and n.startswith('bottom'): return [rect(x, y + h_ - 2, w_, 2, cls('ViewBackground', 0.9)), rect(x, y + h_ - 3, w_, 1, INK(0.10))]
        if face == 'l' and n.endswith('left'): return [rect(x, y, 2, h_, cls('ViewBackground', 0.9)), rect(x + 2, y, 1, h_, INK(0.10))]
        if face == 'r' and n.endswith('right'): return [rect(x + w_ - 2, y, 2, h_, cls('ViewBackground', 0.9)), rect(x + w_ - 3, y, 1, h_, INK(0.10))]
        return []
    B = {'t': (4, 8, 4, 4), 'b': (4, 4, 4, 8), 'l': (8, 4, 4, 4), 'r': (4, 4, 8, 4)}[face]
    return dict(borders=B, r=0, fill=cls('Background', 0.99), extra=ex, margins=(12, 6, 12, 5) if face in 'tb' else (6, 12, 5, 12))
look = dict(
    dialog=soft(12, (18, 18, 18, 18)),
    header=dict(header=dict(borders=(14, 14, 14, 2), r=(12, 12, 0, 0), fill=cls('Background', 0.98), margins=(18, 18, 18, 14),
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, INK(0.08))] if n.startswith('bottom') else []),
                footer=dict(borders=(14, 2, 14, 14), r=(0, 0, 12, 12), fill=cls('Background', 0.98), margins=(18, 14, 18, 18),
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, INK(0.08))] if n.startswith('top') else [])),
    panel=ledge('t'), panel_by_loc={'south': ledge('t'), 'north': ledge('b'), 'west': ledge('r'), 'east': ledge('l'), '': ledge('t')},
    tooltip=soft(10, (12, 8, 12, 8), 0.99),
    widget=soft(14, (22, 20, 22, 20), 0.94),
    viewitem=dict(borders=(10, 10, 10, 10), margins=(12, 6, 12, 6),
                  hover=dict(r=10, fill=INK(0.05)), focus=dict(r=10, line=INK(0.3)),
                  selected=dict(r=10, fill=cls('Highlight', 0.30)), **{'selected+hover': dict(r=10, fill=cls('Highlight', 0.38))}),
    task_pad=(6, 6),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 12, 10)),
        'focus': dict(borders=task_borders(side, 12, 10), r=12, fill=cls('Highlight', 0.26)),
        'hover': dict(borders=task_borders(side, 12, 10), r=12, fill=INK(0.06)),
        'attention': dict(borders=task_borders(side, 12, 10), r=12, fill=cls('NeutralText', 0.35)),
        'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, INK(0.25), 2, 4)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/StillLife'
STYLE_SVGS = style_pack(DT, 'StillLife', 'Still Life', 'Soft chalky cards and a table-ledge bar. Follows your colour scheme.', stylemap(MORNING), look)

# ------------------------------------------------------------------ vessels (shared by buttons, wallpaper)
# a profile: list of (height fraction from the base, half-width fraction); mirrored to make a silhouette
PROFILES = {
    'bottle': [(0, .50), (.05, .52), (.55, .52), (.64, .34), (.70, .17), (.94, .17), (.97, .20), (1, .19)],
    'jug':    [(0, .40), (.06, .48), (.40, .52), (.62, .42), (.78, .30), (.90, .33), (1, .36)],
    'tin':    [(0, .50), (.98, .50), (1, .48)],
    'bowl':   [(0, .26), (.12, .38), (.55, .50), (1, .52)],
    'flask':  [(0, .48), (.30, .50), (.52, .44), (.62, .18), (.95, .16), (1, .19)],
    'box':    [(0, .50), (1, .50)],
}
def silhouette(kind, cx, base, wdt, hgt):
    pr = PROFILES[kind]
    right = [(cx + f * wdt, base - h * hgt) for h, f in pr]
    left = [(cx - f * wdt, base - h * hgt) for h, f in reversed(pr)]
    return right + left
def svg_vessel(kind, cx, base, wdt, hgt, col, op=1.0):
    pts = silhouette(kind, cx, base, wdt, hgt)
    d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z'
    lit = mix(col, (255, 255, 255), 0.18)
    clip_w = wdt * 0.36
    return (f'<path d="{d}" style="fill:{hx(col)};fill-opacity:{op};stroke:{hx(mix(col, (0, 0, 0), 0.25))};stroke-opacity:{0.5*op};stroke-width:0.8;stroke-linejoin:round"/>'
            f'<path d="{d}" style="fill:{hx(lit)};fill-opacity:{0.55*op}" transform="translate({cx} 0) scale(0.42 1) translate({-cx - wdt*0.35} 0)"/>')

# ------------------------------------------------------------------ aurorae: a soft card; the buttons are little vessels on a shelf
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is UMBERV
    g = dict(PL=24, PR=24, PT=16, PB=34, TT=40, BORD=1, TLW=24 + 14, TRW=24 + 14, BH=34 + 1 + 12, rtop=12, rbot=12,
             shadow=(26, 0.55 if dark else 0.17, 0.3 if dark else 0.08, 8, (0, 0, 0) if dark else (70, 56, 44)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        if nn in ('topleft', 'top', 'topright'):   # the shelf the buttons stand on
            x0 = bx0 + (12 if nn == 'topleft' and not n.startswith('max-') else 0); x1 = bx0 + bw - (12 if nn == 'topright' and not n.startswith('max-') else 0)
            return [rect(x0, by0 + 40 - 3, x1 - x0, 1, hexp(P['text'], 0.08)), rect(x0, by0 + 40 - 2, x1 - x0, 2, hexp(P['view'], 0.7 if active else 0.4))]
        return []
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['text'], 0.10 if a else 0.06), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        cx = bw / 2; base = bh - 6
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        shape, col, (vw, vh) = {'close': ('jug', ROSE, (8.5, 18)), 'maximize': ('bottle', SLATE, (7, 22)), 'restore': ('tin', SLATE, (7, 14)),
                                'minimize': ('bowl', SAGE, (9.5, 9))}.get(kind, ('tin', OCHRE, (6, 12)))
        if dim: col = mix(col, P['win'], 0.55)
        if hov or prs: col = mix(col, (0, 0, 0), 0.12 if prs else 0.04)
        out = [f'<ellipse cx="{cx+2}" cy="{base+0.6}" rx="{vw+2}" ry="1.6" style="fill:#000000;fill-opacity:{0.10*op}"/>', svg_vessel(shape, cx, base, vw, vh, col, op)]
        if (hov or prs) and not dim:
            cy = base - vh * (0.32 if shape != 'bowl' else 0.5)
            G = {'close': f'M{cx-2.4},{cy-2.4} L{cx+2.4},{cy+2.4} M{cx+2.4},{cy-2.4} L{cx-2.4},{cy+2.4}', 'maximize': f'M{cx},{cy-2.6} L{cx},{cy+2.6} M{cx-2.6},{cy} L{cx+2.6},{cy}',
                 'restore': f'M{cx-2.6},{cy} L{cx+2.6},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:#faf6ee;stroke-width:1.4;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 36))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (0, 4), (14, 14), 36, 24, 36, 4, (16, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A soft chalky card; the buttons are little vessels standing on the title shelf')

# ------------------------------------------------------------------ wallpaper: a group of vessels on a table, painted softly
GROUP = [  # x, base y, half width, height (in 1440-high units), kind, colour
    (0.585, 0.700, 52, 560, 'bottle', SLATE), (0.660, 0.705, 120, 300, 'box', BONE), (0.700, 0.712, 34, 430, 'flask', UMBER),
    (0.735, 0.722, 92, 330, 'jug', ROSE), (0.545, 0.730, 76, 250, 'tin', OCHRE), (0.640, 0.742, 70, 190, 'tin', TAUPE),
    (0.790, 0.738, 125, 95, 'bowl', SAGE), (0.500, 0.748, 44, 330, 'bottle', BONE)]
def wall(P):
    def make(W, H):
        s_ = H / 1440
        rng = np.random.default_rng(31)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        ty = H * 0.62
        img = np.zeros((H, W, 3), np.float32)
        wallc, tab = np.array(P['wall'], np.float32), np.array(P['table'], np.float32)
        img[:] = wallc * (1.03 - 0.10 * (xx / W))[..., None]          # light from the left
        tmask = (yy > ty).astype(np.float32)
        tmask = cv2.GaussianBlur(tmask, (0, 0), 2 * s_)
        img = img * (1 - tmask[..., None]) + (tab * (1.06 - 0.12 * (xx / W))[..., None] * (1 - 0.10 * ((yy - ty) / H))[..., None]) * tmask[..., None]
        # vessels, back to front
        for xf, bf, hw, hh, kind, col in sorted(GROUP, key=lambda g_: g_[1]):
            xf = 0.66 + (xf - 0.66) * 0.62   # a tight group, as in the paintings
            cx, base, hw_, hh_ = xf * W, bf * H, hw * s_ * 1.5, hh * s_ * 1.12
            pts = silhouette(kind, cx, base, hw_, hh_)
            m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
            m = cv2.GaussianBlur(np.asarray(m).astype(np.float32) / 255, (0, 0), 1.6 * s_)
            # cast shadow: the silhouette squashed onto the table, falling to the right
            sh = Image.new('L', (W, H), 0)
            sp = [(cx + (x - cx) * 1.0 + (base - y) * 0.55, base - (base - y) * 0.10) for x, y in pts]
            ImageDraw.Draw(sh).polygon(sp, fill=255)
            sh = cv2.GaussianBlur(np.asarray(sh).astype(np.float32) / 255, (0, 0), 14 * s_)
            img *= (1 - sh[..., None] * (0.20 if P is MORNING else 0.40))
            # body shading: lit on the left, turning away on the right
            u = np.clip((xx - (cx - hw_)) / (2 * hw_), 0, 1)
            shade = (1.10 - 0.32 * u ** 1.4) * P['light'] + (1 - P['light']) * (0.55 + 0.6 * np.clip(1 - u * 1.4, 0, 1))
            body = np.array(col, np.float32)[None, None, :] * shade[..., None]
            img = img * (1 - m[..., None]) + body * m[..., None]
            if kind in ('jug', 'bowl', 'tin', 'box'):   # the dark mouth / a lid line
                top = base - hh_
                ell = Image.new('L', (W, H), 0)
                rx = hw_ * PROFILES[kind][-1][1] * 0.95
                ImageDraw.Draw(ell).ellipse([cx - rx, top - rx * 0.16, cx + rx, top + rx * 0.16], fill=255)
                ell = cv2.GaussianBlur(np.asarray(ell).astype(np.float32) / 255, (0, 0), 1.5 * s_)
                img *= (1 - ell[..., None] * 0.22)
        # painterly: soft low-frequency mottling + canvas grain
        lo = cv2.GaussianBlur(cv2.resize(rng.normal(0, 1, (H // 90 + 1, W // 90 + 1)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 30 * s_)
        img *= (1 + 0.012 * lo[..., None])
        weave = (np.sin(xx * 1.9) * np.sin(yy * 1.9)) * 2.0
        img += weave[..., None] + rng.normal(0, 2.0, (H, W, 1))
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.stilllife.{P['key']}.desktop", P['name'], 'Quiet vessels in chalky colours on a table.', P['id'], 'StillLife', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(P['accent']), 'natura morta', 'arranging', 'Cormorant Garamond', 'dots', letter=2, weight='Font.Medium', size=56))

install_widget(HERE, PKG, 'org.kde.stilllife.vessels')
write_env(ROOT, 'Still Life', 'stilllife', VARIANTS, 'morning', 'light=morning dark=umber day=morning night=umber lamp=umber', lambda P: 'StillLife',
          widgets='org.kde.stilllife.vessels@120,100,460,400',
          extra={'WM_FONT': 'Cormorant Garamond,13,-1,5,500,1,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
