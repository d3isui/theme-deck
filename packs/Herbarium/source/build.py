"""Herbarium — pressed-specimen plates: sepia ink on aged paper by day, pale sage lines in a moonlit
greenhouse by night. Specimen-tape corners, a fern sprig in each title bar, seed-pod buttons.
Light 'Pressed', dark 'Greenhouse'."""
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
FELL = os.path.join(HERE, '..', '..', '..', 'kit', 'fonts', 'imfell', 'IMFeENrm28P.ttf')
PRESSED = dict(key='pressed', label='Pressed (light)', id='HerbariumPressed', name='Herbarium Pressed',
    win=(236, 226, 200), view=(244, 237, 218), surf=(224, 212, 182), header=(236, 226, 200), text=(52, 44, 32), muted=(122, 106, 84),
    accent=(86, 112, 70), selbg=(92, 118, 74), seltext=(250, 246, 232), link=(116, 72, 40), visited=(122, 62, 92), pos=(86, 112, 70),
    neu=(176, 120, 40), neg=(156, 52, 40), hover=(86, 112, 70), comp_bg=(18, 26, 22), comp_text=(220, 228, 206), icons='breeze',
    ink=(52, 44, 32), leaf=(86, 112, 70), paper=(236, 226, 200), sha=0.22)
GREENHOUSE = dict(key='greenhouse', label='Greenhouse (dark)', id='HerbariumGreenhouse', name='Herbarium Greenhouse',
    win=(18, 26, 22), view=(12, 19, 16), surf=(30, 42, 35), header=(18, 26, 22), text=(220, 228, 206), muted=(142, 158, 134),
    accent=(176, 206, 140), selbg=(132, 172, 112), seltext=(12, 19, 16), link=(214, 194, 134), visited=(214, 160, 190), pos=(162, 204, 132),
    neu=(222, 182, 102), neg=(228, 122, 98), hover=(176, 206, 140), comp_bg=(236, 226, 200), comp_text=(52, 44, 32), icons='breeze-dark',
    ink=(220, 228, 206), leaf=(162, 204, 132), paper=(18, 26, 22), sha=0.55)
VARIANTS = (PRESSED, GREENHOUSE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PRESSED:
        ansi = [((52, 44, 32), (122, 106, 84)), ((156, 52, 40), (190, 88, 66)), ((86, 112, 70), (112, 142, 92)), ((160, 108, 30), (196, 146, 64)),
                ((60, 90, 120), (92, 124, 154)), ((122, 62, 92), (156, 96, 126)), ((60, 110, 100), (90, 142, 130)), ((196, 186, 160), (250, 246, 232))]
    else:
        ansi = [((30, 42, 35), (100, 116, 96)), ((228, 122, 98), (240, 160, 140)), ((162, 204, 132), (196, 226, 170)), ((222, 182, 102), (238, 210, 150)),
                ((130, 170, 200), (170, 200, 222)), ((206, 150, 186), (226, 186, 210)), ((126, 196, 176), (170, 222, 204)), ((200, 210, 190), (244, 248, 236))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: ruled labels, specimen tape
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def tape(n, x, y, w_, h_):
    """translucent mounting tape across the top corners"""
    out = []
    for nn, cx in (('topleft', x + 9), ('topright', x + w_ - 9)):
        if n == nn:
            ang = -38 if nn == 'topleft' else 38
            out.append(f'<rect x="{cx-10}" y="{y+6}" width="20" height="6" transform="rotate({ang} {cx} {y+9})" {INK(0.10).attrs()}/>')
    return out
def ruled(n, x, y, w_, h_, r=4):
    return inner_line(n, x, y, w_, h_, r, 0, INK(0.55)) + inner_line(n, x, y, w_, h_, max(r - 3, 0), 3, INK(0.18))
look = dict(
    dialog=dict(borders=(14, 14, 14, 14), r=4, fill=cls('Background', 0.985), extra=chain(ruled, tape), margins=(16, 15, 16, 15), shadow=(18, 4, 0.20, 5)),
    header=dict(header=dict(borders=(14, 14, 14, 3), r=(4, 4, 0, 0), fill=cls('Background', 0.985),
                            extra=lambda n, x, y, w_, h_: (ruled(n, x, y, w_, h_ + 8) + tape(n, x, y, w_, h_) if not n.startswith('bottom')
                                                           else [rect(x, y + h_ - 1, w_, 1, INK(0.35))]),
                            margins=(16, 15, 16, 15)),
                footer=dict(borders=(14, 3, 14, 14), r=(0, 0, 4, 4), fill=cls('Background', 0.985),
                            extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 1, INK(0.35))] if n.startswith('top') else ruled(n, x, y - 8, w_, h_ + 8)),
                            margins=(16, 15, 16, 15))),
    panel=dict(borders=(14, 14, 14, 14), r=8, fill=cls('Background', 0.96), extra=ruled, margins=(4, 8, 4, 8), shadow=(14, 8, 0.18, 3)),
    tooltip=dict(borders=(8, 8, 8, 8), r=3, fill=cls('Background', 0.99), line=INK(0.5), margins=(10, 7, 10, 7), shadow=(10, 3, 0.18, 3)),
    widget=dict(borders=(14, 14, 14, 14), r=4, fill=cls('Background', 0.94), extra=chain(ruled, tape), margins=(20, 18, 20, 18), shadow=(16, 4, 0.16, 4)),
    viewitem=dict(borders=(6, 6, 6, 6), margins=(9, 5, 9, 5),
                  hover=dict(r=3, fill=INK(0.05)), focus=dict(r=3, line=INK(0.45)),
                  selected=dict(r=3, fill=cls('Highlight', 0.18), line=cls('Highlight', 0.6)),
                  **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.26), line=cls('Highlight', 0.8))}),
    task_pad=(6, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 10, 8)),
        'focus': dict(borders=task_borders(side, 10, 8), r=10, fill=cls('Highlight', 0.16), extra=pill_extra(side, cls('Highlight'), 3, 1)),
        'hover': dict(borders=task_borders(side, 10, 8), r=10, fill=INK(0.06)),
        'attention': dict(borders=task_borders(side, 10, 8), r=10, fill=cls('NeutralText', 0.18), extra=pill_extra(side, cls('NeutralText'), 3, 1)),
        'minimized': dict(borders=task_borders(side, 10, 8), extra=pill_extra(side, INK(0.25), 2, 1)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Herbarium'
STYLE_SVGS = style_pack(DT, 'Herbarium', 'Herbarium', 'Ruled specimen labels and mounting tape. Follows your colour scheme.', stylemap(PRESSED), look)

# ------------------------------------------------------------------ a fern sprig (svg path), used in title bars
def sprig(x0, y0, s=1.0, leaves=6):
    """a curved stem with alternating leaflets; returns (stem path d, [leaf path d])"""
    pts = [(x0 + s * t * 30, y0 - s * (math.sin(t * 2.2) * 6 + t * 4)) for t in [i / 12 for i in range(13)]]
    stem = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    lv = []
    for k in range(1, leaves + 1):
        t = k / (leaves + 1); i = int(t * 12)
        bx, by = pts[i]
        side = 1 if k % 2 else -1
        L = s * (7 - 4 * t)
        ang = -1.1 * side - 0.4
        tx, ty = bx + math.cos(ang) * L, by + math.sin(ang) * L
        nx, ny = -math.sin(ang) * L * 0.35, math.cos(ang) * L * 0.35
        lv.append(f'M{bx:.1f},{by:.1f} Q{(bx+tx)/2+nx:.1f},{(by+ty)/2+ny:.1f} {tx:.1f},{ty:.1f} Q{(bx+tx)/2-nx:.1f},{(by+ty)/2-ny:.1f} {bx:.1f},{by:.1f} Z')
    return stem, lv

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=22, PR=22, PT=14, PB=26, TT=36, BORD=2, TLW=22 + 52, TRW=22 + 10, BH=26 + 2 + 6, rtop=6,
             shadow=(22, P['sha'], P['sha'] * 0.5, 7, (30, 24, 12)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        out = []
        nn = n[4:] if n.startswith('max-') else n
        a = 1.0 if active else 0.45
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + 36 - 1, bw, 1, hexp(P['ink'], 0.35 * a)))
            out.append(rect(bx0, by0 + 36 - 4, bw, 1, hexp(P['ink'], 0.12 * a)))
        if nn == 'topleft':
            stem, lv = sprig(bx0 + 12, by0 + 26, 1.15)
            out.append(f'<path d="{stem}" style="fill:none;stroke:{hx(P["ink"])};stroke-width:1.1;stroke-opacity:{0.8*a};stroke-linecap:round"/>')
            for d_ in lv: out.append(f'<path d="{d_}" style="fill:{hx(P["leaf"])};fill-opacity:{0.85*a};stroke:{hx(P["ink"])};stroke-width:0.6;stroke-opacity:{0.6*a}"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['ink'], 0.45 if a else 0.25), rtop=6, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def pod(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 0.9)
        fillc = (P['neg'] if kind == 'close' else P['leaf'])
        out = [f'<ellipse cx="{cx}" cy="{cy}" rx="8" ry="7.5" style="fill:{hx(fillc) if (hov or prs) else "none"};fill-opacity:{0.9 if prs else 0.8};stroke:{hx(P["ink"])};stroke-width:1;stroke-opacity:{op}"/>']
        ink = hx(P['paper']) if (hov or prs) else hx(P['ink'])
        G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'minimize': f'M{cx-3.5},{cy+.5} L{cx+3.5},{cy+.5}',
             'maximize': f'M{cx},{cy-4} L{cx+4},{cy} L{cx},{cy+4} L{cx-4},{cy} Z',
             'restore': f'M{cx},{cy-3} L{cx+3},{cy} L{cx},{cy+3} L{cx-3},{cy} Z',
             'keepabove': f'M{cx-3},{cy+2} L{cx},{cy-2} L{cx+3},{cy+2}', 'keepbelow': f'M{cx-3},{cy-2} L{cx},{cy+2} L{cx+3},{cy-2}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-3.5},{cy-2} L{cx+3.5},{cy-2}', 'help': f'M{cx},{cy+3} L{cx},{cy+3.5} M{cx},{cy+1} L{cx},{cy-.5} L{cx+2},{cy-2.5} L{cx-1.5},{cy-3.5}'}[kind]
        out.append(f'<path d="{G}" style="fill:none;stroke:{ink};stroke-width:1.2;stroke-linecap:round;stroke-linejoin:round;stroke-opacity:{1 if (hov or prs) else op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, pod, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['ink'], P['muted'], 'Center'),
               rc_layout(g, (7, 7), (12, 12), 22, 22, 22, 5, (56, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'A specimen label: ruled edge, a fern sprig, seed-pod buttons')

# ------------------------------------------------------------------ wallpaper: a pressed fern plate with its label
import cv2
def frond(img, base, angle, length, ink, leafc, s_):
    """a once-pinnate frond (polypody): a gently curving rachis with alternate, lance-shaped pinnae"""
    n = 34
    pts = []; x, y, a = base[0], base[1], angle
    seg = length / n
    for i in range(n + 1):
        pts.append((x, y)); a += 0.012; x += math.cos(a) * seg; y += math.sin(a) * seg
    for i in range(3, n - 1):
        t = i / n
        px, py = pts[i]
        tang = math.atan2(pts[i + 1][1] - py, pts[i + 1][0] - px)
        side = 1 if i % 2 else -1
        L = length * 0.30 * (math.sin(math.pi * min(1.0, 0.15 + t * 0.95)) ** 0.8) * (1.05 - 0.45 * t)
        if L < 10 * s_: continue
        ang = tang + side * 1.10
        Wd = L * 0.15
        axis = [(px + math.cos(ang + side * 0.12 * u * u) * L * u, py + math.sin(ang + side * 0.12 * u * u) * L * u) for u in np.linspace(0, 1, 18)]
        left, right = [], []
        for k, (ax, ay) in enumerate(axis):
            u = k / 17
            wv = Wd * math.sin(math.pi * u) ** 0.6
            nx, ny = -math.sin(ang), math.cos(ang)
            left.append((ax + nx * wv, ay + ny * wv)); right.append((ax - nx * wv, ay - ny * wv))
        poly = np.array(left + right[::-1], np.int32)
        cv2.fillPoly(img, [poly], leafc, cv2.LINE_AA)
        cv2.polylines(img, [poly], True, ink, 1, cv2.LINE_AA)
        cv2.polylines(img, [np.array(axis[:16], np.int32)], False, ink, 1, cv2.LINE_AA)
    cv2.polylines(img, [np.array(pts, np.int32)], False, ink, max(1, int(2.4 * s_)), cv2.LINE_AA)
def wall(P):
    day = P is PRESSED
    def make(W, H):
        s_ = H / 1440
        rng = np.random.default_rng(21)
        paper = np.array(P['paper'], np.float32)
        img = np.zeros((H, W, 3), np.float32) + paper
        # foxing / moonlight
        n = cv2.GaussianBlur(rng.normal(0, 1, (H // 8, W // 8)).astype(np.float32), (0, 0), 6)
        img += cv2.resize(n, (W, H))[..., None] * (np.array((10, 9, 4)) if day else np.array((3, 6, 4)))
        Y, X = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
        glow = np.exp(-(((X - W * 0.18) / (W * 0.35)) ** 2 + ((Y - H * 0.05) / (H * 0.5)) ** 2))
        img += cv2.resize(glow, (W, H))[..., None] * (np.array((-14, -16, -22)) if day else np.array((30, 40, 34)))
        img = np.clip(img, 0, 255).astype(np.uint8)
        ink = [int(v) for v in P['ink']]
        leafc = [int(v * 0.75 + p * 0.25) for v, p in zip(P['leaf'], P['paper'])]
        frond(img, (int(0.60 * W), int(1.02 * H)), -1.85, 1150 * s_, ink, leafc, s_)
        frond(img, (int(0.74 * W), int(1.04 * H)), -1.45, 820 * s_, ink, leafc, s_)
        im = Image.fromarray(img); d = ImageDraw.Draw(im)
        # specimen label, lower right
        lx, ly, lw, lh = int(0.82 * W), int(0.76 * H), int(470 * s_), int(230 * s_)
        lab = tuple(int(v) for v in (np.array(P['view']) if day else np.array(P['surf'])))
        d.rectangle((lx, ly, lx + lw, ly + lh), fill=lab, outline=tuple(ink), width=max(1, int(2 * s_)))
        d.rectangle((lx + int(8 * s_), ly + int(8 * s_), lx + lw - int(8 * s_), ly + lh - int(8 * s_)), outline=tuple(ink), width=1)
        fb = ImageFont.truetype(FELL, int(30 * s_)); fs = ImageFont.truetype(FELL, int(22 * s_))
        d.text((lx + int(24 * s_), ly + int(22 * s_)), 'HERBARIUM', font=fs, fill=tuple(ink))
        d.text((lx + int(24 * s_), ly + int(60 * s_)), 'Polypodium vulgare L.', font=fb, fill=tuple(ink))
        for i, t in enumerate(['Common polypody', 'Shaded rock, north slope', 'No. 0042']):
            d.text((lx + int(24 * s_), ly + int((108 + i * 32) * s_)), t, font=fs, fill=tuple(ink))
        return im
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.herbarium.{P['key']}.desktop", P['name'], 'Pressed specimens: sepia ink on paper, or a moonlit greenhouse.', P['id'], 'Herbarium', P['id'], P['icons'],
        splash_qml(hx(P['paper']), hx(P['ink']), hx(P['leaf']), 'Herbarium', 'specimens of the season', 'IM FELL English', 'dots', letter=2, weight='Font.Normal', size=54))

install_widget(HERE, PKG, 'org.kde.herbarium.specimen')
write_env(ROOT, 'Herbarium', 'herbarium', VARIANTS, 'pressed', 'light=pressed dark=greenhouse day=pressed night=greenhouse', lambda P: 'Herbarium',
          widgets='org.kde.herbarium.specimen@60,60,460,320',
          extra={'WM_FONT': 'IM FELL English,13,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
