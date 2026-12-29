"""Newborn — a quiet nursery: cream muslin, blush, mint and butter yellow, everything rounded and soft, sewing-button
window buttons, a blanket-stitched bar, and a little one who sleeps while your machine is calm. Light 'Nursery' and
dark 'Night Feed' (dim plum by a warm nightlight)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
BLUSH, MINT, BUTTER, POWDER = (246, 176, 186), (168, 214, 200), (250, 222, 150), (176, 202, 236)
NURSERY = dict(key='nursery', label='Nursery (light)', id='NewbornNursery', name='Newborn Nursery', plasma='NewbornNursery',
    win=(253, 250, 244), view=(255, 255, 252), surf=(246, 240, 230), header=(251, 246, 238), text=(88, 76, 84), muted=(160, 148, 150),
    accent=(232, 150, 164), selbg=MINT, seltext=(52, 48, 52), link=(100, 140, 196), visited=(190, 130, 170), pos=(110, 180, 140),
    neu=(232, 180, 90), neg=(224, 116, 116), hover=(232, 150, 164), comp_bg=(34, 30, 40), comp_text=(236, 224, 214), icons='breeze',
    solid='#faece2', stitch=(232, 150, 164))
NIGHT = dict(key='nightfeed', label='Night Feed (dark)', id='NewbornNightFeed', name='Newborn Night Feed', plasma='NewbornNightFeed',
    win=(36, 31, 42), view=(29, 25, 34), surf=(46, 40, 53), header=(40, 35, 47), text=(236, 224, 214), muted=(160, 146, 150),
    accent=(255, 196, 120), selbg=(255, 196, 120), seltext=(40, 30, 30), link=(170, 190, 240), visited=(230, 170, 210), pos=(150, 210, 170),
    neu=(255, 210, 140), neg=(240, 140, 140), hover=(255, 196, 120), comp_bg=(253, 250, 244), comp_text=(88, 76, 84), icons='breeze-dark',
    solid='#1e1a24', stitch=(255, 196, 120))
VARIANTS = (NURSERY, NIGHT)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is NIGHT:
        ansi = [((54, 48, 62), (130, 120, 136)), ((240, 140, 140), (250, 180, 180)), ((150, 210, 170), (190, 230, 200)), ((255, 210, 140), (255, 228, 180)),
                ((160, 180, 240), (196, 210, 250)), ((220, 160, 210), (236, 196, 230)), ((140, 206, 206), (180, 226, 226)), ((220, 210, 202), (255, 250, 244))]
    else:
        ansi = [((88, 76, 84), (160, 148, 150)), ((210, 100, 110), (232, 140, 150)), ((80, 150, 110), (110, 180, 140)), ((190, 140, 50), (220, 170, 80)),
                ((90, 130, 190), (120, 160, 214)), ((170, 110, 160), (196, 140, 186)), ((80, 150, 150), (110, 180, 180)), ((214, 206, 200), (255, 255, 252))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: soft rounded cards; a blanket-stitched bar
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def blanket(P, inset=6):
    """little scalloped stitches just inside the top and bottom edges (one scallop per 8 px, so tiling lines up)"""
    st = f'style="fill:none;stroke:{hx(P["stitch"])};stroke-opacity:0.75;stroke-width:1.3;stroke-linecap:round"'
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top':
            out += [f'<path d="M{x+k+1},{y+inset} q3,3 6,0" {st}/>' for k in range(0, int(w_), 8)]
        if n == 'bottom':
            out += [f'<path d="M{x+k+1},{y+h_-inset} q3,-3 6,0" {st}/>' for k in range(0, int(w_), 8)]
        if n == 'left':
            out += [f'<path d="M{x+inset},{y+k+1} q3,3 0,6" {st}/>' for k in range(0, int(h_), 8)]
        if n == 'right':
            out += [f'<path d="M{x+w_-inset},{y+k+1} q-3,3 0,6" {st}/>' for k in range(0, int(h_), 8)]
        return out
    return ex
def look_for(P):
    sh = (0, 0, 0) if P is NIGHT else (170, 120, 110)
    soft = lambda r, m, fill=0.98, a=0.14: dict(borders=(r + 2,) * 4, r=r, fill=cls('Background', fill), margins=m, shadow=(22, r, a if P is NURSERY else 0.4, 6, sh))
    return dict(
        dialog=soft(20, (20, 20, 20, 20)),
        header=dict(header=dict(borders=(22, 22, 22, 2), r=(20, 20, 0, 0), fill=cls('Background', 0.98), margins=(20, 20, 20, 14),
                                extra=lambda n, x, y, w_, h_: [rect(x + k, y + h_ - 1.5, 4, 1.5, hexp(P['stitch'], 0.6)) for k in range(0, int(w_), 8)] if n == 'bottom' else []),
                    footer=dict(borders=(22, 2, 22, 22), r=(0, 0, 20, 20), fill=cls('Background', 0.98), margins=(20, 14, 20, 20))),
        panel=dict(borders=(24, 14, 24, 14), r=24, fill=cls('Background', 0.97), margins=(18, 8, 18, 8), extra=blanket(P), shadow=(20, 24, 0.16 if P is NURSERY else 0.4, 5, sh)),
        tooltip=soft(14, (14, 10, 14, 10), 0.99),
        widget=soft(24, (24, 22, 24, 22), 0.95),
        viewitem=dict(borders=(12, 12, 12, 12), margins=(12, 6, 12, 6),
                      hover=dict(r=12, fill=cls('Highlight', 0.18)), focus=dict(r=12, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=12, fill=cls('Highlight', 0.55)), **{'selected+hover': dict(r=12, fill=cls('Highlight', 0.65))}),
        task_pad=(6, 5),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 14, 12)),
            'focus': dict(borders=task_borders(side, 14, 12), r=16, fill=cls('Highlight', 0.45)),
            'hover': dict(borders=task_borders(side, 14, 12), r=16, fill=cls('Highlight', 0.18)),
            'attention': dict(borders=task_borders(side, 14, 12), r=16, fill=cls('NeutralText', 0.45)),
            'minimized': dict(borders=task_borders(side, 14, 12), extra=pill_extra(side, INK(0.25), 3, 4)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Soft rounded cards and a blanket-stitched bar.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a soft card; a cloud or a moon; sewing-button buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    night = P is NIGHT
    TT = 40
    g = dict(PL=26, PR=26, PT=18, PB=36, TT=TT, BORD=1, TLW=26 + 40, TRW=26 + 16, BH=36 + 1 + 16, rtop=16,
             shadow=(28, 0.5 if night else 0.16, 0.25 if night else 0.07, 8, (0, 0, 0) if night else (170, 120, 110)))
    def extras(n, active, bx0, by0, bw, bh, P=P, night=night):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):   # a running stitch under the title
            x0 = bx0 + (16 if nn == 'topleft' and not n.startswith('max-') else 0); x1 = bx0 + bw - (16 if nn == 'topright' and not n.startswith('max-') else 0)
            for k in range(0, int(bw), 8):
                if bx0 + k >= x0 and bx0 + k + 4 <= x1: out.append(rect(bx0 + k, by0 + TT - 3, 4, 1.5, hexp(P['stitch'], 0.55 * a)))
        if nn == 'topleft':
            cx, cy = bx0 + 28, by0 + 20
            if night:   # a crescent moon and a star
                out.append(f'<path d="M{cx+3},{cy-8} A8,8 0 1,0 {cx+3},{cy+8} A13,13 0 0,1 {cx+3},{cy-8} Z" style="fill:{hx((255, 214, 150))};fill-opacity:{a}"/>')
                sx, sy = cx + 11, cy - 6
                pts = ' '.join(f'{sx + (3.2 if i % 2 == 0 else 1.3) * math.cos(math.radians(-90 + i * 36)):.2f},{sy + (3.2 if i % 2 == 0 else 1.3) * math.sin(math.radians(-90 + i * 36)):.2f}' for i in range(10))
                out.append(f'<polygon points="{pts}" style="fill:{hx((255, 214, 150))};fill-opacity:{a}"/>')
            else:       # a little cloud
                for dx, dy, r in ((-7, 2, 5), (0, -2, 7), (7, 2, 5)):
                    out.append(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="{r}" style="fill:{hx(POWDER)};fill-opacity:{0.9*a}"/>')
                out.append(f'<rect x="{cx-12}" y="{cy+1}" width="24" height="6" rx="3" style="fill:{hx(POWDER)};fill-opacity:{0.9*a}"/>')
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=None, rtop=16, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, night=night):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else 1
        col = {'close': BLUSH, 'maximize': MINT, 'restore': MINT, 'minimize': BUTTER}.get(kind, POWDER)
        if night: col = mix(col, P['win'], 0.15)
        if dim: col = mix(col, P['win'], 0.6)
        r = 9 if (hov or prs) else 8
        rim = mix(col, (0, 0, 0), 0.12)
        out = [f'<circle cx="{cx}" cy="{cy+0.6}" r="{r}" style="fill:#000000;fill-opacity:{0.08*op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{op}"/>',
               f'<circle cx="{cx}" cy="{cy}" r="{r-2}" style="fill:none;stroke:{hx(rim)};stroke-opacity:{0.5*op};stroke-width:0.9"/>']
        if (hov or prs) and not dim:
            G = {'close': f'M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
                 'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(mix(col, (40, 30, 40), 0.7))};stroke-width:1.7;stroke-linecap:round"/>')
        else:   # the two thread holes of a sewing button
            for dx in (-2, 2): out.append(f'<circle cx="{cx+dx}" cy="{cy}" r="1.1" style="fill:{hx(rim)};fill-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Center'),
               rc_layout(g, (8, 8), (16, 16), 24, 24, 24, 6, (16, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A soft card with a cloud or a moon; sewing-button buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.newborn.{P['key']}.desktop", P['name'], 'A quiet nursery: soft, rounded, gentle.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(P['text']), hx(P['accent']), 'newborn', 'shh, waking up gently', 'Nunito', 'dots', letter=2, weight='Font.Bold', size=52))

install_widget(HERE, PKG, 'org.kde.newborn.littleone')
write_env(ROOT, 'Newborn', 'newborn', VARIANTS, 'nursery', 'light=nursery dark=nightfeed day=nursery night=nightfeed',
          lambda P: P['plasma'], widgets='org.kde.newborn.littleone@130,100,400,380',
          extra={'WM_FONT': 'Nunito,11,-1,5,700,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
