"""Exfil — a sci-fi extraction-shooter poster as a desktop: acid chartreuse and ultramarine, tall condensed type,
registration brackets, barcodes, tiny glyphs and dotted rules. Light 'Acid' (chartreuse stock) and dark 'Ultramarine'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
ACID, ULTRA, INKB = (222, 255, 80), (40, 52, 230), (16, 20, 70)
ACIDV = dict(key='acid', label='Acid (light)', id='ExfilAcid', name='Exfil Acid', plasma='ExfilAcid',
    win=(240, 250, 212), view=(250, 255, 236), surf=(226, 242, 176), header=(232, 250, 168), text=INKB, muted=(80, 90, 132),
    accent=ULTRA, selbg=ULTRA, seltext=(255, 255, 255), link=ULTRA, visited=(150, 40, 160), pos=(20, 140, 70),
    neu=(170, 130, 0), neg=(220, 30, 60), hover=ULTRA, comp_bg=(20, 24, 86), comp_text=(236, 255, 170), icons='breeze',
    solid='#dcff52', line=ULTRA, mark=ULTRA)
ULTRAV = dict(key='ultramarine', label='Ultramarine (dark)', id='ExfilUltramarine', name='Exfil Ultramarine', plasma='ExfilUltramarine',
    win=(20, 24, 86), view=(12, 14, 60), surf=(34, 40, 120), header=(26, 30, 102), text=(236, 255, 170), muted=(150, 170, 204),
    accent=ACID, selbg=ACID, seltext=INKB, link=(140, 220, 255), visited=(230, 160, 255), pos=(120, 240, 160),
    neu=(255, 210, 80), neg=(255, 90, 110), hover=ACID, comp_bg=(240, 250, 212), comp_text=INKB, icons='breeze-dark',
    solid='#2a36e0', line=ACID, mark=ACID)
VARIANTS = (ACIDV, ULTRAV)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is ULTRAV:
        ansi = [((40, 46, 130), (110, 120, 190)), ((255, 90, 110), (255, 140, 156)), ((120, 240, 160), (176, 250, 200)), ((222, 255, 80), (240, 255, 160)),
                ((120, 170, 255), (170, 200, 255)), ((220, 130, 255), (236, 180, 255)), ((80, 230, 240), (160, 244, 250)), ((220, 230, 200), (255, 255, 240))]
    else:
        ansi = [((16, 20, 70), (80, 90, 132)), ((200, 20, 50), (226, 50, 80)), ((20, 130, 60), (40, 160, 80)), ((150, 120, 0), (180, 150, 0)),
                ((40, 52, 230), (80, 92, 240)), ((140, 40, 170), (170, 70, 200)), ((0, 120, 150), (0, 150, 176)), ((190, 200, 170), (255, 255, 250))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers: registration brackets, barcodes, dotted rules
def brackets(paint, arm=8, th=2, inset=3):
    """L-shaped registration marks in all four corners"""
    def ex(n, x, y, w_, h_):
        i = inset
        if n == 'topleft': return [rect(x + i, y + i, arm, th, paint), rect(x + i, y + i, th, arm, paint)]
        if n == 'topright': return [rect(x + w_ - i - arm, y + i, arm, th, paint), rect(x + w_ - i - th, y + i, th, arm, paint)]
        if n == 'bottomleft': return [rect(x + i, y + h_ - i - th, arm, th, paint), rect(x + i, y + h_ - i - arm, th, arm, paint)]
        if n == 'bottomright': return [rect(x + w_ - i - arm, y + h_ - i - th, arm, th, paint), rect(x + w_ - i - th, y + h_ - i - arm, th, arm, paint)]
        return []
    return ex
def dots(paint, yoff, pieces=('bottom',)):
    def ex(n, x, y, w_, h_):
        if n not in pieces: return []
        yy = y + h_ - yoff if n == 'bottom' else y + yoff
        return [rect(x + 3, yy - 1, 2, 2, paint)]
    return ex
BAR = [2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1]
def barcode(x, y, h, paint, n=16):
    out, xx = [], x
    for k in range(n):
        wid = BAR[k % len(BAR)]
        if k % 2 == 0: out.append(rect(xx, y, wid, h, paint))
        xx += wid + (1 if k % 2 else 0.6)
    return out
def plus(cx, cy, r, paint, th=1.6):
    return [rect(cx - r, cy - th / 2, 2 * r, th, paint), rect(cx - th / 2, cy - r, th, 2 * r, paint)]

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is ULTRAV
    M = hexp(P['mark']); T = cls('Text', 0.35)
    tag = lambda n, x, y, w_, h_: (barcode(x + 6, y + 6, 6, M, 8) if n == 'topleft' else plus(x + w_ - 9, y + 9, 4, M) if n == 'topright' else [])
    box = lambda b, m: dict(borders=(b,) * 4, fill=cls('Background', 0.97), line=T, lw=1, margins=m,
                            extra=chain(brackets(M, 10, 2.5, 3), dots(T, 6)), shadow=(14, 0, 0.5 if dark else 0.2, 3, (10, 14, 60)))
    return dict(
        dialog=dict(box(18, (20, 20, 20, 20)), extra=chain(brackets(M, 10, 2.5, 3), dots(T, 6), tag)),
        header=dict(header=dict(borders=(16, 16, 16, 3), fill=cls('Background', 0.96), line=T, lw=1, line_sides='ltr',
                                extra=chain(brackets(M, 10, 2.5, 3), lambda n, x, y, w_, h_: [rect(x, y + h_ - 2, w_, 2, M)] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), fill=cls('Background', 0.96), line=T, lw=1, line_sides='lbr',
                                extra=chain(brackets(M, 10, 2.5, 3), lambda n, x, y, w_, h_: [rect(x, y, w_, 2, M)] if n.startswith('top') else []), margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 8, 14, 8), fill=cls('Background', 0.96), line=T, lw=1, margins=(14, 4, 14, 4),
                   extra=chain(brackets(M, 8, 2.5, 2), dots(T, 4, ('top',))), shadow=(10, 0, 0.45 if dark else 0.18, 2, (10, 14, 60))),
        tooltip=dict(borders=(10, 10, 10, 10), fill=cls('Background', 0.98), line=T, lw=1, margins=(12, 7, 12, 7), extra=brackets(M, 6, 2, 2)),
        widget=dict(box(20, (24, 24, 24, 22)), extra=chain(brackets(M, 12, 2.5, 3), dots(T, 6), tag)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(fill=cls('Highlight', 0.15)), focus=dict(line=cls('Highlight'), lw=1),
                      selected=dict(fill=cls('Highlight', 0.4)), **{'selected+hover': dict(fill=cls('Highlight', 0.5))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), fill=cls('Highlight', 0.18), extra=brackets(M, 6, 2, 1)),
            'hover': dict(borders=task_borders(side, 10, 9), extra=brackets(T, 6, 1.5, 1)),
            'attention': dict(borders=task_borders(side, 10, 9), fill=cls('NeutralText', 0.35), extra=brackets(cls('NeutralText'), 6, 2, 1)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, T, 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Registration brackets, barcodes and dotted rules.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a barcode and a crosshair by the title; ticked square buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is ULTRAV
    TT = 32
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=1, TLW=24 + 52, TRW=24 + 12, BH=32 + 1 + 12, rtop=0,
             shadow=(22, 0.55 if dark else 0.22, 0.1, 5, (10, 14, 60)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        M = hexp(P['mark'], a)
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 2, bw, 2, M))
        if nn == 'topleft':
            out += barcode(bx0 + 8, by0 + 9, TT - 20, M, 14)
            out += plus(bx0 + 44, by0 + TT / 2 - 1, 5, M, 1.8)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['text'], 0.3 if act else 0.15), rtop=0, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        m = P['mark'] if kind != 'close' else P['neg']
        s_, a_ = 7, 3.5
        ticks = (f'M{cx-s_},{cy-s_+a_} L{cx-s_},{cy-s_} L{cx-s_+a_},{cy-s_} M{cx+s_-a_},{cy-s_} L{cx+s_},{cy-s_} L{cx+s_},{cy-s_+a_} '
                 f'M{cx+s_},{cy+s_-a_} L{cx+s_},{cy+s_} L{cx+s_-a_},{cy+s_} M{cx-s_+a_},{cy+s_} L{cx-s_},{cy+s_} L{cx-s_},{cy+s_-a_}')
        G = {'close': f'M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy+2} L{cx+3},{cy+2}'}.get(kind)
        out = []
        if hov or prs: out.append(f'<rect x="{cx-s_}" y="{cy-s_}" width="{2*s_}" height="{2*s_}" style="fill:{hx(m)};fill-opacity:{0.9 if prs else 1}"/>')
        out.append(f'<path d="{ticks}" style="fill:none;stroke:{hx(m)};stroke-opacity:{op};stroke-width:1.8;stroke-linecap:square"/>')
        if G: out.append(f'<path d="{G}" style="fill:none;stroke:{hx(P["win"] if (hov or prs) else m)};stroke-opacity:{1 if (hov or prs) else op};stroke-width:1.6;stroke-linecap:square"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (5, 5), (16, 16), 22, 22, 22, 4, (56, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A barcode and a crosshair by the title; ticked square buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.exfil.{P['key']}.desktop", P['name'], 'Acid chartreuse and ultramarine, brackets and barcodes.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(INKB if P is ACIDV else ACID), hx(ULTRA if P is ACIDV else ACID), 'EXFIL', 'dropping in', 'Teko', 'blocks', letter=12, weight='Font.DemiBold', size=80))

install_widget(HERE, PKG, 'org.kde.exfil.telemetry')
write_env(ROOT, 'Exfil', 'exfil', VARIANTS, 'ultramarine', 'light=acid dark=ultramarine day=acid night=ultramarine',
          lambda P: P['plasma'], widgets='org.kde.exfil.telemetry@120,100,440,420',
          extra={'WM_FONT': 'Teko,12,-1,5,500,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
