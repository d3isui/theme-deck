"""Sugar Rush — a cereal-box mascot gone punk: fire-engine red, a sky-blue coat studded with spikes, yellow trim,
cereal-loop buttons, squiggles everywhere. Light 'Breakfast' (milk-white, red title bars) and dark 'Midnight Snack'."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, SKY, YEL, INKC, STEEL = (226, 36, 38), (70, 180, 232), (250, 210, 40), (16, 14, 18), (236, 238, 242)
BRK = dict(key='breakfast', label='Breakfast (light)', id='SugarRushBreakfast', name='Sugar Rush Breakfast', plasma='SugarRushBreakfast',
    win=(252, 246, 236), view=(255, 255, 252), surf=(244, 232, 214), header=(250, 232, 222), text=(22, 16, 16), muted=(110, 96, 90),
    accent=RED, selbg=(30, 150, 214), seltext=(255, 255, 255), link=(30, 110, 200), visited=(160, 40, 120), pos=(40, 140, 60),
    neu=(214, 150, 0), neg=(210, 30, 30), hover=(30, 150, 214), comp_bg=(26, 22, 30), comp_text=(255, 244, 230), icons='breeze',
    solid='#e2262a', coat=(140, 208, 240), band=RED)
SNACK = dict(key='snack', label='Midnight Snack (dark)', id='SugarRushSnack', name='Sugar Rush Midnight Snack', plasma='SugarRushSnack',
    win=(26, 22, 30), view=(18, 15, 22), surf=(40, 34, 46), header=(34, 28, 40), text=(255, 244, 230), muted=(170, 150, 150),
    accent=(255, 72, 60), selbg=(60, 190, 250), seltext=(10, 10, 20), link=(100, 200, 255), visited=(255, 150, 200), pos=(110, 210, 110),
    neu=(255, 210, 40), neg=(255, 80, 70), hover=(60, 190, 250), comp_bg=(252, 246, 236), comp_text=(22, 16, 16), icons='breeze-dark',
    solid='#1d1a24', coat=(24, 64, 118), band=(176, 26, 32))
VARIANTS = (BRK, SNACK)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is SNACK:
        ansi = [((44, 38, 52), (116, 104, 120)), ((255, 80, 70), (255, 130, 120)), ((110, 210, 110), (160, 230, 150)), ((255, 210, 40), (255, 230, 120)),
                ((60, 160, 250), (130, 196, 255)), ((240, 110, 200), (250, 160, 226)), ((60, 210, 210), (140, 236, 236)), ((226, 216, 206), (255, 252, 246))]
    else:
        ansi = [((22, 16, 16), (110, 96, 90)), ((200, 24, 30), (226, 60, 60)), ((36, 124, 50), (56, 150, 70)), ((180, 120, 0), (210, 150, 20)),
                ((24, 100, 190), (50, 130, 214)), ((170, 40, 130), (200, 70, 160)), ((0, 120, 140), (0, 150, 166)), ((206, 196, 184), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
def spike(x, base, h, w_=9):
    """a steel cone stud pointing up: lit left face, shaded right face, ink edge"""
    return [f'<path d="M{x:.2f},{base:.2f} L{x + w_ / 2:.2f},{base - h:.2f} L{x + w_ / 2:.2f},{base:.2f} Z" style="fill:{hx(STEEL)}"/>',
            f'<path d="M{x + w_ / 2:.2f},{base - h:.2f} L{x + w_:.2f},{base:.2f} L{x + w_ / 2:.2f},{base:.2f} Z" style="fill:{hx((168, 174, 186))}"/>',
            f'<path d="M{x:.2f},{base:.2f} L{x + w_ / 2:.2f},{base - h:.2f} L{x + w_:.2f},{base:.2f}" style="fill:none;stroke:{hx(INKC)};stroke-width:1.2;stroke-linejoin:round"/>']
SQ = 48
def squiggles(rgb, a):
    """wavy squiggle lines on a 48 px repeat (each wave spans the tile exactly, so tiles join)"""
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        out = []
        for yy in (12, 36):
            d = f'M{x},{y + yy} ' + ' '.join(f'Q{x + 6 + 12 * k},{y + yy + (-5 if k % 2 == 0 else 5)} {x + 12 + 12 * k},{y + yy}' for k in range(4))
            out.append(f'<path d="{d}" style="fill:none;stroke:{hx(rgb)};stroke-opacity:{a};stroke-width:1.6;stroke-linecap:round"/>')
        return out
    return ex
def rivets(r=2.6):
    """one steel rivet in each panel corner: the jacket hardware, kept out of the icons' way (the old row of spikes ran under them)"""
    def ex(n, x, y, w_, h_):
        if n not in ('topleft', 'topright', 'bottomleft', 'bottomright'): return []
        cx = x + (9 if n.endswith('left') else w_ - 9); cy = y + (9 if n.startswith('top') else h_ - 5)
        return [f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r + 0.9:.2f}" style="fill:{hx(INKC)}"/>',
                f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" style="fill:{hx(STEEL)}"/>',
                f'<circle cx="{cx - r * 0.35:.2f}" cy="{cy - r * 0.35:.2f}" r="{r * 0.38:.2f}" style="fill:#ffffff;fill-opacity:0.85"/>']
    return ex
def studs(base_off=12, h=8, pieces=('top',)):
    def ex(n, x, y, w_, h_):
        if n not in pieces: return []
        return spike(x + 3.5, y + base_off, h)
    return ex

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is SNACK
    INK = hexp(INKC if not dark else (4, 4, 6))
    SQG = squiggles(RED, 0.12 if not dark else 0.22)
    card = lambda r, m: dict(borders=(18, 18, 18, 18), C=SQ, tile_center=True, r=r, fill=cls('Background', 0.98), line=INK, lw=3, margins=m,
                             extra=SQG, shadow=(16, r, 0.5 if dark else 0.22, 4, (40, 10, 10)))
    return dict(
        dialog=card(14, (20, 20, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 4), r=(14, 14, 0, 0), fill=hexp(P['band']), line=INK, lw=3, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, INK)] if n.startswith('bottom') else [], margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 4, 16, 16), r=(0, 0, 14, 14), fill=cls('Background', 0.97), line=INK, lw=3, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, INK)] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(16, 16, 16, 10), C=16, r=10, fill=hexp(P['coat'], 0.97), line=INK, lw=3, margins=(14, 4, 14, 4),
                   extra=rivets(), shadow=(14, 10, 0.5 if dark else 0.25, 3, (40, 10, 10))),
        tooltip=dict(borders=(10, 10, 10, 10), r=8, fill=cls('Background', 0.98), line=INK, lw=2.5, margins=(12, 7, 12, 7)),
        widget=card(16, (22, 22, 22, 22)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=6, fill=cls('Highlight', 0.16)), focus=dict(r=6, line=cls('Highlight'), lw=2),
                      selected=dict(r=6, fill=cls('Highlight', 0.4)), **{'selected+hover': dict(r=6, fill=cls('Highlight', 0.5))}),
        task_pad=(6, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 12, 10)),
            'focus': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp(YEL, 0.55), line=INK, lw=2, extra=pill_extra(side, hexp(RED), 3, 4)),
            'hover': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp(YEL, 0.3)),
            'attention': dict(borders=task_borders(side, 12, 10), r=8, fill=hexp(RED, 0.45), line=INK, lw=2),
            'minimized': dict(borders=task_borders(side, 12, 10), extra=pill_extra(side, INK, 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'A studded sky-blue coat for a bar, red squiggles and ink outlines.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a red band, a cap badge; cereal-loop buttons
def star(cx, cy, r):
    return ' '.join(f'{cx + (r if i % 2 == 0 else r * 0.42) * math.cos(-math.pi / 2 + i * math.pi / 5):.2f},{cy + (r if i % 2 == 0 else r * 0.42) * math.sin(-math.pi / 2 + i * math.pi / 5):.2f}' for i in range(10))
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is SNACK
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=3, TLW=24 + 48, TRW=24 + 14, BH=32 + 3 + 12, rtop=12,
             shadow=(24, 0.55 if dark else 0.24, 0.1, 6, (40, 10, 10)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.5
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 3, bw, 3, hexp(INKC, a)))
        if nn == 'topleft':   # a cap badge: a blue disc with a white star
            cx, cy = bx0 + 22, by0 + TT / 2 - 1
            out.append(f'<circle cx="{cx}" cy="{cy}" r="11" style="fill:{hx(SKY)};fill-opacity:{a};stroke:{hx(INKC)};stroke-width:2"/>')
            out.append(f'<polygon points="{star(cx, cy + 0.5, 7.5)}" style="fill:#ffffff;fill-opacity:{a};stroke:{hx(INKC)};stroke-width:1;stroke-linejoin:round"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act: hexp(INKC if act else (90, 86, 90)), rtop=12, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['band'] if active else mix(P['band'], P['win'], 0.55))))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.4 if st.startswith('deactivated') else 1
        col = {'close': (255, 120, 170), 'maximize': YEL, 'restore': YEL, 'minimize': (90, 214, 200)}.get(kind, (200, 160, 250))
        if dim: col = mix(col, (200, 200, 200), 0.6)
        r = 9 if (hov or prs) else 8
        out = [f'<circle cx="{cx}" cy="{cy}" r="{r - 2.5}" style="fill:none;stroke:{hx(INKC)};stroke-opacity:{op};stroke-width:{8.2 if (hov or prs) else 7.4}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r - 2.5}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:{5.4 if (hov or prs) else 4.6}"/>']
        if hov or prs:
            G = {'close': f'M{cx-2},{cy-2} L{cx+2},{cy+2} M{cx+2},{cy-2} L{cx-2},{cy+2}', 'maximize': f'M{cx},{cy-2.2} L{cx},{cy+2.2} M{cx-2.2},{cy} L{cx+2.2},{cy}',
                 'restore': f'M{cx-2.2},{cy} L{cx+2.2},{cy}', 'minimize': f'M{cx-2.2},{cy} L{cx+2.2},{cy}'}.get(kind)
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:#ffffff;stroke-width:1.6;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general((255, 255, 255), P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 24, 24, 24, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A red title band with a star cap badge; cereal-loop buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.sugarrush.{P['key']}.desktop", P['name'], 'Punk cereal: red, studded blue and squiggles.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], '#ffffff', hx(YEL), 'SUGAR RUSH', 'pouring the milk', 'Luckiest Guy', 'dots', letter=3, size=64))

install_widget(HERE, PKG, 'org.kde.sugarrush.nutrition')
write_env(ROOT, 'Sugar Rush', 'sugarrush', VARIANTS, 'breakfast', 'light=breakfast dark=snack day=breakfast night=snack',
          lambda P: P['plasma'], widgets='org.kde.sugarrush.nutrition@120,100,400,520',
          extra={'WM_FONT': 'Luckiest Guy,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
