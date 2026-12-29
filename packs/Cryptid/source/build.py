"""Cryptid — a summer in a strange little logging town: towering redwoods and teal pines at dusk, a lit A-frame cabin,
purple mushrooms, chunky slab lettering with an orange extruded edge, and a field journal full of ciphers.
Dark 'Campfire' and light 'Journal'."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
PINE, PINED, REDW, ORNG, SAGE, PARCH, SHROOM, LANT = (40, 96, 92), (22, 60, 60), (186, 82, 52), (232, 112, 32), (200, 210, 180), (238, 228, 198), (176, 80, 146), (250, 220, 120)
CAMP = dict(key='campfire', label='Campfire (dark)', id='CryptidCampfire', name='Cryptid Campfire', plasma='CryptidCampfire',
    win=(20, 30, 36), view=(12, 20, 24), surf=(32, 46, 52), header=(26, 38, 44), text=(238, 232, 214), muted=(160, 170, 156),
    accent=ORNG, selbg=(196, 90, 30), seltext=(255, 255, 255), link=LANT, visited=(210, 160, 200), pos=(140, 200, 120),
    neu=LANT, neg=(240, 90, 70), hover=(196, 90, 30), comp_bg=PARCH, comp_text=(30, 30, 26), icons='breeze-dark',
    solid='#16242a', line=(70, 110, 104))
JOURNAL = dict(key='journal', label='Journal (light)', id='CryptidJournal', name='Cryptid Journal', plasma='CryptidJournal',
    win=PARCH, view=(246, 240, 220), surf=(224, 212, 178), header=(232, 220, 188), text=(40, 32, 24), muted=(110, 94, 72),
    accent=(176, 70, 20), selbg=(176, 70, 20), seltext=(255, 255, 255), link=(30, 90, 86), visited=(120, 50, 110), pos=(40, 110, 50),
    neu=(160, 110, 0), neg=(170, 40, 30), hover=(176, 70, 20), comp_bg=(20, 30, 36), comp_text=(238, 232, 214), icons='breeze',
    solid='#2a5c58', line=(90, 70, 46))
VARIANTS = (CAMP, JOURNAL)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is CAMP:
        ansi = [((44, 60, 66), (116, 130, 132)), ((240, 100, 76), (250, 150, 130)), ((140, 200, 120), (184, 226, 166)), ((250, 210, 110), (252, 232, 170)),
                ((110, 160, 210), (166, 200, 232)), ((200, 120, 180), (226, 172, 214)), ((90, 190, 180), (156, 222, 214)), ((224, 220, 204), (255, 252, 240))]
    else:
        ansi = [((40, 32, 24), (110, 94, 72)), ((170, 40, 30), (196, 70, 50)), ((40, 110, 50), (60, 136, 70)), ((150, 100, 0), (180, 130, 20)),
                ((30, 70, 130), (56, 96, 160)), ((120, 50, 110), (150, 80, 140)), ((20, 100, 96), (40, 126, 120)), ((190, 180, 150), (255, 250, 236))]
    KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

TP = 24
TREES = [(4, 12), (11, 17), (18, 10)]
def pines(x, y, w_, col, a=1.0, s=1.0):
    """a row of pine silhouettes standing on y, three per 24 px"""
    out, k = [], x
    while k < x + w_ - 0.01:
        for dx, h in TREES:
            cx, hh = k + dx, h * s
            if cx + 4 > x + w_: continue
            out.append(path(f'M{cx},{y - hh} L{cx + 3.4 * s},{y - hh * 0.55} L{cx + 2 * s},{y - hh * 0.55} L{cx + 4.6 * s},{y} L{cx - 4.6 * s},{y} L{cx - 2 * s},{y - hh * 0.55} L{cx - 3.4 * s},{y - hh * 0.55} Z', hexp(col, a)))
        k += TP
    return out
def cabin(x, y, s, a=1.0, wall=REDW, roof=PINED):
    """an A-frame cabin with a glowing window"""
    return [path(f'M{x},{y} L{x + 9 * s},{y - 10 * s} L{x + 18 * s},{y} Z', hexp(roof, a)),
            rect(x + 2 * s, y, 14 * s, 6 * s, hexp(wall, a)),
            path(f'M{x + 9 * s},{y - 6.5 * s} L{x + 11.6 * s},{y - 2 * s} L{x + 6.4 * s},{y - 2 * s} Z', hexp(LANT, a)),
            rect(x + 7.5 * s, y + 1.5 * s, 3 * s, 4.5 * s, hexp(PINED, a))]
def mushroom(cx, cy, r, a=1.0):
    return [rect(cx - r * 0.25, cy, r * 0.5, r * 1.1, hexp(PARCH, a)),
            path(f'M{cx - r},{cy + 0.5} Q{cx},{cy - r * 1.4} {cx + r},{cy + 0.5} Z', hexp(SHROOM, a)),
            f'<circle cx="{cx - r * 0.3:.2f}" cy="{cy - r * 0.35:.2f}" r="{r * 0.14:.2f}" style="fill:#ffffff;fill-opacity:{0.8 * a}"/>']

def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
def look_for(P):
    dark = P is CAMP
    L = hexp(P['line'], 1)
    PC = PINE if dark else (90, 130, 110)
    def ex(n, x, y, w_, h_):
        out = []
        if n == 'top': out += pines(x, y + 18, w_, PC, 0.8)
        if n == 'topleft': out += pines(x + 8, y + 18, w_ - 8, PC, 0.8)
        if n == 'topright': out += pines(x, y + 18, w_ - 8, PC, 0.8)
        if n == 'bottomright': out += mushroom(x + w_ - 12, y + h_ - 12, 4.5)
        return out
    box = lambda r, b, m: dict(borders=(b + 2, b, b, b), C=TP, r=r, fill=cls('Background', 0.97), line=L, lw=2, margins=m, extra=ex,
                               shadow=(18, r, 0.6 if dark else 0.26, 5, (10, 20, 20)))
    return dict(
        dialog=box(6, 20, (22, 26, 22, 22)),
        header=dict(header=dict(borders=(16, 18, 16, 3), C=TP, r=(6, 6, 0, 0), fill=cls('Background', 0.96), line=L, lw=2, line_sides='ltr',
                                extra=lambda n, x, y, w_, h_: (ex(n, x, y, w_, h_) if n.startswith('top') else []) + ([rect(x, y + h_ - 3, w_, 3, hexp(ORNG))] if n.startswith('bottom') else []), margins=(18, 22, 18, 14)),
                    footer=dict(borders=(16, 3, 16, 16), r=(0, 0, 6, 6), fill=cls('Background', 0.96), line=L, lw=2, line_sides='lbr',
                                extra=lambda n, x, y, w_, h_: [rect(x, y, w_, 3, hexp(ORNG))] if n.startswith('top') else [], margins=(18, 14, 18, 18))),
        panel=dict(borders=(14, 10, 14, 10), r=4, fill=cls('Background', 0.96), line=L, lw=1.5, margins=(14, 4, 14, 4),
                   extra=lambda n, x, y, w_, h_: [rect(x, y + h_ - 4, w_, 2, hexp(ORNG, 0.7))] if n == 'bottom' else [], shadow=(12, 4, 0.55 if dark else 0.22, 2, (10, 20, 20))),
        tooltip=dict(borders=(10, 10, 10, 10), r=4, fill=cls('Background', 0.97), line=L, lw=1.5, margins=(12, 7, 12, 7)),
        widget=box(6, 22, (26, 30, 26, 24)),
        viewitem=dict(borders=(6, 6, 6, 6), margins=(10, 5, 10, 5),
                      hover=dict(r=3, fill=cls('Highlight', 0.18)), focus=dict(r=3, line=hexp(ORNG), lw=1.5),
                      selected=dict(r=3, fill=cls('Highlight', 0.45)), **{'selected+hover': dict(r=3, fill=cls('Highlight', 0.55))}),
        task_pad=(5, 4),
        tasks=lambda name, side: {   # the focused app glows like the cabin window
            'normal': dict(borders=task_borders(side, 10, 9)),
            'focus': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(LANT, 0.2 if dark else 0.4), extra=pill_extra(side, hexp(ORNG), 3, 0)),
            'hover': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(LANT, 0.1 if dark else 0.22)),
            'attention': dict(borders=task_borders(side, 10, 9), r=4, fill=hexp(SHROOM, 0.45)),
            'minimized': dict(borders=task_borders(side, 10, 9), extra=pill_extra(side, hexp(PINE, 0.8), 2, 0)),
        }[name],
    )
STYLE_SVGS = {}
for P in VARIANTS:
    STYLE_SVGS[P['key']] = style_pack(f"{PKG}/plasma/desktoptheme/{P['plasma']}", P['plasma'], P['name'],
                                      'A treeline across the top, orange rules and a mushroom.', stylemap(P), look_for(P))

for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    dark = P is CAMP
    TT = 38
    g = dict(PL=24, PR=24, PT=16, PB=32, TT=TT, BORD=2, TLW=24 + 50, TRW=24 + 12, BH=32 + 2 + 14, rtop=6,
             shadow=(22, 0.6 if dark else 0.26, 0.08, 6, (10, 20, 20)))
    def extras(n, active, bx0, by0, bw, bh, P=P, dark=dark):
        nn = n[4:] if n.startswith('max-') else n
        a = 1 if active else 0.35
        out = []
        if nn in ('topleft', 'top', 'topright'):
            out += pines(bx0, by0 + TT - 4, bw, PINE if dark else (110, 146, 124), 0.55 * a, 1.2)
            out += [rect(bx0, by0 + TT - 4, bw, 2, hexp(ORNG, a)), rect(bx0, by0 + TT - 2, bw, 2, hexp((120, 50, 14), a))]
        if nn == 'topleft':
            out += cabin(bx0 + 14, by0 + TT - 10, 2.0, a)
        return out
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda act, P=P: hexp(P['line'], 1 if act else 0.4), rtop=6, extras=extras,
                       title_fill=lambda active, by0, TT, P=P: ([], hexp(P['header'] if active else P['win'])))
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def btn(kind, st, bw, bh, P=P, dark=dark):
        cx, cy = bw / 2, bh / 2
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        op = 0.35 if st.startswith('deactivated') else (0.5 if dim else 1)
        # a ranger's badge: a ring with a little pine tree that lights up
        ring = ORNG if (kind == 'close' or hov or prs) else (SAGE if dark else P['line'])
        tree = ORNG if (hov or prs) else (PINE if not dark else SAGE)
        out = [f'<circle cx="{cx}" cy="{cy}" r="8" style="fill:{hx(LANT) if (hov or prs) else "none"};fill-opacity:{0.25 if (hov or prs) else 0};stroke:{hx(ring)};stroke-opacity:{op};stroke-width:1.8"/>',
               path(f'M{cx},{cy - 5} L{cx + 3},{cy - 1} L{cx + 1.6},{cy - 1} L{cx + 4},{cy + 3} L{cx - 4},{cy + 3} L{cx - 1.6},{cy - 1} L{cx - 3},{cy - 1} Z', hexp(tree, op)),
               rect(cx - 0.8, cy + 3, 1.6, 2, hexp(tree, op))]
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, btn, size=(22, 22))
    aurorae_rc(AU, P['id'], rc_general(P['text'], P['muted'], 'Left'), rc_layout(g, (8, 8), (16, 16), 22, 22, 22, 4, (58, 16)))
    aurorae_meta(AU, P['id'], P['name'], 'A lit A-frame cabin and treeline by the title over orange rules; pine badge buttons')

for P in VARIANTS:
    lnf(PKG, f"org.kde.cryptid.{P['key']}.desktop", P['name'], 'Redwoods and teal pines, a lit cabin, mushrooms and orange slab type.', P['id'], P['plasma'], P['id'], P['icons'],
        splash_qml(P['solid'], hx(SAGE), hx(ORNG), 'CRYPTID', 'trust no one in these woods', 'Holtwood One SC', 'bar', letter=4, size=56))

install_widget(HERE, PKG, 'org.kde.cryptid.journal')
write_env(ROOT, 'Cryptid', 'cryptid', VARIANTS, 'campfire', 'dark=campfire light=journal night=campfire day=journal',
          lambda P: P['plasma'], widgets='org.kde.cryptid.journal@120,100,460,460',
          extra={'WM_FONT': 'Holtwood One SC,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
