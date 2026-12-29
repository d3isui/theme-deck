"""Clay — warm ivory paper, a clay accent, serif headings, nothing shouting. Light 'Ivory', dark 'Slate'."""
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
CLAY = (217, 119, 87)
IVORY = dict(key='ivory', label='Ivory (light)', id='ClayIvory', name='Clay Ivory',
    win=(240, 238, 230), view=(250, 249, 245), surf=(232, 230, 220), header=(240, 238, 230), text=(20, 20, 19), muted=(115, 113, 106),
    accent=CLAY, selbg=(198, 98, 64), seltext=(255, 255, 255), link=(176, 84, 50), visited=(120, 90, 150), pos=(96, 130, 82),
    neu=(184, 128, 46), neg=(182, 56, 44), hover=CLAY, comp_bg=(38, 38, 36), comp_text=(236, 233, 224), icons='breeze', sha=0.18)
SLATE = dict(key='slate', label='Slate (dark)', id='ClaySlate', name='Clay Slate',
    win=(38, 38, 36), view=(31, 30, 29), surf=(50, 49, 46), header=(38, 38, 36), text=(236, 233, 224), muted=(156, 153, 144),
    accent=CLAY, selbg=(198, 98, 64), seltext=(255, 255, 255), link=(232, 146, 114), visited=(184, 154, 222), pos=(146, 184, 124),
    neu=(226, 174, 104), neg=(234, 106, 90), hover=CLAY, comp_bg=(240, 238, 230), comp_text=(20, 20, 19), icons='breeze-dark', sha=0.50)
VARIANTS = (IVORY, SLATE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is IVORY:
        ansi = [((20, 20, 19), (115, 113, 106)), ((182, 56, 44), (217, 119, 87)), ((96, 130, 82), (126, 160, 106)), ((170, 120, 36), (206, 156, 80)),
                ((58, 96, 156), (96, 134, 196)), ((146, 86, 146), (178, 118, 176)), ((56, 128, 126), (96, 166, 160)), ((200, 196, 186), (250, 249, 245))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])
    else:
        ansi = [((50, 49, 46), (120, 117, 110)), ((234, 106, 90), (244, 150, 130)), ((146, 184, 124), (180, 210, 160)), ((226, 174, 104), (240, 200, 140)),
                ((120, 156, 214), (160, 190, 236)), ((196, 146, 200), (220, 180, 222)), ((110, 184, 178), (150, 210, 204)), ((200, 196, 186), (246, 243, 236))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: soft cards, hairlines, a clay underline
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
HAIR = cls('Text', 0.12)
HL = cls('Highlight')
composer = dict(borders=(18, 18, 18, 18), r=18, fill=cls('ViewBackground', 0.97), line=cls('Text', 0.14), margins=(10, 4, 10, 4),
                shadow=(18, 16, 0.14, 4))
look = dict(
    dialog=dict(borders=(12, 12, 12, 12), r=12, fill=cls('Background', 0.98), line=HAIR, margins=(14, 14, 14, 14), shadow=(24, 12, 0.18, 6)),
    header=dict(header=dict(borders=(12, 12, 12, 2), r=(12, 12, 0, 0), fill=cls('Background', 0.98), line=HAIR, line_sides='ltr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 1, w_, 1, cls('Text', 0.08))] if n.startswith('bottom') else [],
                            margins=(14, 14, 14, 14)),
                footer=dict(borders=(12, 2, 12, 12), r=(0, 0, 12, 12), fill=cls('Background', 0.98), line=HAIR, line_sides='lbr',
                            extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 1, cls('Text', 0.08))] if n.startswith('top') else [],
                            margins=(14, 14, 14, 14))),
    panel=composer,
    tooltip=dict(borders=(8, 8, 8, 8), r=8, fill=cls('Background', 0.98), line=HAIR, margins=(10, 7, 10, 7), shadow=(12, 8, 0.16, 3)),
    widget=dict(borders=(16, 16, 16, 16), r=16, fill=cls('Background', 0.94), line=HAIR, margins=(20, 18, 20, 18), shadow=(20, 16, 0.12, 5)),
    viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 6, 10, 6),
                  hover=dict(r=8, fill=cls('Text', 0.05)), focus=dict(r=8, line=cls('Highlight', 0.5)),
                  selected=dict(r=8, fill=cls('Highlight', 0.14)), **{'selected+hover': dict(r=8, fill=cls('Highlight', 0.20))}),
    task_pad=(6, 3),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 12, 8)),
        'focus': dict(borders=task_borders(side, 12, 8), r=10, fill=cls('Text', 0.06), extra=pill_extra(side, HL, 3, 1)),
        'hover': dict(borders=task_borders(side, 12, 8), r=10, fill=cls('Text', 0.05)),
        'attention': dict(borders=task_borders(side, 12, 8), r=10, fill=cls('NeutralText', 0.12), extra=pill_extra(side, cls('NeutralText'), 3, 1)),
        'minimized': dict(borders=task_borders(side, 12, 8), extra=pill_extra(side, cls('Text', 0.22), 2, 1)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Clay'
STYLE_SVGS = style_pack(DT, 'Clay', 'Clay', 'Soft cards, hairlines and a clay underline. Follows your colour scheme.', stylemap(IVORY), look)

# ------------------------------------------------------------------ aurorae: quiet card, round outline buttons, clay close
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=28, PR=28, PT=18, PB=36, TT=36, BORD=1, TLW=28 + 12, TRW=28 + 12, BH=36 + 1 + 6, rtop=12,
             shadow=(30, P['sha'], P['sha'] * 0.5, 10, (40, 30, 20)))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['text'], 0.16 if a else 0.10), rtop=12,
                       title_rule=lambda a, P=P: hexp(P['text'], 0.07))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st in ('inactive', 'deactivated', 'deactivated-inactive')
        ink = P['muted'] if dim else P['text']
        op = 0.35 if st.startswith('deactivated') else (0.55 if dim else 0.75)
        out = []
        if hov or prs:
            fill = CLAY if kind == 'close' else P['text']
            out.append(f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:{hx(fill)};fill-opacity:{(1 if kind == "close" else 0.10) * (0.85 if prs else 1)}"/>')
            if kind == 'close': ink, op = (255, 255, 255), 1
            else: op = 1
        G = {'close': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy+3.5} M{cx+3.5},{cy-3.5} L{cx-3.5},{cy+3.5}',
             'minimize': f'M{cx-4},{cy+.5} L{cx+4},{cy+.5}',
             'maximize': f'M{cx-3.8},{cy-3.8} L{cx+3.8},{cy-3.8} L{cx+3.8},{cy+3.8} L{cx-3.8},{cy+3.8} Z',
             'restore': f'M{cx-3.8},{cy-1.8} L{cx+1.8},{cy-1.8} L{cx+1.8},{cy+3.8} L{cx-3.8},{cy+3.8} Z M{cx-1.8},{cy-3.8} L{cx+3.8},{cy-3.8} L{cx+3.8},{cy+1.8}',
             'keepabove': f'M{cx-4},{cy+2} L{cx},{cy-2} L{cx+4},{cy+2}', 'keepbelow': f'M{cx-4},{cy-2} L{cx},{cy+2} L{cx+4},{cy-2}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-4},{cy-2} L{cx+4},{cy-2}',
             'help': f'M{cx-2.5},{cy-2.5} C{cx-2.5},{cy-5} {cx+2.5},{cy-5} {cx+2.5},{cy-2.5} C{cx+2.5},{cy-.5} {cx},{cy-.5} {cx},{cy+1.5} M{cx},{cy+3.5} L{cx},{cy+4}'}[kind]
        out.append(f'<path d="{G}" style="fill:none;stroke:{hx(ink)};stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (8, 6), (12, 12), 22, 22, 22, 6, (12, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'A quiet card: hairline edge, round buttons, clay close')

# ------------------------------------------------------------------ wallpaper: paper, a low clay sun, a few soft contour lines
import cv2
def wall(P):
    light = P is IVORY
    def make(W, H):
        s_ = H / 1440
        w4, h4 = W // 4, H // 4
        Y, X = np.mgrid[0:h4, 0:w4].astype(np.float32)
        base = np.array(P['win'], np.float32)
        img = np.zeros((h4, w4, 3), np.float32) + base
        # soft clay glow low on the right
        cx, cy, r = 0.78 * w4, 0.80 * h4, 0.20 * h4
        d = np.hypot(X - cx, Y - cy)
        glow = np.exp(-(d / (r * 1.9)) ** 2)
        img += (np.array(CLAY, np.float32) - base) * glow[..., None] * (0.28 if light else 0.22)
        disk = np.clip((r - d) / 2.0, 0, 1)
        img = img * (1 - disk[..., None] * 0.80) + np.array(CLAY, np.float32) * disk[..., None] * 0.80
        img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
        # contour lines around the sun
        ink = np.array(P['text'], np.float32)
        for k in range(1, 6):
            cv2.circle(img, (int(0.78 * W), int(0.80 * H)), int((0.20 + 0.07 * k) * H), (base * 0.92 + ink * 0.08).tolist(), max(1, int(1.2 * s_)), cv2.LINE_AA)
        img += np.random.default_rng(7).normal(0, 1.6 if light else 1.0, (H, W, 1))
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.clay.{P['key']}.desktop", P['name'], 'Warm paper, a clay accent, serif headings.', P['id'], 'Clay', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['text']), hx(CLAY), 'Clay', '', 'Source Serif 4', 'dots', letter=1, weight='Font.Normal', size=52))

install_widget(HERE, PKG, 'org.kde.clay.greeting')
write_env(ROOT, 'Clay', 'clay', VARIANTS, 'ivory', 'light=ivory dark=slate day=ivory night=slate', lambda P: 'Clay',
          widgets='org.kde.clay.greeting@60,60,440,250')
print('built', ROOT)
