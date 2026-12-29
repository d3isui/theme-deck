"""Bullpen — a film poster about a brokerage gone wild: a slab of trading-floor yellow with heavy black capitals,
a navy pinstripe suit, gold confetti and ticker tape in the air, and the numbers only going up.
Dark 'Pinstripe' (the suit) and light 'Bonus' (paper, yellow and gold)."""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
YEL, INKC, GOLD, UP, DOWN = (255, 196, 0), (14, 14, 16), (222, 182, 90), (40, 190, 90), (226, 56, 50)
PIN = dict(key='pinstripe', label='Pinstripe (dark)', id='BullpenPinstripe', name='Bullpen Pinstripe', plasma='BullpenPinstripe',
    win=(22, 26, 38), view=(14, 17, 26), surf=(34, 40, 56), header=(28, 33, 48), text=(236, 238, 244), muted=(150, 156, 176),
    accent=YEL, selbg=YEL, seltext=INKC, link=(250, 210, 90), visited=(200, 170, 230), pos=UP,
    neu=YEL, neg=DOWN, hover=YEL, comp_bg=(250, 248, 240), comp_text=INKC, icons='breeze-dark',
    solid='#1a1f2e', line=(90, 98, 124))
BONUS = dict(key='bonus', label='Bonus (light)', id='BullpenBonus', name='Bullpen Bonus', plasma='BullpenBonus',
    win=(250, 248, 240), view=(255, 255, 252), surf=(240, 236, 222), header=(246, 242, 230), text=INKC, muted=(96, 96, 104),
    accent=(150, 110, 0), selbg=YEL, seltext=INKC, link=(30, 60, 150), visited=(110, 60, 140), pos=(20, 130, 60),
    neu=(170, 120, 0), neg=(190, 36, 30), hover=YEL, comp_bg=(22, 26, 38), comp_text=(236, 238, 244), icons='breeze',
    solid='#ffc400', line=INKC)
VARIANTS = (PIN, BONUS)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is PIN:
        ansi = [((44, 50, 68), (112, 118, 140)), ((236, 80, 70), (250, 140, 126)), ((60, 200, 110), (140, 230, 170)), ((255, 196, 0), (255, 222, 110)),
                ((100, 140, 230), (160, 186, 246)), ((190, 130, 220), (220, 176, 240)), ((70, 190, 200), (140, 220, 226)), ((220, 222, 230), (255, 255, 255))]
    else:
        ansi = [((14, 14, 16), (96, 96, 104)), ((190, 36, 30), (216, 66, 56)), ((20, 130, 60), (40, 156, 80)), ((160, 110, 0), (190, 140, 0)),
                ((30, 60, 150), (56, 90, 186)), ((110, 50, 140), (140, 80, 170)), ((0, 110, 120), (20, 140, 150)), ((190, 186, 176), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

PS = 8
def pinstripes(dark):
    """a chalk pinstripe every 8 px (in the suit) or a faint ledger rule (on paper)"""
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        if dark: return [rect(x + 3.5, y, 1, h_, hexp((200, 206, 230), 0.09))]
        return []
    return ex
CONF = [(4, 4, 7, 3, 28), (16, 10, 5, 2.5, -40), (6, 16, 6, 2.5, 65)]
def confetti(n, x, y, w_, h_, a=1.0):
    """gold and paper slips caught in the corner"""
    if n != 'topright': return []
    out = []
    for i, (px, py, ww, hh, ang) in enumerate(CONF):
        cx, cy = x + w_ - px - ww, y + py
        out.append(f'<rect x="{cx}" y="{cy}" width="{ww}" height="{hh}" transform="rotate({ang} {cx + ww / 2} {cy + hh / 2})" style="fill:{hx(GOLD if i % 2 == 0 else YEL)};fill-opacity:{a}"/>')
    return out

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is PIN
    L = hexp(P['line'], 0.9)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=PS, tile_center=True, r=r, fill=cls('Background', 0.97), line=L, lw=1.2, margins=m,
                               extra=chain(pinstripes(dark), confetti, lambda n, x, y, w_, h_: [rect(x, y, w_, 5, hexp(YEL))] if n == 'top' else ([rect(x + 1.5, y + 1, w_ - 1.5, 4, hexp(YEL))] if n == 'topleft' else ([rect(x, y + 1, w_ - 1.5, 4, hexp(YEL))] if n == 'topright' else []))),
                               shadow=(18, r, 0.5 if dark else 0.22, 5, (10, 12, 30)))
    return dict(
        dialog=box(2, 18, (20, 22, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(2, 2, 0, 0), fill=hexp(YEL), line=hexp(INKC), lw=1.2, line_sides='ltr', margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 2, 2), fill=cls('Background', 0.96), line=L, lw=1.2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 2, hexp(YEL))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(12, 10, 12, 10), C=PS, tile_center=True, r=0, fill=cls('Background', 0.97), line=L, lw=1, margins=(12, 4, 12, 4),
                   extra=pinstripes(dark), shadow=(12, 0, 0.45 if dark else 0.18, 2, (10, 12, 30))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=hexp(YEL), line=hexp(INKC), lw=1.2, margins=(12, 7, 12, 7)),
        widget=box(2, 20, (24, 26, 24, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, fill=cls('Highlight', 0.18)), focus=dict(r=0, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=0, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.6))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is a yellow slab
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(YEL, 0.85), line=hexp(INKC), lw=1),
            'hover': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(YEL, 0.3)),
            'attention': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(UP, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(YEL, 0.6), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'A yellow slab, chalk pinstripes and gold confetti.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is PIN
    TT = 34
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 12, TRW=24 + 40, BH=32 + 1 + 12, rtop=2,
             shadow=(24, 0.55 if dark else 0.24, 0.06, 6, (10, 12, 30)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'): out.append(rect(bx0, by0 + TT - 2, bw, 2, hexp(INKC, 0.9 * a)))
        if nn == 'topright' and active:
            for i, (px, py, ww, hh, ang) in enumerate(CONF + [(26, 6, 6, 2.5, 15), (34, 14, 5, 2, -60)]):
                cx, cy = bx0 + bw - 8 - px - ww, by0 + 4 + py
                out.append(f'<rect x="{cx}" y="{cy}" width="{ww}" height="{hh}" transform="rotate({ang} {cx + ww / 2} {cy + hh / 2})" style="fill:{hx(GOLD if i % 2 else (255, 255, 255))};fill-opacity:0.9"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 0.9 if act else 0.35), rtop=2, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(YEL if active else P['header'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # ticker arrows: minimise is a down tick, maximise an up tick, close a red square
        if kind == 'close':
            out = [f'<rect x="{cx - 6}" y="{cy - 6}" width="12" height="12" style="fill:{hx(DOWN if (hov or prs) else INKC)};fill-opacity:{op}"/>']
            if hov or prs: out.append(f'<path d="M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}" style="stroke:#fff;stroke-width:1.8"/>')
        elif kind in ('maximize', 'restore'):
            out = [f'<path d="M{cx},{cy - 6} L{cx + 7},{cy + 5} L{cx - 7},{cy + 5} Z" style="fill:{hx(UP if (hov or prs) else INKC)};fill-opacity:{op}"/>']
        else:
            out = [f'<path d="M{cx},{cy + 6} L{cx + 7},{cy - 5} L{cx - 7},{cy - 5} Z" style="fill:{hx(DOWN if (hov or prs) else INKC)};fill-opacity:{op}"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    rc = rc_general(INKC, (110, 90, 30) if not dark else (150, 156, 176), 'Left')
    aurorae_rc(AU, P['id'], rc, rc_layout(g, (6, 6), (16, 16), 22, 22, 22, 4, (16, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A yellow title slab with confetti; ticker-arrow buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.bullpen.{P['key']}.desktop", P['name'], 'Yellow slab, heavy black capitals, pinstripes and confetti.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(YEL if P is PIN else INKC), hx(GOLD if P is PIN else (255, 255, 255)), 'BULLPEN', 'the market is open', 'Oswald', 'bar', letter=2, weight='Font.Bold', size=84))

install_widget(HERE, PKG, 'org.kde.bullpen.ticker')
write_env(ROOT, 'Bullpen', 'bullpen', VARIANTS, 'pinstripe', 'dark=pinstripe light=bonus suit=pinstripe yellow=bonus',
          lambda P: P['plasma'], widgets='org.kde.bullpen.ticker@120,100,460,440',
          extra={'WM_FONT': 'Oswald,12,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
