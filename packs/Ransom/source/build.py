"""Ransom — a stylish heist: red, black and white, jagged shards, gold glints and a note made of cut-out letters.
Dark 'Crimson' (black with red shards) and light 'Card' (white stock, black ink, red slashes)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
RED, GOLD, INKC, WHITE = (230, 0, 24), (240, 200, 90), (12, 10, 10), (255, 255, 255)
CRIM = dict(key='crimson', label='Crimson (dark)', id='RansomCrimson', name='Ransom Crimson', plasma='RansomCrimson',
    win=(16, 13, 13), view=(9, 8, 8), surf=(32, 26, 26), header=(22, 18, 18), text=(255, 255, 255), muted=(172, 152, 152),
    accent=RED, selbg=RED, seltext=WHITE, link=GOLD, visited=(255, 140, 160), pos=(90, 220, 140),
    neu=(255, 200, 60), neg=(255, 60, 60), hover=RED, comp_bg=(248, 246, 244), comp_text=INKC, icons='breeze-dark',
    solid='#0e0c0c', line=WHITE)
CARD = dict(key='card', label='Card (light)', id='RansomCard', name='Ransom Card', plasma='RansomCard',
    win=(248, 246, 244), view=(255, 255, 255), surf=(236, 232, 230), header=(240, 236, 234), text=INKC, muted=(110, 100, 100),
    accent=(214, 0, 20), selbg=(214, 0, 20), seltext=WHITE, link=(160, 110, 10), visited=(140, 30, 60), pos=(30, 130, 70),
    neu=(190, 130, 0), neg=(214, 0, 20), hover=(214, 0, 20), comp_bg=(16, 13, 13), comp_text=WHITE, icons='breeze',
    solid='#d8001c', line=INKC)
VARIANTS = (CRIM, CARD)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CRIM:
        ansi = [((44, 36, 36), (120, 106, 106)), ((255, 60, 70), (255, 120, 126)), ((90, 220, 140), (150, 240, 186)), ((255, 200, 60), (255, 226, 130)),
                ((90, 150, 255), (150, 190, 255)), ((230, 90, 160), (246, 150, 196)), ((60, 210, 210), (140, 236, 236)), ((222, 214, 214), (255, 255, 255))]
    else:
        ansi = [((12, 10, 10), (110, 100, 100)), ((200, 0, 20), (226, 40, 50)), ((20, 120, 60), (40, 150, 80)), ((170, 116, 0), (200, 146, 10)),
                ((20, 70, 170), (50, 100, 200)), ((160, 20, 90), (190, 50, 120)), ((0, 116, 130), (0, 146, 160)), ((190, 184, 184), (255, 255, 255))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ helpers
SP = 16
def shards(yoff, h, paint, pieces=('bottom',)):
    """a jagged band of red shards, one tall and one short tooth per 16 px"""
    def ex(n, x, y, w_, h_):
        if n not in pieces: return []
        base = y + h_ - yoff if n == 'bottom' else y + yoff + h
        return [path(f'M{x},{base} L{x + 4},{base - h} L{x + 8},{base} L{x + 11},{base - h * 0.55} L{x + 16},{base} Z', paint)]
    return ex
def glint(cx, cy, r, paint):
    """a four-point gold glint"""
    k = r * 0.22
    return path(f'M{cx},{cy - r} L{cx + k},{cy - k} L{cx + r},{cy} L{cx + k},{cy + k} L{cx},{cy + r} L{cx - k},{cy + k} L{cx - r},{cy} L{cx - k},{cy - k} Z', paint)
def corner_glints(n, x, y, w_, h_):
    if n == 'topright': return [glint(x + w_ - 9, y + 9, 6, hexp(GOLD))]
    return []
def burst(cx, cy, r, seed=0):
    rr = [1, 0.5, 0.9, 0.45, 1.1, 0.5, 0.85, 0.4, 1.05, 0.55]
    return [(cx + r * rr[(i + seed) % 10] * math.cos(-math.pi / 2 + i * math.pi / 5), cy + r * rr[(i + seed) % 10] * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]

# ------------------------------------------------------------------ plasma styles
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is CRIM
    L = hexp(P['line'])
    box = lambda b, m: dict(borders=(b,) * 4, C=SP, r=(-8, 0, 0, -8), fill=cls('Background', 0.97), line=L, lw=2.5, margins=m,
                            extra=chain(shards(3, 8, hexp(RED)), corner_glints), shadow=(16, 0, 0.55 if dark else 0.25, 4, (60, 0, 0)))
    return dict(
        dialog=box(18, (20, 18, 20, 20)),
        header=dict(header=dict(borders=(16, 16, 16, 3), r=(-8, 0, 0, 0), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='ltr',
                                extra=chain(corner_glints, lambda n, x, y, w_, h_: [rect(x, y + h_ - 3, w_, 3, hexp(RED))] if n.startswith('bottom') else []), margins=(18, 18, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 0, -8), fill=cls('Background', 0.96), line=L, lw=2.5, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(RED))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        # the shards are a low serrated hem now (they were 9 px teeth that bit into the task buttons); content stays above it
        panel=dict(borders=(14, 6, 14, 14), C=SP, r=(-6, 0, 0, -6), fill=cls('Background', 0.97), line=L, lw=2.5, margins=(14, 4, 14, 8),
                   extra=shards(3, 4.5, hexp(RED)), shadow=(12, 0, 0.55 if dark else 0.25, 2, (60, 0, 0))),
        tooltip=dict(borders=(10, 10, 10, 10), r=(-5, 0, 0, -5), fill=cls('Background', 0.98), line=L, lw=2, margins=(12, 7, 12, 7)),
        widget=box(20, (24, 22, 24, 26)),
        viewitem=dict(borders=(8, 8, 8, 8), margins=(10, 5, 10, 5),
                      hover=dict(r=(-4, 0, 0, -4), fill=cls('Highlight', 0.2)), focus=dict(r=(-4, 0, 0, -4), line=cls('Highlight'), lw=2),
                      selected=dict(r=(-4, 0, 0, -4), fill=cls('Highlight', 0.85)), **{'selected+hover': dict(r=(-4, 0, 0, -4), fill=cls('Highlight', 0.95))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=(-7, 0, 0, -7), fill=hexp(RED, 0.85), line=hexp(WHITE if dark else INKC), lw=2),
            'hover': dict(borders=task_borders(side, 10, 9), r=(-7, 0, 0, -7), fill=hexp(RED, 0.3)),
            'attention': dict(borders=task_borders(side, 10, 9), r=(-7, 0, 0, -7), fill=hexp(GOLD, 0.6), line=hexp(GOLD), lw=2),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, cls('Text', 0.4), 2, 3)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'Cut corners, a row of red shards and gold glints.', stylemap(P), look_for(P))

# ------------------------------------------------------------------ aurorae: a red burst and a glint by the title; shard buttons
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is CRIM
    TT = 36
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 48, TRW=24 + 14, BH=32 + 2 + 12, rtop=-10,
             shadow=(24, 0.6 if dark else 0.26, 0.1, 6, (60, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.45
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + TT - 3, bw, 3, hexp(RED, a)))
        if nn == 'topleft':
            pts = burst(bx0 + 24, by0 + TT / 2 - 1, 13)
            out.append(f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" style="fill:{hx(RED)};fill-opacity:{a};stroke:{hx(P["line"])};stroke-opacity:{a};stroke-width:1.5;stroke-linejoin:miter"/>')
            out.append(glint(bx0 + 24, by0 + TT / 2 - 1, 6, hexp(WHITE, a)))
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.35), rtop=-10, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.45 if dim else 1)
        col = RED if kind == 'close' else P['line']
        shape = f'M{cx - 7},{cy - 6} L{cx + 8},{cy - 7} L{cx + 6},{cy + 7} L{cx - 8},{cy + 5} Z'
        G = {'close': f'M{cx-2.6},{cy-2.6} L{cx+2.6},{cy+2.6} M{cx+2.6},{cy-2.6} L{cx-2.6},{cy+2.6}', 'maximize': f'M{cx},{cy-3} L{cx},{cy+3} M{cx-3},{cy} L{cx+3},{cy}',
             'restore': f'M{cx-3},{cy} L{cx+3},{cy}', 'minimize': f'M{cx-3},{cy} L{cx+3},{cy}'}.get(kind)
        if hov or prs:
            out = [f'<path d="{shape}" style="fill:{hx(RED)};stroke:{hx(P["line"])};stroke-width:1.5;stroke-linejoin:miter"/>']
            if G: out.append(f'<path d="{G}" style="fill:none;stroke:#ffffff;stroke-width:2;stroke-linecap:square"/>')
        else:
            out = [f'<path d="{shape}" style="fill:none;stroke:{hx(col)};stroke-opacity:{op};stroke-width:1.8;stroke-linejoin:miter"/>']
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(24, 24))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (6, 6), (16, 16), 24, 24, 24, 4, (52, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A red burst with a glint by the title; shard buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.ransom.{P['key']}.desktop", P['name'], 'Red, black and white shards with gold glints.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], '#ffffff', hx(GOLD), 'RANSOM', 'taking your heart', 'Anton', 'bar', letter=8, size=64))

install_widget(HERE, PKG, 'org.kde.ransom.note')
write_env(ROOT, 'Ransom', 'ransom', VARIANTS, 'crimson', 'dark=crimson light=card night=crimson day=card',
          lambda P: P['plasma'], widgets='org.kde.ransom.note@120,100,460,360',
          extra={'WM_FONT': 'Anton,11,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
