"""Sorbet — soft neo-brutalism: cream cards with thick outlines and hard, unblurred offset shadows,
pastel chips, a blue-to-peach sky, and a bar of three floating islands. Light 'Cream', dark 'Cocoa'."""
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
PASTEL = dict(peach=(232, 176, 150), blue=(150, 190, 236), tan=(214, 156, 118), deep=(92, 134, 214), pink=(246, 166, 170), grey=(206, 196, 188))
CREAM = dict(key='cream', label='Cream (light)', id='SorbetCream', name='Sorbet Cream',
    win=(246, 238, 228), view=(251, 247, 241), surf=(238, 228, 215), header=(238, 226, 214), text=(38, 32, 28), muted=(126, 114, 104),
    accent=PASTEL['blue'], selbg=PASTEL['blue'], seltext=(24, 24, 28), link=(64, 104, 178), visited=(166, 96, 136), pos=(96, 150, 100),
    neu=(206, 140, 90), neg=(222, 100, 100), hover=PASTEL['blue'], comp_bg=(44, 38, 34), comp_text=(246, 238, 228), icons='breeze',
    ink=(32, 26, 24), shadow=(32, 26, 24), plasma='SorbetCream')
COCOA = dict(key='cocoa', label='Cocoa (dark)', id='SorbetCocoa', name='Sorbet Cocoa',
    win=(46, 40, 37), view=(37, 32, 30), surf=(60, 52, 48), header=(56, 48, 44), text=(246, 236, 226), muted=(178, 162, 150),
    accent=PASTEL['blue'], selbg=PASTEL['blue'], seltext=(24, 24, 28), link=(160, 196, 240), visited=(230, 160, 200), pos=(150, 200, 150),
    neu=(240, 180, 130), neg=(246, 140, 140), hover=PASTEL['blue'], comp_bg=(246, 238, 228), comp_text=(38, 32, 28), icons='breeze-dark',
    ink=(246, 236, 226), shadow=(232, 176, 150), plasma='SorbetCocoa')
VARIANTS = (CREAM, COCOA)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CREAM:
        ansi = [((38, 32, 28), (126, 114, 104)), ((206, 86, 86), (232, 130, 130)), ((86, 140, 92), (120, 170, 120)), ((196, 132, 70), (220, 166, 110)),
                ((70, 112, 196), (120, 160, 226)), ((166, 96, 150), (200, 136, 186)), ((70, 140, 150), (110, 176, 184)), ((200, 190, 180), (252, 248, 242))]
    else:
        ansi = [((60, 52, 48), (130, 118, 108)), ((246, 140, 140), (255, 176, 176)), ((150, 200, 150), (186, 226, 186)), ((240, 190, 130), (250, 214, 170)),
                ((150, 190, 236), (186, 214, 246)), ((226, 160, 206), (240, 196, 226)), ((140, 206, 206), (184, 230, 228)), ((214, 204, 194), (255, 250, 244))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles (one per variant: the shadow colour differs)
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def look_for(P):
    sh = P['shadow']
    card = lambda r, m, off: dict(borders=(r + 2, r + 2, r + 2, r + 2), r=r, fill=cls('Background', 0.99), line=INK(), lw=2, margins=m, hard=(off, r, sh))
    return dict(
        dialog=card(14, (16, 16, 16, 16), 6),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(14, 14, 0, 0), fill=cls('Background', 0.99), line=INK(), lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, INK(0.12))] if n.startswith('bottom') else [],
                                margins=(16, 16, 16, 16)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 14, 14), fill=cls('Background', 0.99), line=INK(), lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, INK(0.12))] if n.startswith('top') else [], margins=(16, 16, 16, 16))),
        panel=card(16, (10, 4, 10, 4), 5),
        tooltip=card(10, (12, 8, 12, 8), 4),
        widget=card(16, (22, 20, 22, 20), 8),
        viewitem=dict(borders=(10, 10, 10, 10), margins=(12, 6, 12, 6),
                      hover=dict(r=10, fill=INK(0.06)), focus=dict(r=10, line=INK(0.5)),
                      selected=dict(r=10, fill=cls('Highlight', 0.45), line=INK(), lw=2),
                      **{'selected+hover': dict(r=10, fill=cls('Highlight', 0.6), line=INK(), lw=2)}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 12, 8)),
            'focus': dict(borders=task_borders(side, 12, 8), r=10, fill=cls('Highlight'), line=INK(), lw=2),
            'hover': dict(borders=task_borders(side, 12, 8), r=10, fill=INK(0.07)),
            'attention': dict(borders=task_borders(side, 12, 8), r=10, fill=cls('NegativeText', 0.6), line=INK(), lw=2),
            'minimized': dict(borders=task_borders(side, 12, 8), extra=pill_extra(side, INK(0.3), 3, 2)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Thick outlines and hard offset shadows on soft colours.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: outlined card, hard shadow, round grey buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    g = dict(PL=6, PR=16, PT=6, PB=16, TT=40, BORD=2, TLW=6 + 16, TRW=16 + 16, BH=16 + 2 + 6, rtop=14,
             hard=(9, P['shadow'], mix(P['shadow'], P['win'], 0.4)))
    def tfill(active, by0, TT, P=P): return ([], hexp(P['header'] if active else P['win']))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['ink'], 1 if a else 0.5), title_fill=tfill, rtop=14,
                       title_rule=lambda a, P=P: hexp(P['ink'], 0.10))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        base = mix(P['muted'], P['win'], 0.45)
        fill = {'close': PASTEL['pink'], 'maximize': PASTEL['blue'], 'restore': PASTEL['blue'], 'minimize': PASTEL['peach']}.get(kind, base) if (hov or prs) else base
        op = 0.4 if st.startswith('deactivated') else (0.6 if dim else 1)
        out = [f'<circle cx="{cx}" cy="{cy}" r="10" style="fill:{hx(fill)};fill-opacity:{op};stroke:{hx(P["ink"])};stroke-width:{1.6 if (hov or prs) else 0};stroke-opacity:{op}"/>']
        G = {'close': f'M{cx-3.4},{cy-3.4} L{cx+3.4},{cy+3.4} M{cx+3.4},{cy-3.4} L{cx-3.4},{cy+3.4}', 'minimize': f'M{cx-3.8},{cy} L{cx+3.8},{cy}',
             'maximize': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+3.5} L{cx-3.5},{cy+3.5} Z',
             'restore': f'M{cx-3.5},{cy-1} L{cx+1},{cy-1} L{cx+1},{cy+3.5} L{cx-3.5},{cy+3.5} Z M{cx-1},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+1}',
             'keepabove': f'M{cx-3},{cy+2} L{cx},{cy-2} L{cx+3},{cy+2}', 'keepbelow': f'M{cx-3},{cy-2} L{cx},{cy+2} L{cx+3},{cy-2}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-3.5},{cy-2} L{cx+3.5},{cy-2}', 'help': f'M{cx},{cy+3} L{cx},{cy+3.5} M{cx},{cy+1} L{cx},{cy-.5} L{cx+2},{cy-2.5} L{cx-1.5},{cy-3.5}'}[kind]
        ink = (24, 24, 28) if (hov or prs) else P['ink']
        out.append(f'<path d="{G}" style="fill:none;stroke:{hx(ink)};stroke-width:2;stroke-linecap:round;stroke-linejoin:round;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['ink'], P['muted'], 'Center'),
               rc_layout(g, (8, 8), (14, 14), 24, 24, 24, 6, (14, 14)))
    aurorae_meta(AU, P['id'], P['name'], 'Outlined card with a hard offset shadow and round pastel buttons')

# ------------------------------------------------------------------ wallpaper: blue-to-peach sky / dusk
import cv2
def wall(P):
    light = P is CREAM
    def make(W, H):
        w4, h4 = W // 4, H // 4
        Y, X = np.mgrid[0:h4, 0:w4].astype(np.float32)
        t = np.clip((X / w4) * 0.75 + (Y / h4) * 0.35, 0, 1)[..., None]
        if light: a, b, c = np.array((168, 186, 214.)), np.array((236, 200, 186.)), np.array((240, 170, 140.))
        else: a, b, c = np.array((34, 38, 70.)), np.array((96, 70, 104.)), np.array((214, 130, 110.))
        img = np.where(t < 0.55, a + (b - a) * (t / 0.55), b + (c - b) * ((t - 0.55) / 0.45))
        glow = np.exp(-(((X - 0.70 * w4) / (0.25 * w4)) ** 2 + ((Y - 0.62 * h4) / (0.35 * h4)) ** 2))[..., None]
        img = img + (np.array((255, 190, 160.)) - img) * glow * (0.35 if light else 0.30)
        img = cv2.resize(img.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
        img += np.random.default_rng(4).normal(0, 2.2, (H, W, 1))
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.sorbet.{P['key']}.desktop", P['name'], 'Thick outlines, hard shadows, soft colours.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['ink']), hx(PASTEL['peach']), 'sorbet', '', 'JetBrains Mono', 'dots', letter=2, weight='Font.Bold', size=48))

install_widget(HERE, PKG, 'org.kde.sorbet.fetch')
write_env(ROOT, 'Sorbet', 'sorbet', VARIANTS, 'cream', 'light=cream dark=cocoa day=cream night=cocoa', lambda P: P['plasma'],
          widgets='org.kde.sorbet.fetch@80,110,520,380',
          extra={'WM_FONT': 'JetBrains Mono,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
