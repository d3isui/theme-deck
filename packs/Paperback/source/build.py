"""Paperback — a cheap crime-magazine cover from a spinner rack: a red masthead with fat yellow slab capitals in a
black outline, creased and scuffed paper, a ten-cent price in the corner and lurid headlines.
Dark 'Dime' (black and red) and light 'Faded' (sun-bleached newsprint)."""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, YEL, INKC, PAPER = (206, 44, 40), (255, 214, 10), (16, 12, 10), (244, 232, 206)
DIME = dict(key='dime', label='Dime (dark)', id='PaperbackDime', name='Paperback Dime', plasma='PaperbackDime',
    win=(26, 18, 16), view=(16, 11, 10), surf=(42, 30, 26), header=(34, 24, 21), text=(246, 236, 214), muted=(176, 156, 136),
    accent=YEL, selbg=RED, seltext=(255, 255, 255), link=YEL, visited=(230, 160, 140), pos=(150, 210, 100),
    neu=YEL, neg=(255, 90, 70), hover=RED, comp_bg=PAPER, comp_text=INKC, icons='breeze-dark',
    solid='#b3261f', line=(90, 60, 50))
FADED = dict(key='faded', label='Faded (light)', id='PaperbackFaded', name='Paperback Faded', plasma='PaperbackFaded',
    win=PAPER, view=(250, 242, 222), surf=(232, 218, 188), header=(238, 224, 196), text=INKC, muted=(110, 90, 70),
    accent=RED, selbg=RED, seltext=(255, 255, 255), link=(170, 30, 30), visited=(110, 60, 110), pos=(40, 110, 40),
    neu=(170, 110, 0), neg=(180, 30, 26), hover=RED, comp_bg=(26, 18, 16), comp_text=(246, 236, 214), icons='breeze',
    solid='#e8d6ae', line=INKC)
VARIANTS = (DIME, FADED)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is DIME:
        ansi = [((56, 42, 36), (130, 110, 96)), ((246, 80, 66), (255, 140, 126)), ((150, 210, 100), (190, 230, 150)), ((255, 214, 10), (255, 232, 120)),
                ((110, 150, 220), (160, 190, 236)), ((220, 120, 180), (240, 170, 210)), ((100, 200, 190), (160, 226, 218)), ((230, 220, 200), (255, 250, 238))]
    else:
        ansi = [((16, 12, 10), (110, 90, 70)), ((180, 30, 26), (206, 60, 50)), ((40, 110, 40), (60, 136, 60)), ((160, 110, 0), (190, 140, 10)),
                ((30, 60, 140), (56, 90, 170)), ((130, 40, 110), (160, 70, 140)), ((20, 110, 110), (40, 136, 136)), ((196, 180, 150), (255, 250, 238))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

WP = 48
rnd = random.Random(19)
SCUFFS = [(rnd.uniform(2, WP - 10), rnd.uniform(0, 1), rnd.uniform(3, 9), rnd.uniform(0.8, 1.8)) for _ in range(4)]
def wear(dark):
    """scuffs where the cover has rubbed along each edge (period 48 px), and a crease through the centre tile"""
    col = (255, 246, 226) if dark else (255, 255, 250)
    def ex(n, x, y, w_, h_):
        out = []
        if n in ('top', 'bottom'):
            yy = y + (3 if n == 'top' else h_ - 6)
            for px, py, ln, th in SCUFFS: out.append(rect(x + px, yy + py * 2, ln, th, hexp(col, 0.2 if dark else 0.8)))
        elif n in ('left', 'right'):
            xx = x + (3 if n == 'left' else w_ - 6)
            for px, py, ln, th in SCUFFS: out.append(rect(xx + py * 2, y + px, th, ln, hexp(col, 0.2 if dark else 0.8)))
        return out
    return ex
def price(cx, cy, r, a=1.0):
    """a price roundel"""
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(YEL)};fill-opacity:{a};stroke:{hx(INKC)};stroke-opacity:{a};stroke-width:1.5"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.62:.2f}" style="fill:none;stroke:{hx(RED)};stroke-opacity:{a};stroke-width:{r * 0.28:.2f}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is DIME
    L = hexp(INKC if not dark else (8, 5, 4), 1)
    box = lambda r, b, m: dict(borders=(b,) * 4, C=WP, r=r, fill=cls('Background', 0.98), line=L, lw=2, margins=m,
                               extra=chain(wear(dark), lambda n, x, y, w_, h_: [rect(x, y + 2, w_, 6, hexp(RED))] if n == 'top' else ([rect(x + 2, y + 2, w_ - 2, 6, hexp(RED))] if n == 'topleft' else ([rect(x, y + 2, w_ - 2, 6, hexp(RED))] if n == 'topright' else []))),
                               shadow=(14, r, 0.55 if dark else 0.3, 6, (30, 10, 6)))
    return dict(
        dialog=box(1, 18, (20, 22, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(1, 1, 0, 0), fill=hexp(RED), line=L, lw=2, line_sides='ltr', margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 1, 1), fill=cls('Background', 0.97), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(RED))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(12, 10, 12, 10), C=WP, r=0, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 4, 12, 4),
                   extra=wear(dark), shadow=(10, 0, 0.5 if dark else 0.25, 3, (30, 10, 6))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=hexp(YEL), line=hexp(INKC), lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(1, 20, (24, 26, 24, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, fill=cls('Highlight', 0.18)), focus=dict(r=0, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=0, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.6))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app gets a yellow price-sticker slab
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(YEL, 0.9), line=hexp(INKC), lw=1.5),
            'hover': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(YEL, 0.3)),
            'attention': dict(borders=task_borders(side, 10, 9), r=3, fill=hexp(RED, 0.6)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(RED, 0.7), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Red masthead strips, thick ink edges and worn scuffs.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is DIME
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 12, BH=32 + 2 + 12, rtop=1,
             shadow=(20, 0.55 if dark else 0.3, 0.08, 8, (30, 10, 6)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 2.5, bw, 2.5, hexp(INKC, a)))
            if active:   # a few white scuffs in the masthead
                for px, py, ln, th in SCUFFS[:2]:
                    for k in range(0, int(bw), 160): out.append(rect(bx0 + k + px * 2, by0 + 4 + py * 4, ln, th, hexp((255, 246, 226), 0.4)))
        if nn == 'topleft': out += price(bx0 + 22, by0 + TT / 2 - 1, 10, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(INKC, 1 if act else 0.45), rtop=1, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(RED if active else P['header'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # yellow slabs with a black offset shadow, like the masthead letters
        out = [f'<rect x="{cx - 6}" y="{cy - 5}" width="14" height="12" style="fill:{hx(INKC)};fill-opacity:{op}"/>',
               f'<rect x="{cx - 8 + (1 if prs else 0)}" y="{cy - 7 + (1 if prs else 0)}" width="14" height="12" style="fill:{hx(YEL if kind != "close" or not (hov or prs) else PAPER)};fill-opacity:{op};stroke:{hx(INKC)};stroke-opacity:{op};stroke-width:1.5"/>']
        G = {'close': f'M{cx-4},{cy-4} L{cx+2},{cy+2} M{cx+2},{cy-4} L{cx-4},{cy+2}', 'maximize': f'M{cx-1},{cy-4} L{cx-1},{cy+2} M{cx-4},{cy-1} L{cx+2},{cy-1}', 'restore': f'M{cx-4},{cy-1} L{cx+2},{cy-1}', 'minimize': f'M{cx-4},{cy-1} L{cx+2},{cy-1}'}.get(kind)
        if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(RED if kind == "close" else INKC)};stroke-width:2"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(YEL, (240, 200, 180) if dark else (110, 90, 70), 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (40, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A red masthead with a price roundel; yellow slab buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.paperback.{P['key']}.desktop", P['name'], 'Red masthead, fat yellow slab type, creased paper and a dime price.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(YEL), hx(INKC), 'PAPERBACK', 'ten cents, all new stories', 'Alfa Slab One', 'bar', letter=2, size=72))

install_widget(HERE, PKG, 'org.kde.paperback.cover')
write_env(ROOT, 'Paperback', 'paperback', VARIANTS, 'dime', 'dark=dime light=faded red=dime paper=faded',
          lambda P: P['plasma'], widgets='org.kde.paperback.cover@120,100,460,460',
          extra={'WM_FONT': 'Alfa Slab One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
