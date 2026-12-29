"""Ocean Drive — a hot coastal city after dark: art-deco hotel fronts, neon tubes in flamingo pink and pool cyan, palm
silhouettes, a wanted-level widget. Dark 'Afterhours' (neon on violet) and light 'Daylight' (pastel deco in the sun)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PINK, CYAN, SUN, ORANGE, VIOLET = (255, 64, 160), (64, 224, 255), (255, 206, 90), (255, 110, 64), (140, 60, 200)
AFTER = dict(key='afterhours', label='Afterhours (dark)', id='OceanDriveAfterhours', name='Ocean Drive Afterhours', plasma='OceanDriveAfterhours',
    win=(28, 16, 42), view=(19, 10, 31), surf=(42, 26, 62), header=(32, 18, 48), text=(255, 236, 246), muted=(182, 150, 192),
    accent=PINK, selbg=PINK, seltext=(20, 8, 24), link=CYAN, visited=(255, 150, 220), pos=(80, 240, 180),
    neu=(255, 190, 70), neg=(255, 80, 100), hover=PINK, comp_bg=(253, 246, 242), comp_text=(46, 30, 58), icons='breeze-dark',
    solid='#2c1440')
DAY = dict(key='daylight', label='Daylight (light)', id='OceanDriveDaylight', name='Ocean Drive Daylight', plasma='OceanDriveDaylight',
    win=(253, 246, 242), view=(255, 255, 255), surf=(247, 234, 230), header=(252, 238, 234), text=(46, 30, 58), muted=(130, 110, 130),
    accent=(240, 80, 140), selbg=(0, 168, 170), seltext=(255, 255, 255), link=(0, 130, 150), visited=(200, 60, 140), pos=(0, 160, 110),
    neu=(240, 150, 30), neg=(220, 50, 90), hover=(240, 80, 140), comp_bg=(28, 16, 42), comp_text=(255, 236, 246), icons='breeze',
    solid='#ffd6c4')
VARIANTS = (AFTER, DAY)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is AFTER:
        ansi = [((48, 30, 70), (130, 104, 150)), ((255, 80, 120), (255, 140, 170)), ((80, 240, 180), (150, 250, 210)), ((255, 206, 90), (255, 225, 150)),
                ((120, 130, 255), (170, 180, 255)), ((255, 64, 160), (255, 140, 200)), ((64, 224, 255), (150, 240, 255)), ((230, 214, 230), (255, 255, 255))]
    else:
        ansi = [((46, 30, 58), (130, 110, 130)), ((214, 40, 90), (240, 80, 120)), ((0, 140, 96), (0, 170, 120)), ((200, 120, 0), (230, 150, 30)),
                ((60, 80, 190), (90, 110, 220)), ((200, 40, 130), (230, 80, 160)), ((0, 140, 150), (0, 170, 175)), ((214, 200, 206), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma styles: a neon tube outline / pastel deco speed lines
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def speedlines(n, x, y, w_, h_):
    """three streamline bands along the top: pink, teal, sun yellow"""
    if not n.startswith('top'): return []
    x0 = x + (10 if n == 'topleft' else 0); x1 = x + w_ - (10 if n == 'topright' else 0)
    return [rect(x0, y + 4, x1 - x0, 1.5, hexp((240, 80, 140))), rect(x0, y + 7, x1 - x0, 1.5, hexp((0, 168, 170))), rect(x0, y + 10, x1 - x0, 1.5, hexp((250, 190, 60)))]
def look_for(P):
    neon = P is AFTER
    if neon:
        tube = lambda r, b, m, fill=0.92, a=0.45: dict(borders=(b,) * 4, r=r, fill=cls('Background', fill), line=hexp(PINK), lw=2, margins=m,
                                                         extra=lambda n, x, y, w_, h_: inner_line(n, x, y, w_, h_, r, 4, hexp(CYAN, 0.85)),
                                                         shadow=(18, r, a, 0, PINK))
        panel = tube(18, 20, (14, 6, 14, 6), 0.9, 0.5)
        card = lambda r, m: tube(r, r + 2, m)
        focus_extra = lambda side: pill_extra(side, hexp(PINK), 3, 3, glow=[(0.25, 0, 6), (0.12, 0, 12)])
    else:
        panel = dict(borders=(20, 14, 20, 14), r=18, fill=cls('Background', 0.97), line=INK(0.10), lw=1, margins=(14, 8, 14, 6), extra=speedlines,
                     shadow=(18, 18, 0.18, 4, (200, 90, 120)))
        card = lambda r, m: dict(borders=(r + 2, max(r + 2, 14), r + 2, r + 2), r=r, fill=cls('Background', 0.98), line=INK(0.10), lw=1, margins=m,
                                 extra=speedlines, shadow=(18, r, 0.16, 4, (200, 90, 120)))
        focus_extra = lambda side: pill_extra(side, hexp((0, 168, 170)), 3, 3)
    return dict(
        dialog=card(14, (18, 20, 18, 18)),
        header=dict(header=dict(borders=(16, 16, 16, 2), r=(14, 14, 0, 0), fill=cls('Background', 0.95), line=hexp(PINK) if neon else INK(0.1), lw=2 if neon else 1,
                                line_sides='ltr', margins=(18, 18, 18, 14), extra=None if neon else speedlines),
                    footer=dict(borders=(16, 2, 16, 16), r=(0, 0, 14, 14), fill=cls('Background', 0.95), line=hexp(PINK) if neon else INK(0.1), lw=2 if neon else 1,
                                line_sides='lbr', margins=(18, 14, 18, 18))),
        panel=panel,
        tooltip=dict(borders=(12, 12, 12, 12), r=10, fill=cls('Background', 0.96), line=hexp(PINK) if neon else INK(0.12), lw=1.5 if neon else 1, margins=(12, 8, 12, 8)),
        widget=card(18, (22, 22, 22, 20)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=8, fill=cls('Highlight', 0.15)), focus=dict(r=8, line=cls('Highlight'), lw=1.5),
                      selected=dict(r=8, fill=cls('Highlight', 0.40)), **{'selected+hover': dict(r=8, fill=cls('Highlight', 0.50))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 12, 9)),
            'focus': dict(borders=task_borders(side, 12, 9), r=10, fill=cls('Highlight', 0.16), extra=focus_extra(side)),
            'hover': dict(borders=task_borders(side, 12, 9), r=10, fill=cls('Highlight', 0.12)),
            'attention': dict(borders=task_borders(side, 12, 9), r=10, fill=cls('NeutralText', 0.4)),
            'minimized': dict(borders=task_borders(side, 12, 9), extra=pill_extra(side, INK(0.3), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Neon-tube panels after dark, or pastel deco speed lines in the sun.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a neon or deco title, a little sunset and palm; round buttons
def palm(x, y, s, col, op):
    """a palm silhouette: a curved trunk and five fronds"""
    t = f'M{x},{y} Q{x+2*s},{y-6*s} {x+1*s},{y-12*s}'
    out = [f'<path d="{t}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:{1.4*s};stroke-linecap:round"/>']
    cx, cy = x + 1 * s, y - 12 * s
    for ang, L in ((-160, 6), (-120, 5.5), (-70, 5), (-25, 6), (10, 5.5)):
        a = math.radians(ang)
        ex, ey = cx + math.cos(a) * L * s, cy + math.sin(a) * L * s + 2 * s
        mx, my = cx + math.cos(a) * L * s * 0.5, cy + math.sin(a) * L * s * 0.5 - 1.2 * s
        out.append(f'<path d="M{cx},{cy} Q{mx},{my} {ex},{ey}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:{1.1*s};stroke-linecap:round"/>')
    return out
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    neon = P is AFTER
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2 if neon else 1, TLW=24 + 50, TRW=24 + 14, BH=32 + 2 + 12, rtop=14,
             shadow=(26, 0.45, 0.0, 0, PINK) if neon else (24, 0.18, 0.08, 7, (200, 90, 120)))
    def extras(n, active, bx0, by0, bw, bh, P=P, neon=neon):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.4
        out = []
        if nn in ('topleft', 'top', 'topright'):
            x0 = bx0 + (12 if nn == 'topleft' and not n.startswith('max-') else 0); x1 = bx0 + bw - (12 if nn == 'topright' and not n.startswith('max-') else 0)
            if neon:   # a pink tube under the title, with its glow
                for hh, al in ((7, 0.10), (4, 0.22)):
                    out.append(rect(x0, by0 + TT - 2 - hh / 2, x1 - x0, hh, hexp(PINK, al * a)))
                out.append(rect(x0, by0 + TT - 3, x1 - x0, 2, hexp(PINK, a)))
            else:
                out += [rect(x0, by0 + TT - 6, x1 - x0, 1.5, hexp((240, 80, 140), a)), rect(x0, by0 + TT - 3.5, x1 - x0, 1.5, hexp((0, 168, 170), a))]
        if nn == 'topleft':   # a sunset disc with a palm against it
            cx, cy, r = bx0 + 30, by0 + 21, 11
            if neon:
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(ORANGE)};fill-opacity:{0.9*a}"/>')
                out.append(f'<path d="M{cx-r},{cy} A{r},{r} 0 0,1 {cx+r},{cy} Z" style="fill:{hx(PINK)};fill-opacity:{a}"/>')
                for k in range(3): out.append(rect(cx - r, cy + 2 + k * 3, 2 * r, 1.2, hexp(P['header'], a)))
                out += palm(cx + 2, cy + 10, 1.1, (10, 4, 16), a)
            else:
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx((255, 200, 120))};fill-opacity:{a}"/>')
                out += palm(cx + 2, cy + 10, 1.1, (0, 130, 130), a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=(lambda act: hexp(PINK if act else (90, 50, 110))) if neon else (lambda act, P=P: hexp(P['text'], 0.12 if act else 0.06)),
                       rtop=14, extras=extras, title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, neon=neon):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        col = {'close': PINK, 'maximize': CYAN, 'restore': CYAN, 'minimize': SUN}.get(kind, VIOLET) if neon else \
              {'close': (240, 80, 140), 'maximize': (0, 168, 170), 'restore': (0, 168, 170), 'minimize': (250, 180, 50)}.get(kind, (150, 110, 200))
        G = {'close': f'M{cx-3},{cy-3} L{cx+3},{cy+3} M{cx+3},{cy-3} L{cx-3},{cy+3}', 'maximize': f'M{cx},{cy-3.5} L{cx},{cy+3.5} M{cx-3.5},{cy} L{cx+3.5},{cy}',
             'restore': f'M{cx-3.5},{cy} L{cx+3.5},{cy}', 'minimize': f'M{cx-3.5},{cy} L{cx+3.5},{cy}'}.get(kind)
        out = []
        r = 7.5
        if neon:
            if hov or prs:
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{r+3}" style="fill:{hx(col)};fill-opacity:0.25"/>')
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{hx(col)};fill-opacity:{0.8 if prs else 1}"/>')
                if G: out.append(f'<path d="{G}" style="fill:none;stroke:#1c1028;stroke-width:1.8;stroke-linecap:round"/>')
            else:
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:none;stroke:{hx(col)};stroke-opacity:{0.25*op};stroke-width:5"/>')
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.8"/>')
        else:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r + (1 if hov or prs else 0)}" style="fill:{hx(mix(col, (0, 0, 0), 0.12) if prs else col)};fill-opacity:{op}"/>')
            if (hov or prs) and G: out.append(f'<path d="{G}" style="fill:none;stroke:#ffffff;stroke-width:1.8;stroke-linecap:round"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(26, 26))
    aurorae_rc(AU, P['id'], rc_general((255, 236, 246) if neon else P['text'], P['muted'], 'Left'),
               rc_layout(g, (6, 6), (16, 16), 26, 26, 26, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A neon or pastel deco title with a sunset and a palm; round buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.oceandrive.{P['key']}.desktop", P['name'], 'Neon tubes, pastel deco and palms.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(PINK if P is AFTER else (46, 30, 58)), hx(CYAN if P is AFTER else (0, 168, 170)), 'ocean drive', 'cruising', 'Righteous', 'dots', letter=3, weight='Font.Normal', size=56))

install_widget(HERE, PKG, 'org.kde.oceandrive.heat')
write_env(ROOT, 'Ocean Drive', 'oceandrive', VARIANTS, 'afterhours', 'dark=afterhours light=daylight night=afterhours day=daylight neon=afterhours',
          lambda P: P['plasma'], widgets='org.kde.oceandrive.heat@120,100,420,380',
          extra={'WM_FONT': 'Righteous,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
