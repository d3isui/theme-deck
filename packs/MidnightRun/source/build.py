"""Midnight Run — after-school space-ship broadcast: bridge HUD, phosphor green, cyan scan lines, orange alerts.
Dark 'Midnight', light 'Daybreak'."""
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
G, C, O = (64, 240, 140), (60, 200, 255), (255, 140, 30)
MIDNIGHT = dict(key='midnight', label='Midnight (dark)', id='MidnightRunNight', name='Midnight Run',
    win=(10, 14, 28), view=(6, 9, 18), surf=(16, 24, 44), header=(12, 18, 34), text=(214, 240, 232), muted=(110, 140, 150),
    accent=G, selbg=(30, 190, 110), seltext=(4, 12, 10), link=C, visited=(170, 150, 255), pos=G, neu=O, neg=(255, 80, 80),
    hover=C, comp_bg=(228, 234, 240), comp_text=(14, 30, 40), icons='breeze-dark', g=G, c=C, o=O, glow=0.30)
DAYBREAK = dict(key='daybreak', label='Daybreak (light)', id='MidnightRunDay', name='Midnight Run Daybreak',
    win=(228, 234, 240), view=(244, 247, 250), surf=(212, 222, 232), header=(220, 228, 236), text=(14, 30, 40), muted=(80, 100, 112),
    accent=(0, 150, 110), selbg=(0, 140, 100), seltext=(255, 255, 255), link=(0, 110, 170), visited=(110, 70, 170), pos=(0, 140, 90),
    neu=(220, 110, 0), neg=(200, 50, 50), hover=(0, 110, 170), comp_bg=(10, 14, 28), comp_text=(214, 240, 232), icons='breeze',
    g=(0, 160, 110), c=(0, 120, 190), o=(230, 110, 0), glow=0.16)
VARIANTS = (DAYBREAK, MIDNIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is MIDNIGHT:
        ansi = [((18, 26, 46), (80, 100, 130)), ((255, 80, 80), (255, 130, 120)), (G, (140, 255, 190)), (O, (255, 190, 110)),
                ((70, 140, 255), (130, 180, 255)), ((190, 120, 255), (220, 170, 255)), (C, (140, 230, 255)), ((180, 210, 204), (240, 255, 250))]
    else:
        ansi = [((14, 30, 40), (80, 100, 112)), ((200, 50, 50), (230, 90, 80)), ((0, 140, 90), (20, 176, 116)), ((200, 110, 0), (232, 146, 40)),
                ((0, 90, 180), (40, 130, 210)), ((130, 70, 180), (160, 110, 210)), ((0, 120, 160), (20, 160, 200)), ((176, 190, 200), (250, 252, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style (follows scheme)
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
HL = cls('Highlight'); BG = lambda a=1.0: cls('Background', a)
def bolts(n, x, y, w_, h_, r=10):
    pos = {'topleft': (x + 4, y + 4), 'topright': (x + w_ - 6, y + 4), 'bottomleft': (x + 4, y + h_ - 6), 'bottomright': (x + w_ - 6, y + h_ - 6)}
    if n in pos:
        px, py = pos[n]
        return [rect(px, py, 2, 2, cls('NeutralText', 0.9))]
    return []
def dbl(r):
    return chain(lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 3, cls('Highlight', 0.22)))
R = 10
def hdr_ex(n, x, y, w_, h_):
    if n.startswith('bottom'):
        out = [rect(x, y + h_ - 1, w_, 1, cls('Highlight', 0.5))]
        if n == 'bottomleft': out.append(rect(x + 3, y, w_ - 3, 2, cls('NeutralText')))
        return out
    return inner_line(n, x, y, w_, h_, R, 3, cls('Highlight', 0.22), 'ltr')
look = dict(
    dialog=dict(borders=(12, 12, 12, 12), r=R, fill=BG(0.96), line=cls('Highlight', 0.75), extra=dbl(R), margins=(14, 14, 14, 14),
                glow=(16, (0, 0, 0, 0), 0.20, (40, 220, 160))),
    header=dict(header=dict(borders=(12, 12, 12, 3), r=(R, R, 0, 0), fill=BG(0.96), line=cls('Highlight', 0.75), line_sides='ltr',
                            extra=hdr_ex, margins=(14, 14, 14, 14)),
                footer=dict(borders=(12, 3, 12, 12), r=(0, 0, R, R), fill=BG(0.96), line=cls('Highlight', 0.75), line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, cls('Highlight', 0.5))] if n.startswith('top') else []),
                ),
    panel=dict(borders=(12, 12, 12, 12), r=R, fill=BG(0.92), line=cls('Highlight', 0.7), extra=chain(dbl(R), bolts), margins=(8, 3, 8, 3),
               glow=(14, (0, 0, 0, 0), 0.18, (40, 220, 160))),
    tooltip=dict(borders=(8, 8, 8, 8), r=6, fill=BG(0.97), line=cls('Highlight', 0.8), margins=(10, 8, 10, 8)),
    widget=dict(borders=(14, 14, 14, 14), r=12, fill=BG(0.88), line=cls('Highlight', 0.6), extra=chain(lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, 12, 3, cls('Highlight', 0.2)), bolts),
                margins=(16, 16, 16, 16), glow=(16, (0, 0, 0, 0), 0.16, (40, 220, 160))),
    viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 6, 10, 6),
                  hover=dict(r=6, fill=cls('Highlight', 0.08), line=cls('Highlight', 0.35)),
                  focus=dict(r=6, line=cls('Highlight', 0.5)),
                  selected=dict(r=6, fill=cls('Highlight', 0.20), line=cls('Highlight', 0.8),
                                extra=lambda n, x, y, w_, h_: [rect(x + 3, y + 3, 3, h_ - 3, cls('NeutralText'))] if n == 'topleft' else
                                      ([rect(x + 3, y, 3, h_, cls('NeutralText'))] if n == 'left' else ([rect(x + 3, y, 3, h_ - 3, cls('NeutralText'))] if n == 'bottomleft' else []))),
                  **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.28), line=cls('Highlight', 0.9))}),
    task_pad=(6, 2),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 16), extra=pill_extra(side, cls('LinkText', 0.75), 3, 1)),
        'focus': dict(borders=task_borders(side, 10), r=6, fill=cls('Highlight', 0.10), extra=pill_extra(side, HL, 4, 4, [(0.22, 3, 3), (0.10, 6, 4), (0.05, 10, 5)])),
        'hover': dict(borders=task_borders(side, 10), r=6, fill=cls('Highlight', 0.08), line=cls('Highlight', 0.4), extra=pill_extra(side, cls('LinkText', 0.75), 3, 1)),
        'attention': dict(borders=task_borders(side, 10), r=6, fill=cls('NeutralText', 0.10), extra=pill_extra(side, cls('NeutralText'), 4, 1, [(0.25, 3, 3), (0.1, 6, 4)])),
        'minimized': dict(borders=task_borders(side, 20), extra=pill_extra(side, cls('Text', 0.25), 3, 1)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/MidnightRun'
STYLE_SVGS = style_pack(DT, 'MidnightRun', 'Midnight Run', 'Bridge HUD: double lines, bolts, glowing capsules. Follows your colour scheme.',
                        stylemap(MIDNIGHT), look, blur=True)

# ------------------------------------------------------------------ aurorae
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=16, PR=16, PT=16, PB=16, TT=34, BORD=3, TLW=16 + 140, TRW=16 + 12, BH=16 + 3 + 6, rtop=10,
             glow=(14, P['glow'], 0.0, P['g']))
    def title_fill(active, by0, TT, P=P):
        d_, p_ = grad(0, by0, 0, by0 + TT, [(0, mix(P['win'], P['g'], 0.10 if active else 0.03), 1), (1, P['win'], 1)])
        return ([d_], p_)
    def extras(n, active, bx0, by0, bw, bh, P=P):
        out = []
        line_c = P['g'] if active else P['muted']
        if n == 'topleft' and active:   # the ticker: segmented capsule
            for k in range(5):
                col = P['o'] if k == 0 else P['g']
                out.append(path(rrect_path(bx0 + 44 + k * 13, by0 + 14, 10, 6, 3, 3, 3, 3), hexp(col, 0.9 - k * 0.14)))
        if n in ('topleft', 'top', 'topright') and not n.startswith('max'):
            out += inner_line(n, bx0, by0, bw, bh, 10, 3, hexp(line_c, 0.25 if active else 0.12), 'ltr')
        if n == 'top' or n == 'topleft' or n == 'topright':
            ix0 = bx0 + (3 if n == 'topleft' else 0); iw = bw - (3 if n == 'topleft' else 0) - (3 if n == 'topright' else 0)
            out.append(rect(ix0, by0 + 33, iw, 1, hexp(P['c'] if active else P['muted'], 0.5 if active else 0.2)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['g'] if a else P['muted'], 0.85 if a else 0.35),
                       title_fill=title_fill, rtop=10, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def cap(kind, st, bw, bh, P=P):
        close = kind == 'close'
        col = P['o'] if close else P['c']
        if st in ('inactive', 'deactivated'): col = P['muted']
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        op = 0.35 if st == 'deactivated' else 1
        body = rrect_path(1, 4, bw - 2, bh - 8, (bh - 8) / 2, (bh - 8) / 2, (bh - 8) / 2, (bh - 8) / 2)
        out = []
        if hov or prs: out.append(f'<path d="{body}" style="fill:{hx(col)};fill-opacity:{0.9 if prs else 0.35}"/>')
        out.append(f'<path d="{body}" style="fill:none;stroke:{hx(col)};stroke-width:1.2;stroke-opacity:{op}"/>')
        cx, cy = bw / 2, bh / 2
        G_ = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'minimize': f'M{cx-4},{cy} L{cx+4},{cy}',
              'maximize': f'M{cx-4},{cy-3} L{cx+4},{cy-3} L{cx+4},{cy+3} L{cx-4},{cy+3} Z', 'restore': f'M{cx-4},{cy-1} L{cx+2},{cy-1} L{cx+2},{cy+3} L{cx-4},{cy+3} Z M{cx-2},{cy-3} L{cx+4},{cy-3} L{cx+4},{cy+1}',
              'keepabove': f'M{cx-3},{cy+2} L{cx},{cy-2} L{cx+3},{cy+2}', 'keepbelow': f'M{cx-3},{cy-2} L{cx},{cy+2} L{cx+3},{cy-2}',
              'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-4},{cy-2} L{cx+4},{cy-2}', 'help': f'M{cx-2},{cy-2} L{cx+2},{cy-2} L{cx+2},{cy} L{cx},{cy} L{cx},{cy+1}'}[kind]
        gc = P['win'] if prs else (hx(col) if not hov else hx(P['text']))
        gc = gc if isinstance(gc, str) else hx(gc)
        out.append(f'<path d="{G_}" style="fill:none;stroke:{gc};stroke-width:1.5;stroke-linecap:round;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, cap, size=(30, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (5, 5), (12, 10), 24, 30, 24, 4, (12, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'Bridge-console frame: double line, ticker, capsule buttons')

# ------------------------------------------------------------------ wallpaper: deep space + planet arc
import cv2
def wall(P):
    night = P is MIDNIGHT
    def make(W, H):
        s_ = H / 1440; rng = np.random.default_rng(99)
        y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        top, bot = (np.array((4, 6, 16)), np.array((10, 24, 46))) if night else (np.array((150, 190, 225)), np.array((236, 242, 248)))
        img = (top + (bot - top) * y) * np.ones((1, W, 1), np.float32)
        # nebula
        neb = np.zeros((H // 4, W // 4, 3), np.float32)
        for _ in range(6):
            cx, cy, r = rng.uniform(0, W // 4), rng.uniform(0, H // 4 * 0.6), rng.uniform(60, 160) * s_
            col = np.array(G if rng.random() < 0.5 else C, np.float32) * (0.25 if night else 0.18)
            cv2.circle(neb, (int(cx), int(cy)), int(r), col.tolist(), -1)
        neb = cv2.resize(cv2.GaussianBlur(neb, (0, 0), 30 * s_), (W, H))
        img = img + neb if night else img - neb * 0.4
        if night:
            st = rng.random((H, W)) < 0.0012
            img[st] = 230
        # planet arc low right with a cyan rim
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        pcx, pcy, pr = 0.78 * W, 1.55 * H, 0.95 * H
        d = np.hypot(xx - pcx, yy - pcy)
        planet = d < pr
        img[planet] = np.array((6, 12, 24) if night else (40, 70, 100), np.float32)
        rim = np.exp(-((d - pr) / (6 * s_)) ** 2)
        img += rim[..., None] * np.array(C, np.float32) * (0.9 if night else 0.7)
        # HUD reticle, faint
        cv2.circle(img, (int(0.30 * W), int(0.42 * H)), int(180 * s_), (np.array(G) * 0.25).tolist(), 1, cv2.LINE_AA)
        cv2.circle(img, (int(0.30 * W), int(0.42 * H)), int(120 * s_), (np.array(G) * 0.15).tolist(), 1, cv2.LINE_AA)
        img[::3] *= 0.97
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.midnightrun.{P['key']}.desktop", P['name'], 'Bridge HUD in green, cyan and orange.', P['id'], 'MidnightRun', P['id'], P['icons'],
        splash_qml(hx(P['view']), hx(P['g']), hx(P['o']), 'MIDNIGHT RUN', 'ENGAGING', 'monospace', 'blocks', letter=10, weight='Font.Bold', size=44))

install_widget(HERE, PKG, 'org.kde.midnightrun.bridge')
write_env(ROOT, 'Midnight Run', 'midnightrun', VARIANTS, 'midnight', 'light=daybreak dark=midnight day=daybreak night=midnight',
          lambda P: 'MidnightRun', widgets='org.kde.midnightrun.bridge@60,60,460,360')
print('built', ROOT)
