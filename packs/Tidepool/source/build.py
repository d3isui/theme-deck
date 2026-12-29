"""Tidepool — warm retro dark with teal and dusty pink (gruvbox-style colours), soft round-cornered windows,
a desktop-style top bar and a dock that hides until you need it. Dark 'Hard', light 'Soft'."""
import sys, os, math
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
HARD = dict(key='hard', label='Hard (dark)', id='TidepoolHard', name='Tidepool Hard',
    win=(29, 32, 33), view=(24, 26, 27), surf=(40, 40, 40), header=(40, 40, 40), text=(235, 219, 178), muted=(146, 131, 116),
    accent=(142, 192, 124), selbg=(104, 157, 106), seltext=(29, 32, 33), link=(131, 165, 152), visited=(211, 134, 155), pos=(184, 187, 38),
    neu=(250, 189, 47), neg=(251, 73, 52), hover=(142, 192, 124), comp_bg=(251, 241, 199), comp_text=(60, 56, 54), icons='breeze-dark',
    teal=(131, 165, 152), aqua=(142, 192, 124), pink=(211, 134, 155), cream=(235, 219, 178), bar=(18, 20, 21), sha=0.45)
SOFT = dict(key='soft', label='Soft (light)', id='TidepoolSoft', name='Tidepool Soft',
    win=(251, 241, 199), view=(249, 245, 215), surf=(235, 219, 178), header=(242, 229, 188), text=(60, 56, 54), muted=(124, 111, 100),
    accent=(66, 123, 88), selbg=(66, 123, 88), seltext=(251, 241, 199), link=(7, 102, 120), visited=(143, 63, 113), pos=(121, 116, 14),
    neu=(181, 118, 20), neg=(157, 0, 6), hover=(66, 123, 88), comp_bg=(29, 32, 33), comp_text=(235, 219, 178), icons='breeze',
    teal=(7, 102, 120), aqua=(66, 123, 88), pink=(143, 63, 113), cream=(60, 56, 54), bar=(235, 219, 178), sha=0.18)
VARIANTS = (SOFT, HARD)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is HARD:
        ansi = [((40, 40, 40), (146, 131, 116)), ((204, 36, 29), (251, 73, 52)), ((152, 151, 26), (184, 187, 38)), ((215, 153, 33), (250, 189, 47)),
                ((69, 133, 136), (131, 165, 152)), ((177, 98, 134), (211, 134, 155)), ((104, 157, 106), (142, 192, 124)), ((168, 153, 132), (235, 219, 178))]
    else:
        ansi = [((60, 56, 54), (124, 111, 100)), ((157, 0, 6), (204, 36, 29)), ((121, 116, 14), (152, 151, 26)), ((181, 118, 20), (215, 153, 33)),
                ((7, 102, 120), (69, 133, 136)), ((143, 63, 113), (177, 98, 134)), ((66, 123, 88), (104, 157, 106)), ((213, 196, 161), (251, 241, 199))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: soft cards, a flat top bar, a rounded dock
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
topbar = dict(borders=(2, 2, 2, 2), r=0, fill=cls('ViewBackground', 0.97), margins=(8, 2, 8, 2))
dock = dict(borders=(20, 20, 20, 20), r=20, fill=cls('Background', 0.90), line=INK(0.10), margins=(10, 4, 10, 4), shadow=(18, 20, 0.30, 4))
look = dict(
    dialog=dict(borders=(12, 12, 12, 12), r=12, fill=cls('Background', 0.98), line=INK(0.10), margins=(14, 14, 14, 14), shadow=(22, 12, 0.30, 6)),
    header=dict(header=dict(borders=(12, 12, 12, 2), r=(12, 12, 0, 0), fill=cls('Background', 0.98), line=INK(0.10), line_sides='ltr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, INK(0.08))] if n.startswith('bottom') else [],
                            margins=(14, 14, 14, 14)),
                footer=dict(borders=(12, 2, 12, 12), r=(0, 0, 12, 12), fill=cls('Background', 0.98), line=INK(0.10), line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, INK(0.08))] if n.startswith('top') else [], margins=(14, 14, 14, 14))),
    panel=dock, panel_by_loc={'north': topbar, '': dock, 'south': dock, 'east': dock, 'west': dock},
    tooltip=dict(borders=(8, 8, 8, 8), r=8, fill=cls('Background', 0.98), line=INK(0.10), margins=(10, 7, 10, 7), shadow=(12, 8, 0.25, 3)),
    widget=dict(borders=(14, 14, 14, 14), r=12, fill=cls('Background', 0.92), line=INK(0.08), margins=(16, 14, 16, 14), shadow=(16, 12, 0.22, 4)),
    viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 6, 10, 6),
                  hover=dict(r=8, fill=INK(0.07)), focus=dict(r=8, line=cls('Highlight', 0.6)),
                  selected=dict(r=8, fill=cls('Highlight', 0.30)), **{'selected+hover': dict(r=8, fill=cls('Highlight', 0.40))}),
    task_pad=(6, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 12, 8), extra=pill_extra(side, INK(0.45), 4, 1)),
        'focus': dict(borders=task_borders(side, 12, 8), r=12, fill=INK(0.10), extra=pill_extra(side, cls('Highlight'), 4, 1)),
        'hover': dict(borders=task_borders(side, 12, 8), r=12, fill=INK(0.08), extra=pill_extra(side, INK(0.45), 4, 1)),
        'attention': dict(borders=task_borders(side, 12, 8), r=12, fill=cls('NeutralText', 0.18), extra=pill_extra(side, cls('NeutralText'), 4, 1)),
        'minimized': dict(borders=task_borders(side, 12, 8), extra=pill_extra(side, INK(0.25), 4, 1)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Tidepool'
STYLE_SVGS = style_pack(DT, 'Tidepool', 'Tidepool', 'Soft cards, a flat top bar and a rounded dock. Follows your colour scheme.', stylemap(HARD), look, blur=True)

# ------------------------------------------------------------------ aurorae: soft round window, round grey buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=26, PR=26, PT=16, PB=34, TT=42, BORD=1, TLW=26 + 14, TRW=26 + 14, BH=34 + 1 + 6, rtop=12,
             shadow=(28, P['sha'], P['sha'] * 0.5, 8, (0, 0, 0)))
    def tfill(active, by0, TT, P=P): return ([], hexp(P['header'] if active else P['win']))
    painter = std_body(P, g, fill=hexp(P['view']), line=lambda a, P=P: hexp(P['text'], 0.12 if a else 0.08), title_fill=tfill, rtop=12)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def rb(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 1)
        bg = 0.30 if prs else (0.20 if hov else 0.10)
        out = [f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(P["text"])};fill-opacity:{bg * op}"/>']
        G = {'close': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy+3.5} M{cx+3.5},{cy-3.5} L{cx-3.5},{cy+3.5}', 'minimize': f'M{cx-4},{cy+3} L{cx+4},{cy+3}',
             'maximize': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+3.5} L{cx-3.5},{cy+3.5} Z',
             'restore': f'M{cx-3.5},{cy-1} L{cx+1},{cy-1} L{cx+1},{cy+3.5} L{cx-3.5},{cy+3.5} Z M{cx-1},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+1}',
             'keepabove': f'M{cx-3},{cy+2} L{cx},{cy-2} L{cx+3},{cy+2}', 'keepbelow': f'M{cx-3},{cy-2} L{cx},{cy+2} L{cx+3},{cy-2}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-3.5},{cy-2} L{cx+3.5},{cy-2}', 'help': f'M{cx},{cy+3} L{cx},{cy+3.5} M{cx},{cy+1} L{cx},{cy-.5} L{cx+2},{cy-2.5} L{cx-1.5},{cy-3.5}'}[kind]
        out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["text"])};stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, rb, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (9, 9), (14, 14), 24, 24, 24, 8, (14, 14)))
    aurorae_meta(AU, P['id'], P['name'], 'A soft round window with round grey buttons')

# ------------------------------------------------------------------ wallpaper: a striped sun, a teal ring and a few flowers
import cv2
def flower(img, c, r, petal, centre, s_):
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2
        cv2.ellipse(img, (int(c[0] + math.cos(a) * r * 0.55), int(c[1] + math.sin(a) * r * 0.55)), (int(r * 0.48), int(r * 0.30)),
                    math.degrees(a), 0, 360, petal, -1, cv2.LINE_AA)
    cv2.circle(img, (int(c[0]), int(c[1])), int(r * 0.22), centre, -1, cv2.LINE_AA)
def wall(P):
    dark = P is HARD
    def make(W, H):
        s_ = H / 1440
        img = np.zeros((H, W, 3), np.uint8) + np.array(P['win'], np.uint8)
        C = lambda c: [int(v) for v in c]
        cx, cy, R = int(0.68 * W), int(0.56 * H), int(0.44 * H)
        cv2.circle(img, (cx, cy), R + int(26 * s_), C(P['teal']), int(18 * s_), cv2.LINE_AA)
        mask = np.zeros((H, W), np.uint8); cv2.circle(mask, (cx, cy), R, 255, -1, cv2.LINE_AA)
        stripes = np.zeros_like(img) + np.array(P['surf'] if dark else (226, 208, 170), np.uint8)
        stripe_c = (120, 96, 96) if dark else (178, 140, 140)
        for y in range(cy - R, cy + R, int(34 * s_)):
            cv2.rectangle(stripes, (cx - R, y), (cx + R, y + int(16 * s_)), stripe_c, -1)
        m = (mask[..., None].astype(np.float32) / 255)
        img = (img * (1 - m) + stripes * m).astype(np.uint8)
        rng = np.random.default_rng(12)
        for i in range(14):
            a = rng.uniform(0, 2 * math.pi); d = R * rng.uniform(0.75, 1.15)
            pc = C([P['pink'], P['cream'], P['aqua']][i % 3]); ce = C(P['neu'])
            flower(img, (cx + math.cos(a) * d, cy + math.sin(a) * d), rng.uniform(28, 64) * s_, pc, ce, s_)
        img = np.clip(img.astype(np.int16) + np.random.default_rng(3).normal(0, 2.5, (H, W, 1)).astype(np.int16), 0, 255).astype(np.uint8)
        return Image.fromarray(img)
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.tidepool.{P['key']}.desktop", P['name'], 'Warm retro colours with teal, a soft desktop.', P['id'], 'Tidepool', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(P['aqua']), 'tidepool', '', 'Cantarell', 'dots', letter=1, weight='Font.Bold', size=48))

install_widget(HERE, PKG, 'org.kde.tidepool.pulse')
write_env(ROOT, 'Tidepool', 'tidepool', VARIANTS, 'hard', 'light=soft dark=hard day=soft night=hard', lambda P: 'Tidepool',
          widgets='org.kde.tidepool.pulse@60,70,560,440',
          extra={'WM_FONT': 'Cantarell,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
