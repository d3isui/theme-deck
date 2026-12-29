"""Highmoor — high-fantasy MMO interface: gold-trimmed frames, gem buttons, action-bar slots.
Light 'Parchment' (quest log), dark 'Stonehold' (stone & leather)."""
import sys, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
GOLD, GOLD_HI, GOLD_LO, RIM = (212, 170, 80), (252, 226, 150), (122, 86, 30), (34, 24, 12)

PARCH = dict(key='parchment', label='Parchment (light)', id='HighmoorParchment', name='Highmoor Parchment',
    win=(236, 222, 190), view=(244, 234, 208), surf=(222, 204, 166), header=(214, 190, 146), text=(59, 42, 26), muted=(120, 96, 70),
    accent=(150, 100, 30), selbg=(128, 40, 26), seltext=(248, 238, 214), link=(40, 80, 140), visited=(110, 50, 120), pos=(60, 120, 40),
    neu=(170, 110, 20), neg=(160, 30, 26), comp_bg=(30, 26, 22), comp_text=(236, 220, 186), icons='breeze',
    t_top=(206, 178, 128), t_bot=(176, 142, 92), title=(44, 28, 14), shadow=0.35)
STONE = dict(key='stonehold', label='Stonehold (dark)', id='HighmoorStonehold', name='Highmoor Stonehold',
    win=(30, 26, 22), view=(20, 17, 15), surf=(44, 38, 32), header=(36, 31, 26), text=(236, 220, 186), muted=(160, 140, 110),
    accent=(230, 180, 70), selbg=(160, 112, 36), seltext=(20, 14, 8), link=(110, 160, 230), visited=(190, 140, 220), pos=(110, 200, 90),
    neu=(240, 180, 60), neg=(230, 80, 60), comp_bg=(236, 222, 190), comp_text=(59, 42, 26), icons='breeze-dark',
    t_top=(62, 54, 44), t_bot=(32, 28, 23), title=(238, 208, 140), shadow=0.6)
VARIANTS = (PARCH, STONE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PARCH:
        ansi = [((59, 42, 26), (120, 96, 70)), ((160, 30, 26), (196, 60, 40)), ((60, 110, 30), (90, 140, 50)), ((150, 100, 10), (190, 140, 30)),
                ((40, 80, 140), (70, 110, 170)), ((110, 50, 120), (150, 80, 150)), ((30, 110, 110), (60, 140, 140)), ((190, 170, 130), (250, 244, 226))]
    else:
        ansi = [((44, 38, 32), (110, 98, 84)), ((230, 80, 60), (250, 120, 96)), ((110, 200, 90), (160, 226, 130)), ((240, 180, 60), (252, 214, 120)),
                ((110, 160, 230), (160, 196, 245)), ((190, 140, 220), (216, 180, 236)), ((90, 190, 180), (140, 220, 210)), ((200, 186, 156), (250, 240, 216))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: gold-trimmed frames
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos'])}
def trim(n, x, y, w_, h_, r=4, rim=True):
    """Gold trim: dark rim, 2px gold (lit top-left), dark inner line, plus corner ornaments."""
    out = []
    def lines(off, paint):
        return inner_line(n, x, y, w_, h_, r, off, paint)
    if rim: out += lines(0, hexp(RIM, 0.9))
    out += lines(1, hexp(GOLD_HI)); out += lines(2, hexp(GOLD)); out += lines(3, hexp(GOLD_LO)); out += lines(4, hexp(RIM, 0.55))
    orn = {'topleft': (x + 2, y + 2), 'topright': (x + w_ - 12, y + 2), 'bottomleft': (x + 2, y + h_ - 12), 'bottomright': (x + w_ - 12, y + h_ - 12)}
    if n in orn:
        ox, oy = orn[n]
        out.append(path(f'M{ox + 5},{oy} L{ox + 10},{oy + 5} L{ox + 5},{oy + 10} L{ox},{oy + 5} Z', hexp(GOLD)))
        out.append(path(f'M{ox + 5},{oy + 1.5} L{ox + 8.5},{oy + 5} L{ox + 5},{oy + 8.5} L{ox + 1.5},{oy + 5} Z', hexp(GOLD_HI)))
        out.append(f'<circle cx="{ox + 5}" cy="{oy + 5}" r="1.6" style="fill:#7a1a12"/>')
    return out
BGc = lambda a=1.0: cls('Background', a)
def slot(frame_col, glow=None, inner=0.0):
    def ex(n, x, y, w_, h_):
        out = inner_line(n, x, y, w_, h_, 3, 0, hexp(RIM, 0.9))
        out += inner_line(n, x, y, w_, h_, 3, 1, hexp(frame_col))
        out += inner_line(n, x, y, w_, h_, 3, 2, hexp(mix(frame_col, (0, 0, 0), 0.4)))
        if glow:
            for k, a in enumerate([0.55, 0.3, 0.15]):
                out += inner_line(n, x, y, w_, h_, 3, 3 + k, hexp(glow, a))
        return out
    return ex
look = dict(
    dialog=dict(borders=(14, 14, 14, 14), r=4, fill=BGc(0.98), extra=trim, margins=(14, 14, 14, 14), shadow=(20, 4, 0.45, 4)),
    header=dict(header=dict(borders=(14, 14, 14, 3), r=(4, 4, 0, 0), fill=BGc(0.98),
                            extra=lambda n, x, y, w_, h_: (trim(n, x, y, w_, h_) if not n.startswith('bottom') else
                                                           [rect(x, y + h_ - 3, w_, 1, hexp(GOLD_LO)), rect(x, y + h_ - 2, w_, 1, hexp(GOLD)), rect(x, y + h_ - 1, w_, 1, hexp(GOLD_LO))]),
                            margins=(14, 14, 14, 14)),
                footer=dict(borders=(14, 3, 14, 14), r=(0, 0, 4, 4), fill=BGc(0.98),
                            extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 1, hexp(GOLD_LO)), rect(x, y + 1, w_, 1, hexp(GOLD))] if n.startswith('top') else
                                                           trim(n, x, y, w_, h_)),
                            margins=(14, 14, 14, 14))),
    panel=dict(borders=(14, 14, 14, 14), r=4, fill=BGc(0.98), extra=trim, margins=(8, 3, 8, 3), shadow=(16, 4, 0.4, 0)),
    tooltip=dict(borders=(12, 12, 12, 12), r=4, fill=BGc(0.97), extra=lambda n, x, y, w_, h_: trim(n, x, y, w_, h_), margins=(12, 10, 12, 10), shadow=(12, 4, 0.4, 2)),
    widget=dict(borders=(14, 14, 14, 14), r=4, fill=BGc(0.95), extra=trim, margins=(16, 16, 16, 16), shadow=(18, 4, 0.4, 4)),
    viewitem=dict(borders=(6, 6, 6, 6), margins=(8, 5, 8, 5),
                  hover=dict(r=3, fill=cls('Text', 0.06), line=hexp(GOLD, 0.5)),
                  focus=dict(r=3, line=hexp(GOLD, 0.7)),
                  selected=dict(r=3, fill=cls('Highlight', 0.28), line=hexp(GOLD)),
                  **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.36), line=hexp(GOLD_HI))}),
    task_pad=(3, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=(8, 8, 8, 8), r=3, fill=hexp((0, 0, 0), 0.25), extra=slot(GOLD_LO)),
        'focus': dict(borders=(8, 8, 8, 8), r=3, fill=hexp((0, 0, 0), 0.25), extra=slot(GOLD_HI, (255, 214, 90))),
        'hover': dict(borders=(8, 8, 8, 8), r=3, fill=hexp((255, 240, 200), 0.10), extra=slot(GOLD)),
        'attention': dict(borders=(8, 8, 8, 8), r=3, fill=hexp((0, 0, 0), 0.25), extra=slot(GOLD, (255, 70, 40))),
        'minimized': dict(borders=(8, 8, 8, 8), r=3, fill=hexp((0, 0, 0), 0.12), extra=slot(mix(GOLD_LO, (90, 90, 90), 0.5))),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Highmoor'
STYLE_SVGS = style_pack(DT, 'Highmoor', 'Highmoor', 'Gold-trimmed frames and action-bar slots. Follows your colour scheme.', stylemap(STONE), look)

# ------------------------------------------------------------------ aurorae
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=18, PR=18, PT=12, PB=24, TT=36, BORD=6, TLW=18 + 20, TRW=18 + 20, BH=24 + 6 + 6, rtop=6,
             shadow=(18, P['shadow'], P['shadow'] * 0.6, 4, (0, 0, 0)))
    def title_fill(active, by0, TT, P=P):
        d_, p_ = grad(0, by0, 0, by0 + TT, [(0, P['t_top'] if active else mix(P['t_top'], P['win'], 0.5), 1), (1, P['t_bot'] if active else mix(P['t_bot'], P['win'], 0.5), 1)])
        return ([d_], p_)
    def extras(n, active, bx0, by0, bw, bh, P=P):
        if n.startswith('max-'):
            return [rect(bx0, by0 + bh - 2, bw, 1, hexp(GOLD)), rect(bx0, by0 + bh - 1, bw, 1, hexp(GOLD_LO))] if n[4:].startswith('top') else []
        gold = GOLD if active else mix(GOLD, P['win'], 0.5); hi = GOLD_HI if active else mix(GOLD_HI, P['win'], 0.5); lo = GOLD_LO
        out = inner_line(n, bx0, by0, bw, bh, 6, 0, hexp(RIM, 0.9))
        out += inner_line(n, bx0, by0, bw, bh, 6, 1, hexp(hi)); out += inner_line(n, bx0, by0, bw, bh, 6, 2, hexp(gold))
        out += inner_line(n, bx0, by0, bw, bh, 6, 3, hexp(lo))
        if n in ('topleft', 'top', 'topright'):
            ix0 = bx0 + (6 if n == 'topleft' else 0); iw = bw - (6 if n == 'topleft' else 0) - (6 if n == 'topright' else 0)
            out += [rect(ix0, by0 + 36 - 3, iw, 1, hexp(lo)), rect(ix0, by0 + 36 - 2, iw, 1, hexp(gold)), rect(ix0, by0 + 36 - 1, iw, 1, hexp(RIM, 0.6))]
        if n in ('topleft', 'topright') and active:
            ox = bx0 + 2 if n == 'topleft' else bx0 + bw - 14
            oy = by0 + 2
            out.append(path(f'M{ox + 6},{oy} L{ox + 12},{oy + 6} L{ox + 6},{oy + 12} L{ox},{oy + 6} Z', hexp(gold)))
            out.append(path(f'M{ox + 6},{oy + 2} L{ox + 10},{oy + 6} L{ox + 6},{oy + 10} L{ox + 2},{oy + 6} Z', hexp(hi)))
            out.append(f'<circle cx="{ox + 6}" cy="{oy + 6}" r="2" style="fill:#8a1a12"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=None, title_fill=title_fill, rtop=6, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter); w(f'{AU}/decoration.svg', s.svg())
    def gem(kind, st, bw, bh, P=P):
        col = {'close': (200, 36, 36), 'maximize': (40, 160, 80), 'restore': (40, 160, 80), 'minimize': (40, 96, 210)}.get(kind, (150, 90, 200))
        if st in ('inactive', 'deactivated'): col = (120, 116, 108)
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        if prs: col = mix(col, (0, 0, 0), 0.3)
        cx, cy = bw / 2, bh / 2
        d1, ring = grad(0, 0, 0, bh, [(0, GOLD_HI, 1), (0.5, GOLD, 1), (1, GOLD_LO, 1)])
        d2, gm = rgrad(cx - 2, cy - 3, 9, [(0, mix(col, (255, 255, 255), 0.6 if hov else 0.45), 1), (0.6, col, 1), (1, mix(col, (0, 0, 0), 0.45), 1)])
        out = [d1, d2]
        if hov: out.append(f'<circle cx="{cx}" cy="{cy}" r="{bw / 2}" style="fill:{hx(mix(col, (255, 255, 255), 0.3))};fill-opacity:0.35"/>')
        out += [f'<circle cx="{cx}" cy="{cy}" r="9.5" style="fill:{hx(RIM)}"/>', f'<circle cx="{cx}" cy="{cy}" r="8.5" style="fill:url(#{ring.val})"/>',
                f'<circle cx="{cx}" cy="{cy}" r="6" style="fill:url(#{gm.val})"/>',
                f'<ellipse cx="{cx - 1.8}" cy="{cy - 2.4}" rx="2.2" ry="1.3" style="fill:#ffffff;fill-opacity:0.7"/>']
        if st == 'deactivated': out.append(f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:#000000;fill-opacity:0.35"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, gem, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['title'], P['muted'], 'Center', shadow=(0, 0, 0, 180) if P is STONE else None),
               rc_layout(g, (6, 6), (12, 12), 24, 24, 24, 4, (12, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'Gold-trimmed frame with gem buttons')

# ------------------------------------------------------------------ wallpaper: map parchment / torch-lit stone
import cv2
def wall(P):
    light = P is PARCH
    def make(W, H):
        s_ = H / 1440; rng = np.random.default_rng(42)
        base = np.array((222, 202, 160) if light else (34, 30, 26), np.float32)
        n = cv2.resize(rng.random((H // 8, W // 8)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
        n2 = cv2.resize(rng.random((H // 64, W // 64)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
        img = base * (0.86 + 0.10 * n[..., None] + 0.08 * n2[..., None])
        # map contours (generic terrain lines)
        yy, xx = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32)
        f = np.sin(xx / 90 + np.sin(yy / 140) * 2) + np.cos(yy / 70 + np.sin(xx / 160) * 2) + 0.5 * np.sin((xx + yy) / 50)
        cont = (np.abs((f * 3) % 1 - 0.5) < 0.035).astype(np.float32)
        cont = cv2.resize(cont, (W, H))
        ink = np.array((120, 84, 40) if light else (200, 160, 80), np.float32)
        img = img * (1 - cont[..., None] * 0.25) + ink * cont[..., None] * 0.25
        # vignette + torch glow
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
        v = np.hypot((X - W * 0.5) / W, (Y - H * 0.5) / H)
        img *= (1 - np.clip(v - 0.25, 0, 1)[..., None] * (0.7 if light else 1.1))
        if not light:
            gl = np.exp(-((X - 0.72 * W) ** 2 + (Y - 0.35 * H) ** 2) / (2 * (380 * s_) ** 2))
            img += gl[..., None] * np.array((150, 90, 30), np.float32) * 0.6
        # compass rose (generic): circle + 4-point star in gold
        pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        from PIL import ImageDraw
        d = ImageDraw.Draw(pil)
        cx, cy, R = int(0.78 * W), int(0.68 * H), int(150 * s_)
        gc = (150, 110, 50) if light else (190, 150, 70)
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=gc, width=max(2, int(3 * s_)))
        d.ellipse((cx - R * 0.8, cy - R * 0.8, cx + R * 0.8, cy + R * 0.8), outline=gc, width=max(1, int(1.5 * s_)))
        for a in range(4):
            ang = a * np.pi / 2
            tip = (cx + np.cos(ang) * R * 1.15, cy + np.sin(ang) * R * 1.15)
            l = (cx + np.cos(ang + np.pi / 2) * R * 0.14, cy + np.sin(ang + np.pi / 2) * R * 0.14)
            r = (cx + np.cos(ang - np.pi / 2) * R * 0.14, cy + np.sin(ang - np.pi / 2) * R * 0.14)
            d.polygon([tip, l, (cx, cy), r], fill=gc)
        return pil
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.highmoor.{P['key']}.desktop", P['name'], 'Gold trim, gems and parchment.', P['id'], 'Highmoor', P['id'], P['icons'],
        splash_qml(hx(P['view']), hx(GOLD), hx(GOLD_HI), 'HIGHMOOR', 'ENTERING THE REALM', 'serif', 'bar', letter=10, weight='Font.Bold', size=46))

install_widget(HERE, PKG, 'org.kde.highmoor.unitframe')
write_env(ROOT, 'Highmoor', 'highmoor', VARIANTS, 'stonehold', 'light=parchment dark=stonehold stone=stonehold',
          lambda P: 'Highmoor', widgets='org.kde.highmoor.unitframe@60,60,460,240')
print('built', ROOT)
