"""Mainframe — the machine room: continuous green-bar printer paper with tractor-feed holes by day,
an amber phosphor terminal by night. Monospace everything. Light 'Greenbar', dark 'Amber'."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'kit'))
from kvec import *
from kcommon import *
from kgen import *
from kshared import *

ROOT = os.environ.get('OUT_ROOT', os.path.join(HERE, '..'))
PKG = f'{ROOT}/share'
MONO = os.path.join(HERE, '..', '..', '..', 'kit', 'fonts', 'plexmono', 'IBMPlexMono-Medium.ttf')
GREENBAR = dict(key='greenbar', label='Greenbar (light)', id='MainframeGreenbar', name='Mainframe Greenbar',
    win=(248, 249, 242), view=(252, 252, 248), surf=(226, 238, 220), header=(232, 242, 226), text=(30, 34, 30), muted=(110, 118, 108),
    accent=(46, 124, 70), selbg=(46, 124, 70), seltext=(255, 255, 255), link=(30, 90, 150), visited=(110, 70, 140), pos=(46, 124, 70),
    neu=(168, 118, 18), neg=(178, 40, 30), hover=(46, 124, 70), comp_bg=(14, 10, 4), comp_text=(255, 176, 0), icons='breeze',
    band=(214, 236, 208), ink=(30, 34, 30), hole=(196, 200, 190), sha=0.20)
AMBER = dict(key='amber', label='Amber (dark)', id='MainframeAmber', name='Mainframe Amber',
    win=(16, 11, 4), view=(10, 7, 2), surf=(34, 24, 8), header=(22, 15, 5), text=(255, 176, 0), muted=(176, 112, 22),
    accent=(255, 176, 0), selbg=(255, 176, 0), seltext=(16, 11, 4), link=(255, 208, 100), visited=(255, 150, 90), pos=(214, 222, 96),
    neu=(255, 140, 0), neg=(255, 92, 44), hover=(255, 208, 100), comp_bg=(248, 249, 242), comp_text=(30, 34, 30), icons='breeze-dark',
    band=(30, 21, 6), ink=(255, 176, 0), hole=(6, 4, 1), sha=0.55)
VARIANTS = (GREENBAR, AMBER)

KON = {}
for P in VARIANTS:
    w(f"{PKG}/color-schemes/{P['id']}.colors", scheme(P, P['id'], P['name']))
    if P is GREENBAR:
        ansi = [((30, 34, 30), (110, 118, 108)), ((178, 40, 30), (210, 80, 60)), ((46, 124, 70), (70, 156, 96)), ((150, 104, 10), (190, 140, 30)),
                ((30, 90, 150), (64, 126, 186)), ((110, 70, 140), (146, 106, 176)), ((30, 120, 120), (60, 156, 152)), ((190, 196, 184), (252, 252, 248))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])
    else:   # warm, desaturated toward amber so it still reads as one phosphor
        ansi = [((40, 28, 10), (120, 84, 30)), ((255, 92, 44), (255, 140, 96)), ((214, 222, 96), (234, 240, 150)), ((255, 196, 40), (255, 222, 120)),
                ((240, 150, 80), (255, 186, 130)), ((255, 120, 110), (255, 166, 150)), ((230, 200, 120), (250, 226, 170)), ((255, 176, 0), (255, 222, 140))]
        KON[P['id']] = konsole(f"{PKG}/konsole/{P['id']}.colorscheme", P['name'], P['view'], P['text'], ansi, bg_intense=P['surf'], fg_faint=P['muted'])

# ------------------------------------------------------------------ plasma style: perforated edges, inverse-video focus
def stylemap(P):
    return {'Text': hx(P['text']), 'Background': hx(P['win']), 'Highlight': hx(P['selbg']), 'ViewBackground': hx(P['view']),
            'NeutralText': hx(P['neu']), 'NegativeText': hx(P['neg']), 'PositiveText': hx(P['pos']), 'LinkText': hx(P['link'])}
INK = lambda a=1.0: cls('Text', a)
def perf(n, x, y, w_, h_):
    """a perforation: dotted rule 5px in from the left and right edges"""
    out = []
    if n in ('left', 'right'):
        px = x + 5 if n == 'left' else x + w_ - 6
        for k in range(0, int(h_), 4): out.append(rect(px, y + k, 1, 2, INK(0.45)))
    return out
def edge(n, x, y, w_, h_): return inner_line(n, x, y, w_, h_, 0, 0, INK(0.85))
look = dict(
    dialog=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.99), extra=chain(edge, perf), margins=(14, 12, 14, 12)),
    header=dict(header=dict(borders=(10, 10, 10, 3), r=0, fill=cls('PositiveText', 0.12),
                            extra=lambda n, x, y, w_, h_: (edge(n, x, y, w_, h_ + 8) + perf(n, x, y, w_, h_) if not n.startswith('bottom')
                                                           else [rect(x, y + h_ - 1, w_, 1, INK(0.6))]),
                            margins=(14, 12, 14, 12)),
                footer=dict(borders=(10, 3, 10, 10), r=0, fill=cls('Background', 0.99),
                            extra=lambda n, x, y, w_, h_: ([rect(x, y, w_, 1, INK(0.6))] if n.startswith('top') else edge(n, x, y - 8, w_, h_ + 8) + perf(n, x, y, w_, h_)),
                            margins=(14, 12, 14, 12))),
    panel=dict(borders=(4, 4, 4, 4), r=0, fill=cls('Background', 0.99), line=INK(0.7), margins=(4, 2, 4, 2)),
    tooltip=dict(borders=(6, 6, 6, 6), r=0, fill=cls('Background'), line=INK(0.85), margins=(9, 6, 9, 6)),
    widget=dict(borders=(10, 10, 10, 10), r=0, fill=cls('Background', 0.95), extra=chain(edge, perf), margins=(18, 14, 18, 14)),
    viewitem=dict(borders=(4, 4, 4, 4), margins=(8, 4, 8, 4),
                  hover=dict(r=0, fill=INK(0.06)), focus=dict(r=0, line=INK(0.6)),
                  selected=dict(r=0, fill=cls('Highlight', 0.9)), **{'selected+hover': dict(r=0, fill=cls('Highlight'))}),
    task_pad=(4, 2),
    tasks=lambda name, side: {
        'normal': dict(borders=task_borders(side, 8, 6)),
        'focus': dict(borders=task_borders(side, 8, 6), r=0, fill=cls('Highlight', 0.22), extra=pill_extra(side, cls('Highlight'), 2, 0)),
        'hover': dict(borders=task_borders(side, 8, 6), r=0, fill=INK(0.07)),
        'attention': dict(borders=task_borders(side, 8, 6), r=0, fill=cls('NegativeText', 0.22)),
        'minimized': dict(borders=task_borders(side, 8, 6), extra=pill_extra(side, INK(0.25), 1, 0)),
    }[name],
)
DT = f'{PKG}/plasma/desktoptheme/Mainframe'
STYLE_SVGS = style_pack(DT, 'Mainframe', 'Mainframe', 'Perforated printout frames and an inverse-video status line. Follows your colour scheme.', stylemap(GREENBAR), look)

# ------------------------------------------------------------------ aurorae: tractor-feed margins (paper) / phosphor rules (amber)
for P in VARIANTS:
    AU = f"{PKG}/aurorae/themes/{P['id']}"
    paper = P is GREENBAR
    B_ = 12 if paper else 2
    g = dict(PL=14, PR=14, PT=10, PB=18, TT=32, BORD=B_, TLW=14 + 16, TRW=14 + 16, BH=18 + B_ + 6, rtop=0, C=16,
             shadow=(16, P['sha'], P['sha'] * 0.5, 5, (0, 0, 0)) if paper else (16, 0.5, 0.3, 4, (0, 0, 0)))
    def extras(n, active, bx0, by0, bw, bh, P=P, paper=paper, B_=B_):
        out = []
        nn = n[4:] if n.startswith('max-') else n
        a = 1.0 if active else 0.55
        if nn in ('topleft', 'top', 'topright'):
            out.append(rect(bx0, by0 + 32 - 1, bw, 1, hexp(P['ink'], 0.5 * a)))
            if not paper:   # scan lines across the title
                for k in range(1, 32, 3): out.append(rect(bx0, by0 + k, bw, 1, hexp((0, 0, 0), 0.25)))
        if paper and not n.startswith('max-') and nn in ('left', 'right'):
            cx = bx0 + (B_ / 2 if nn == 'left' else bw - B_ / 2)
            out.append(f'<circle cx="{cx}" cy="{by0 + 8}" r="3" style="fill:{hx(P["hole"])};stroke:{hx(P["muted"])};stroke-width:0.6;stroke-opacity:{0.6*a}"/>')
            px = bx0 + (B_ if nn == 'left' else bw - B_ - 1)
            for k in range(0, 16, 4): out.append(rect(px, by0 + k, 1, 2, hexp(P['muted'], 0.5 * a)))
        return out
    title_band = lambda active, by0, TT, P=P: ([], hexp(P['band'] if active else P['win']))
    painter = std_body(P, g, fill=hexp(P['win']), line=lambda a, P=P: hexp(P['ink'], 0.7 if a else 0.35), title_fill=title_band, rtop=0, extras=extras)
    s = Sheet(); deco_pack(s, P, g, painter, mask=True); w(f'{AU}/decoration.svg', s.svg())
    def brk(kind, st, bw, bh, P=P):
        hov, prs = st.startswith('hover'), st.startswith('pressed')
        dim = st.startswith('inactive') or st.startswith('deactivated') or st.endswith('-inactive')
        ink = P['muted'] if dim else P['ink']
        op = 0.35 if st.startswith('deactivated') else 1
        out = []
        if hov or prs:
            out.append(f'<rect x="1" y="3" width="{bw-2}" height="{bh-6}" style="fill:{hx(P["neg"] if kind == "close" else P["ink"])}"/>')
            ink = P['win']
        cx, cy = bw / 2, bh / 2
        br = f'M5,{cy-6} L3,{cy-6} L3,{cy+6} L5,{cy+6} M{bw-5},{cy-6} L{bw-3},{cy-6} L{bw-3},{cy+6} L{bw-5},{cy+6}'
        G = {'close': f'M{cx-3},{cy-3.5} L{cx+3},{cy+3.5} M{cx+3},{cy-3.5} L{cx-3},{cy+3.5}', 'minimize': f'M{cx-3.5},{cy+3} L{cx+3.5},{cy+3}',
             'maximize': f'M{cx-3.5},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+3.5} L{cx-3.5},{cy+3.5} Z M{cx-3.5},{cy-2} L{cx+3.5},{cy-2}',
             'restore': f'M{cx-3.5},{cy-1} L{cx+1.5},{cy-1} L{cx+1.5},{cy+3.5} L{cx-3.5},{cy+3.5} Z M{cx-1.5},{cy-3.5} L{cx+3.5},{cy-3.5} L{cx+3.5},{cy+1}',
             'keepabove': f'M{cx-3},{cy+2} L{cx},{cy-2} L{cx+3},{cy+2}', 'keepbelow': f'M{cx-3},{cy-2} L{cx},{cy+2} L{cx+3},{cy-2}',
             'alldesktops': f'M{cx-1},{cy} L{cx+1},{cy}', 'shade': f'M{cx-3.5},{cy-2} L{cx+3.5},{cy-2}', 'help': f'M{cx},{cy+3} L{cx},{cy+4} M{cx},{cy+1} L{cx},{cy-1} L{cx+2},{cy-3} L{cx-2},{cy-4}'}[kind]
        out.append(f'<path d="{br} {G}" style="fill:none;stroke:{hx(ink)};stroke-width:1.5;stroke-linecap:square;stroke-opacity:{op}"/>')
        return '\n'.join(out)
    button_svgs(AU, BUTTON_KINDS, BUTTON_STATES, brk, size=(24, 20))
    aurorae_rc(AU, P['id'], rc_general(P['ink'], P['muted'], 'Left'),
               rc_layout(g, (6, 6), (16, 12), 20, 24, 20, 2, (14, 12)))
    aurorae_meta(AU, P['id'], P['name'], 'Printout title band with tractor-feed margins, or a phosphor line; bracket buttons')

# ------------------------------------------------------------------ wallpaper: a printout / a phosphor console
JOBS = ['JOB 0042  PAYROLL  STEP01  IEFBR14   COND CODE 0000', 'JOB 0043  NIGHTLY  STEP02  SORT      COND CODE 0000',
        'IEF142I PAYROLL STEP01 - STEP WAS EXECUTED - COND CODE 0000', 'IEF285I SYS1.LINKLIB                 KEPT',
        'IEF373I STEP/STEP01  /START 2026348.2107', 'IEF374I STEP/STEP01  /STOP  2026348.2109 CPU 0MIN 01.42SEC',
        '$HASP395 PAYROLL  ENDED', 'IEC161I 056-084,PAYROLL,STEP01,SYSUT1', 'RECORDS IN 0001342  RECORDS OUT 0001342',
        'READY', '                                                         PAGE 0007']
def wall(P):
    paper = P is GREENBAR
    def make(W, H):
        s_ = H / 1440
        img = Image.new('RGB', (W, H), P['win']); d = ImageDraw.Draw(img)
        f = ImageFont.truetype(MONO, int(20 * s_))
        lh = int(36 * s_)
        if paper:
            for i, y in enumerate(range(0, H, lh * 3)):
                if i % 2 == 0: d.rectangle((int(90 * s_), y, W - int(90 * s_), y + lh * 3 - 1), fill=P['band'])
            for x0 in (int(30 * s_), W - int(60 * s_)):
                for y in range(int(18 * s_), H, int(48 * s_)):
                    d.ellipse((x0, y, x0 + int(24 * s_), y + int(24 * s_)), fill=(214, 218, 208), outline=(170, 176, 166))
            for x in (int(84 * s_), W - int(84 * s_)):
                for y in range(0, H, int(10 * s_)): d.line((x, y, x, y + int(5 * s_)), fill=(170, 176, 166))
        rng = np.random.default_rng(11)
        y = int(60 * s_); ink = tuple(int(a * 0.38 + b * 0.62) for a, b in zip(P['ink'], P['win'])) if paper else tuple(int(c * 0.30) for c in P['ink'])
        while y < H - lh:
            if rng.random() < 0.7:
                d.text((int(160 * s_), y), JOBS[int(rng.integers(len(JOBS)))], font=f, fill=ink if paper else ink)
            y += lh
        a = np.asarray(img).astype(np.float32)
        if paper:
            a = a * (1 - 0.06 * (rng.random((H, W, 1)) < 0.02))   # paper speckle
        else:
            yy = np.arange(H)[:, None, None]
            a *= np.where(yy % 3 == 0, 0.7, 1.0)                    # scan lines
            Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
            vig = 1 - 0.55 * (((X - W / 2) / (W / 2)) ** 2 + ((Y - H / 2) / (H / 2)) ** 2) / 2
            a = a * vig[..., None] + np.array(P['ink'], np.float32) * 0.035 * vig[..., None]
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return make
for P in VARIANTS:
    wallpaper(PKG, P['id'], P['name'], wall(P))

for P in VARIANTS:
    lnf(PKG, f"org.kde.mainframe.{P['key']}.desktop", P['name'], 'Green-bar printout by day, amber phosphor by night.', P['id'], 'Mainframe', P['id'], P['icons'],
        splash_qml(hx(P['win']), hx(P['ink']), hx(P['accent']), 'IPL IN PROGRESS', 'SYSTEM READY', 'IBM Plex Mono', 'blocks', letter=4, weight='Font.Medium', size=40))

install_widget(HERE, PKG, 'org.kde.mainframe.jobstatus')
write_env(ROOT, 'Mainframe', 'mainframe', VARIANTS, 'amber', 'light=greenbar dark=amber day=greenbar night=amber', lambda P: 'Mainframe',
          widgets='org.kde.mainframe.jobstatus@60,60,520,330',
          extra={'WM_FONT': 'IBM Plex Mono,11,-1,5,500,0,0,0,0,0,0,0,0,0,0,1'})
print('built', ROOT)
