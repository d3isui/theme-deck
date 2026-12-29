"""Redline — a manga panel on an emergency broadcast: orange-red scanlines, rows of repeating katakana, black ink
dripping down from the top, purple halftone shading and a huge red brush character in a thick black outline.
Dark 'Alarm' and light 'Pageprint'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ORG, ORGD, INK, PURP, PURPD, REDK = (236, 72, 30), (190, 40, 20), (12, 8, 10), (134, 84, 186), (80, 42, 120), (232, 12, 22)
ALARM = dict(key='alarm', label='Alarm (dark)', id='RedlineAlarm', name='Redline Alarm', plasma='RedlineAlarm',
    win=(18, 10, 10), view=(10, 6, 6), surf=(36, 20, 18), header=(28, 14, 12), text=(250, 238, 230), muted=(200, 150, 130),
    accent=ORG, selbg=(170, 40, 20), seltext=(255, 255, 255), link=(250, 150, 100), visited=(200, 160, 240), pos=(150, 210, 120),
    neu=(250, 190, 60), neg=REDK, hover=(170, 40, 20), comp_bg=(244, 236, 226), comp_text=INK, icons='breeze-dark',
    solid='#c23818', line=(90, 40, 30))
PAGE = dict(key='pageprint', label='Pageprint (light)', id='RedlinePageprint', name='Redline Pageprint', plasma='RedlinePageprint',
    win=(246, 240, 232), view=(252, 248, 242), surf=(232, 222, 212), header=(240, 232, 222), text=INK, muted=(110, 84, 76),
    accent=(200, 40, 20), selbg=PURPD, seltext=(255, 255, 255), link=(180, 40, 20), visited=(100, 50, 140), pos=(40, 110, 40),
    neu=(170, 110, 0), neg=REDK, hover=PURPD, comp_bg=(18, 10, 10), comp_text=(250, 238, 230), icons='breeze',
    solid='#ec4a20', line=INK)
VARIANTS = (ALARM, PAGE)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is ALARM:
        ansi = [((60, 40, 36), (130, 110, 104)), ((250, 70, 50), (255, 140, 120)), ((150, 210, 120), (190, 232, 166)), ((250, 190, 60), (252, 220, 150)),
                ((120, 140, 240), (176, 190, 250)), ((170, 110, 220), (206, 170, 240)), ((90, 200, 190), (156, 230, 222)), ((230, 220, 212), (255, 252, 246))]
    else:
        ansi = [((12, 8, 10), (110, 84, 76)), ((200, 30, 20), (226, 66, 50)), ((40, 110, 40), (60, 136, 60)), ((170, 110, 0), (200, 140, 10)),
                ((40, 60, 160), (66, 90, 190)), ((110, 50, 150), (140, 80, 180)), ((10, 110, 120), (30, 136, 146)), ((196, 186, 178), (255, 252, 246))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

DP = 32
DRIPS = [(2, 6, 5), (8, 3, 14), (13, 2, 7), (19, 4, 20), (25, 3, 9), (29, 2, 4)]
def drips(x, y, w_, a=1.0, col=INK):
    """black ink running down from a line: a band with uneven drips, repeating every 32 px"""
    out, k = [rect(x, y, w_, 4, hexp(col, a))], x
    while k < x + w_ - 0.01:
        for dx, ww, hh in DRIPS:
            if k + dx + ww <= x + w_ + 0.01:
                out.append(path(f'M{k + dx},{y + 3} L{k + dx + ww},{y + 3} L{k + dx + ww},{y + 3 + hh - ww / 2} Q{k + dx + ww / 2},{y + 3 + hh + ww / 2} {k + dx},{y + 3 + hh - ww / 2} Z', hexp(col, a)))
        k += DP
    return out
SC = 4
def scan(dark):
    """broadcast scanlines across the middle"""
    col, a = (ORG, 0.07) if dark else (ORG, 0.06)
    def ex(n, x, y, w_, h_):
        if n != 'center': return []
        return [rect(x, y + 2, w_, 1.4, hexp(col, a))]
    return ex
def halftone(x, y, cols, rows, col, a=1.0):
    return [f'<circle cx="{x + c * 4 + (2 if r % 2 else 0)}" cy="{y + r * 4}" r="{1.4 - 0.15 * c:.2f}" style="fill:{hx(col)};fill-opacity:{a}"/>' for r in range(rows) for c in range(cols) if 1.4 - 0.15 * c > 0.2]

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is ALARM
    L = hexp(INK if not dark else (4, 2, 2), 1)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += drips(x, y + 2, w_)
        if n == 'topleft': out += drips(x + 2, y + 2, w_ - 2)
        if n == 'topright': out += drips(x, y + 2, w_ - 2)
        if n == 'bottomright': out += halftone(x + w_ - 22, y + h_ - 16, 5, 3, PURP, 0.9)
        return out
    box = lambda r, b, m: dict(borders=(b,) * 4, C=DP if False else SC * 8, tile_center=True, r=r, fill=cls('Background', 0.98), line=L, lw=2.5, margins=m,
                               extra=chain(scan(dark), ex), shadow=(10, r, 0.6 if dark else 0.3, 6, (60, 10, 0)))
    return dict(
        dialog=box(0, 24, (24, 30, 24, 24)),
        header=dict(header=dict(borders=(16, 24, 16, 3), C=DP, r=0, fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(ORG))] if n.startswith('bottom') else []), margins=(18, 28, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=0, fill=cls('Background', 0.97), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(ORG))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(12, 10, 12, 10), r=0, fill=cls('Background', 0.97), line=L, lw=2, margins=(12, 4, 12, 4),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + 3, w_, 2, hexp(ORG))] if n == 'top' else [], shadow=(8, 0, 0.55 if dark else 0.25, 3, (60, 10, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=0, fill=hexp(ORG), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(0, 26, (28, 32, 28, 26)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=0, fill=cls('Highlight', 0.2)), focus=dict(r=0, line=hexp(ORG), lw=1.5),
                      selected=dict(r=0, fill=cls('Highlight', 0.5)), **{'selected+hover': dict(r=0, fill=cls('Highlight', 0.6))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app is stamped in red brush with an ink outline
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(REDK, 0.3 if dark else 0.2), line=hexp(INK if not dark else ORG), lw=1.5, extra=pill_extra(side, hexp(REDK), 3, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(ORG, 0.15)),
            'attention': dict(borders=task_borders(side, 10, 9), r=0, fill=hexp(PURP, 0.5)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(PURP, 0.8), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Ink dripping from the top edge, scanlines and purple halftone.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is ALARM
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 40, TRW=24 + 12, BH=32 + 2 + 12, rtop=0,
             shadow=(14, 0.65 if dark else 0.3, 0.0, 8, (60, 10, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            if active:
                for k in range(4, TT - 6, 4): out.append(rect(bx0, by0 + k, bw, 1.2, hexp(ORG, 0.12)))
            out += [rect(bx0, by0 + TT - 3, bw, 3, hexp(ORG, a))]
        if nn == 'topleft':   # a red brush seal in a thick black outline
            out += [rect(bx0 + 10, by0 + 6, 24, 24, hexp(INK, a)), rect(bx0 + 13, by0 + 9, 18, 18, hexp(REDK, a)),
                    rect(bx0 + 16, by0 + 12, 12, 2.5, hexp(INK, a)), rect(bx0 + 17, by0 + 17, 10, 2.5, hexp(INK, a)), rect(bx0 + 15, by0 + 22, 14, 2.6, hexp(INK, a))]
            out += halftone(bx0 + 38, by0 + 10, 4, 4, PURP, 0.8 * a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P, dark=dark: hexp(INK if not dark else (4, 2, 2), 1 if act else 0.4), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        col = REDK if kind == 'close' else (ORG if kind in ('maximize', 'restore') else PURP)
        lit = hov or prs
        out = [f'<rect x="{cx - 7}" y="{cy - 7}" width="14" height="14" style="fill:{hx(INK) if not dark else hx((240, 230, 220))};fill-opacity:{op}"/>',
               f'<rect x="{cx - 5}" y="{cy - 5}" width="10" height="10" style="fill:{hx(col)};fill-opacity:{op if lit else 0.7 * op}"/>']
        if lit: out.append(f'<rect x="{cx - 2}" y="{cy - 2}" width="4" height="4" style="fill:{hx(INK)}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (7, 7), (16, 16), 22, 22, 22, 4, (62, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A red brush seal and purple halftone over scanlines; inked square buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.redline.{P['key']}.desktop", P['name'], 'Orange-red scanlines, katakana, black ink drips and a red brush character.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx((250, 240, 230)), hx(INK), 'REDLINE', 'emergency broadcast', 'Potta One', 'bar', letter=6, size=68))

install_widget(HERE, PKG, 'org.kde.redline.broadcast')
write_env(ROOT, 'Redline', 'redline', VARIANTS, 'alarm', 'dark=alarm light=pageprint',
          lambda P: P['plasma'], widgets='org.kde.redline.broadcast@120,100,460,460',
          extra={'WM_FONT': 'Potta One,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
