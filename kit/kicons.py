"""Application Launcher icons, one per theme (64x64 SVG, full colour). kshared.write_env drops the theme's icon into
assets/ and sets KICKOFF_ICON, and install.sh puts it on the launcher (your own icon comes back on uninstall)."""
import math

def C(cx, cy, r, fill='none', stroke=None, sw=3, op=1):
    s = f';stroke:{stroke};stroke-width:{sw}' if stroke else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{fill};fill-opacity:{op}{s}"/>'
def R(x, y, w, h, fill='none', stroke=None, sw=3, rx=0, op=1):
    s = f';stroke:{stroke};stroke-width:{sw}' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" style="fill:{fill};fill-opacity:{op}{s}"/>'
def Pg(pts, fill='none', stroke=None, sw=3, op=1, join='round'):
    s = f';stroke:{stroke};stroke-width:{sw};stroke-linejoin:{join}' if stroke else ''
    return f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" style="fill:{fill};fill-opacity:{op}{s}"/>'
def Pa(d, fill='none', stroke=None, sw=3, op=1, cap='round'):
    s = f';stroke:{stroke};stroke-width:{sw};stroke-linecap:{cap};stroke-linejoin:round' if stroke else ''
    return f'<path d="{d}" style="fill:{fill};fill-opacity:{op}{s}"/>'
def star(cx, cy, r, ri=0.42, n=5, rot=-90):
    return [(cx + (r if i % 2 == 0 else r * ri) * math.cos(math.radians(rot + i * 180 / n)),
             cy + (r if i % 2 == 0 else r * ri) * math.sin(math.radians(rot + i * 180 / n))) for i in range(2 * n)]
def ngon(cx, cy, r, n, rot=-90):
    return [(cx + r * math.cos(math.radians(rot + 360 * i / n)), cy + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]
def rays(cx, cy, r0, r1, n, cols, sw=2.4):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        out.append(Pa(f'M{cx + r0 * math.cos(a):.2f},{cy + r0 * math.sin(a):.2f} L{cx + r1 * math.cos(a):.2f},{cy + r1 * math.sin(a):.2f}', stroke=cols[i % len(cols)], sw=sw))
    return ''.join(out)
INK = '#16141a'

ICONS = {
    'risodither': C(26, 30, 18, '#ff4f9a', op=0.92) + C(38, 34, 18, '#19b5ad', op=0.85) + C(32, 32, 7, '#ffe14d'),
    'ma': Pa('M44,14 A20,20 0 1,0 50,36', stroke='#8a7e70', sw=6) + C(48, 46, 4.5, '#d9452e'),
    'orrery': C(32, 32, 26, 'none', '#8a837a', 2) + C(32, 32, 15, 'none', '#8a837a', 2) + C(32, 32, 6, '#5e48a3') + C(32, 6, 6, '#2a4bd7') + C(45, 39, 5, '#d23a26') + C(17, 32, 3, '#e8b33a'),
    'liquid': Pa('M32,6 C32,6 14,28 14,40 A18,18 0 0,0 50,40 C50,28 32,6 32,6 Z', '#3fd0d9', INK, 2.5) + Pa('M20,42 Q26,37 32,42 T44,42', stroke='#ffffff', sw=3) + Pa('M22,49 Q27,45 32,49 T42,49', stroke='#ffffff', sw=2.4, op=0.8),
    'polygon94': Pg([(32, 6), (56, 20), (56, 44), (32, 58), (8, 44), (8, 20)], '#8a8c9c', INK, 2.5) + Pg([(32, 6), (56, 20), (32, 32)], '#c8cad6') + Pg([(32, 32), (56, 20), (56, 44)], '#6a6c7c') + Pg([(8, 20), (32, 6), (32, 32)], '#a8aab8') + Pg([(8, 44), (32, 58), (32, 32), (8, 20)], '#5a5c6c', op=0.5) + Pg([(32, 6), (56, 20), (56, 44), (32, 58), (8, 44), (8, 20)], 'none', INK, 2.5),
    'mode7': Pg([(32, 30), (58, 56), (6, 56)], '#2848c8') + ''.join(Pa(f'M{32 + (x - 32) * 0.0},30 L{x},56', stroke='#ffd23c', sw=1.4) for x in range(6, 59, 8)) + ''.join(Pa(f'M{32 - 26 * t},{30 + 26 * t} L{32 + 26 * t},{30 + 26 * t}', stroke='#ffd23c', sw=1.4) for t in (0.25, 0.5, 0.75, 1)) + C(32, 16, 9, '#ff5a5a', INK, 2.5),
    'midnightrun': C(32, 32, 26, '#04120c', '#38f0a0', 3) + C(32, 32, 16, 'none', '#38f0a0', 1.4, op=1) + Pa('M32,32 L52,18', stroke='#38f0a0', sw=3) + C(44, 40, 3, '#ff8a3c') + C(22, 22, 2.4, '#38f0a0'),
    'highmoor': Pa('M32,4 L54,12 L52,36 Q48,52 32,60 Q16,52 12,36 L10,12 Z', '#2a1c3a', '#d4aa50', 4) + Pg(ngon(32, 30, 11, 6, -90), '#3cb4e6', '#fce296', 2),
    'magia': Pa('M32,8 C44,20 46,32 46,40 A14,14 0 0,1 18,40 C18,32 20,20 32,8 Z', '#f27ab6', INK, 2.5) + Pa('M32,16 L32,48', stroke='#ffffff', sw=1.5, op=0.6) + Pg(star(46, 14, 8, 0.35, 4), '#ffd84a', INK, 1.5),
    'clay': C(32, 34, 22, '#c96442', INK, 2.5) + C(32, 34, 13, '#f0e6dc') + C(32, 34, 5, '#c96442'),
    'blueprint': R(6, 6, 52, 52, '#0f3a6e', rx=6) + C(32, 32, 16, 'none', '#e8f0ff', 2) + Pa('M32,10 L32,54 M10,32 L54,32', stroke='#e8f0ff', sw=1.2) + ''.join(Pa(f'M{32 + 16 * math.cos(a):.1f},{32 + 16 * math.sin(a):.1f} L{32 + 21 * math.cos(a):.1f},{32 + 21 * math.sin(a):.1f}', stroke='#e8f0ff', sw=1.6) for a in [i * math.pi / 4 for i in range(8)]),
    'bauhaus': C(22, 22, 14, '#d52b1e') + R(30, 30, 26, 26, '#f2b800') + Pg([(8, 58), (22, 32), (36, 58)], '#164da0') + Pa('M6,60 L58,60', stroke=INK, sw=3),
    'mainframe': R(10, 4, 44, 56, '#f4f8ee', INK, 2.5, 3) + ''.join(R(14, 10 + 9 * k, 36, 4.5, '#b8dcb0') for k in range(6)) + ''.join(C(x, 8 + 8 * k, 1.6, INK) for x in (13, 51) for k in range(7)),
    'herbarium': Pa('M32,58 Q30,34 34,8', stroke='#5a4a2a', sw=2.4) + ''.join(Pa(f'M{32 + (k % 2 and 1 or -1) * 0},{50 - k * 7} q{(1 if k % 2 else -1) * 14},-4 {(1 if k % 2 else -1) * 18},-12 q{(-1 if k % 2 else 1) * 10},2 {(-1 if k % 2 else 1) * 18},12 Z', '#6aa050', '#3a5a2a', 1.4) for k in range(6)),
    'sorbet': R(14, 14, 42, 42, INK, rx=10) + R(8, 8, 42, 42, '#f6a6aa', INK, 3, 10) + C(29, 29, 8, '#96beec', INK, 2.5),
    'graphite': ''.join(R(8 + k * 13, 58 - h, 9, h, '#d8d8d8', INK, 2, 1) for k, h in enumerate((22, 40, 30, 48))),
    'lime': R(6, 6, 52, 52, '#1e1e1e', '#a6c41c', 3, 3) + Pa('M32,6 L32,58 M32,30 L58,30', stroke='#a6c41c', sw=3) + Pa('M12,18 L22,18 M12,24 L18,24', stroke='#cecec2', sw=2),
    'tidepool': C(32, 32, 26, '#458588', INK, 2.5) + Pa('M8,36 Q16,28 24,36 T40,36 T56,36 L56,40 A26,26 0 0,1 8,40 Z', '#d3869b') + C(32, 32, 26, 'none', INK, 2.5),
    'bokeh': C(22, 26, 14, '#f5c2e7', op=0.85) + C(40, 22, 11, '#89dceb', op=0.85) + C(38, 42, 15, '#cba6f7', op=0.8) + C(20, 46, 8, '#f9e2af', op=0.9),
    'timeline': C(32, 32, 26, '#1d9bf0') + Pa('M20,24 L44,24 M20,32 L44,32 M20,40 L36,40', stroke='#ffffff', sw=4),
    'wildencounter': Pa('M8,56 L14,38 L20,56 L26,32 L32,56 L38,36 L44,56 L50,40 L56,56 Z', '#3c9a3c', INK, 2.5) + R(25, 4, 14, 26, '#ffffff', INK, 2.5, 4) + Pa('M32,10 L32,20', stroke='#e83828', sw=4) + C(32, 25, 2.2, '#e83828'),
    'candyroll': R(10, 20, 44, 24, '#ffffff', INK, 2.5, 6, op=0.7) + ''.join(C(16 + 8 * k, 32, 4.5, c, INK, 1) for k, c in enumerate(('#fab0c8', '#faf8ee', '#fae28c', '#fac088', '#ccb0e8', '#acdeb0'))) + Pa('M4,18 L10,22 L4,26 L10,30 L4,34 L10,38 L4,42 L10,46 M60,18 L54,22 L60,26 L54,30 L60,34 L54,38 L60,42 L54,46', stroke=INK, sw=1.6),
    'ready': R(4, 8, 56, 48, '#7869c4', rx=3) + R(10, 14, 44, 36, '#40318d') + R(16, 34, 8, 8, '#a59cf0') + Pa('M16,22 L40,22', stroke='#a59cf0', sw=3),
    'americana': C(32, 32, 27, '#ffffff', INK, 2.5) + Pa('M8,24 L56,24 M6,36 L58,36 M10,48 L54,48', stroke='#b62234', sw=5) + C(32, 32, 14, '#1f3a6e') + Pg(star(32, 32, 10), '#ffffff'),
    'mobile': Pa('M32,4 L32,16 M10,18 Q32,12 56,18 M10,18 L10,30 M56,18 L56,26 M44,30 L60,30 M44,30 L44,40 M60,30 L60,42', stroke='#9a968e', sw=2) + C(10, 38, 9, '#ce2c20') + Pa('M34,46 Q44,34 54,46 Q44,56 34,46 Z', '#2a2a2a', '#9a968e', 1.5) + C(60, 50, 4, '#eeb818'),
    'stilllife': Pa('M14,58 L14,30 Q14,26 18,24 L18,12 L24,12 L24,24 Q28,26 28,30 L28,58 Z', '#7a8594', INK, 2) + Pa('M30,58 L30,38 Q30,30 38,28 Q46,30 46,38 L46,58 Z', '#bc867c', INK, 2) + R(46, 40, 12, 18, '#ceb284', INK, 2, 1),
    'colorfield': R(8, 6, 48, 52, '#ce4c2a', rx=2) + R(13, 11, 38, 18, '#fbd876', rx=3, op=0.95) + R(13, 33, 38, 9, '#de5a36', rx=3) + R(13, 45, 38, 9, '#f4a050', rx=3),
    'cutout': Pa('M32,60 L32,8', stroke='#1c40be', sw=3.5) + ''.join(Pa(f'M32,{14 + 9 * k} q{s * 18},-8 {s * 20},{4}', stroke='#1c40be', sw=6) for k in range(5) for s in (1, -1)),
    'formwork': R(6, 6, 52, 52, '#a8a49c', INK, 2) + Pa('M6,24 L58,24 M6,42 L58,42', stroke='#8a867e', sw=1) + ''.join(C(x, y, 3.4, '#3a3834') for x in (18, 46) for y in (15, 33, 51)) + R(30, 6, 3, 52, '#ffe2ae'),
    'guardrail': R(4, 22, 56, 20, '#c8ccd0', INK, 2.5, 2) + Pa('M4,32 L60,32', stroke='#9aa0a8', sw=3) + R(4, 22, 14, 20, '#f2c200') + ''.join(Pa(f'M{4 + k * 7},42 L{11 + k * 7},22', stroke=INK, sw=3) for k in range(2)) + R(4, 22, 56, 20, 'none', INK, 2.5, 2) + C(40, 32, 3, '#f2c200', INK, 1),
    'subway': R(4, 4, 56, 56, '#f4f3ee', INK, 2, 4) + ''.join(R(4 + 8 * k, 4, 4, 4, '#2a7a8a') for k in range(7)) + C(32, 36, 16, '#00933c') + Pa('M26,30 L38,30 L32,42 Z', '#ffffff'),
    'oceandrive': C(32, 30, 22, '#ff6e40') + Pa('M10,30 A22,22 0 0,1 54,30 Z', '#ff40a0') + ''.join(R(10, 33 + 5 * k, 44, 2.2, '#2c1440') for k in range(3)) + Pa('M30,58 Q34,44 32,34', stroke='#1c1028', sw=3) + Pa('M32,34 Q24,30 18,36 M32,34 Q40,28 46,34 M32,34 Q30,26 24,24', stroke='#1c1028', sw=2.6),
    'newborn': Pa('M44,10 A22,22 0 1,0 54,42 A17,17 0 1,1 44,10 Z', '#fde3a7', INK, 2) + Pg(star(46, 22, 5, 0.45, 4), '#f6b0ba') + C(18, 52, 2.4, '#a8d6c8'),
    'skyport': Pa('M8,32 L56,32 M32,8 L32,56', stroke='#76603c', sw=1.4) + C(26, 32, 13, 'none', '#de8030', 4) + C(38, 32, 13, 'none', '#de8030', 4),
    'joyride': C(32, 32, 26, '#3d5e33', INK, 3) + C(20, 22, 8, '#24381f') + C(42, 40, 10, '#4f7340') + C(44, 18, 6, '#c4d6aa', op=0.7) + Pg(star(32, 33, 14), '#ffffff', INK, 2),
    'pyramid': Pg([(32, 4), (60, 54), (4, 54)], '#05070c', '#ffffff', 3, join='miter') + Pg([(32, 14), (51, 49), (13, 49)], 'none', '#24b6f0', 2, join='miter') + Pa('M21,36 L43,36', stroke='#f0542c', sw=2.5) + Pa('M17,43 L47,43', stroke='#24b6f0', sw=2.5),
    'doubletake': C(35, 35, 22, 'none', '#f45ca8', 5) + C(30, 30, 22, '#46e6e6', INK, 5),
    'stencil': Pa('M18,8 L8,8 L8,56 L18,56 M46,8 L56,8 L56,56 L46,56', stroke='#ccac70', sw=5, cap='butt') + ''.join(R(20 + 6 * k, 20, 3, 24, '#ccac70') for k in range(4)),
    'stitched': C(32, 32, 26, '#aad696', INK, 3) + Pa('M12,26 L52,38', stroke=INK, sw=2) + ''.join(Pa(f'M{16 + 8 * k},{22 + 2.4 * k} L{20 + 8 * k},{34 + 2.4 * k}', stroke=INK, sw=2) for k in range(5)) + C(22, 44, 3, '#f0468c'),
    'casket': Pg([(20, 4), (44, 4), (56, 20), (44, 60), (20, 60), (8, 20)], '#0c0712', '#ff1e96', 3.5, join='miter') + ''.join(C(x, y, r, c) for x, y, r, c in ((28, 18, 1.4, '#ffffff'), (36, 30, 1.8, '#50e6dc'), (26, 38, 1.2, '#ffffff'), (38, 46, 1.4, '#ff1e96'), (32, 24, 1, '#ffffff'))),
    'splatter': Pg([(32 + (14 + (8 if i % 3 == 0 else 0)) * math.cos(2 * math.pi * i / 14), 26 + (14 + (8 if i % 3 == 0 else 0)) * 0.85 * math.sin(2 * math.pi * i / 14)) for i in range(14)], '#c40614') + R(26, 30, 4, 26, '#c40614', rx=2) + R(36, 30, 3.5, 18, '#c40614', rx=2) + C(52, 12, 3, '#c40614') + C(10, 44, 2.4, '#c40614'),
    'vigil': rays(32, 32, 16, 29, 24, ['#e8be32', '#e8be32', '#f44678', '#e8be32', '#e8be32', '#3cc8e8']) + ''.join(C(32 + 8 * math.cos(-math.pi / 2 + i * 2 * math.pi / 5), 32 + 8 * math.sin(-math.pi / 2 + i * 2 * math.pi / 5), 8, '#f44678') for i in range(5)) + C(32, 32, 5, '#b41e46') + C(32, 32, 2, '#ffdc50'),
    'sugarrush': ''.join(Pg([(32 + 22 * math.cos(a - 0.18), 32 + 22 * math.sin(a - 0.18)), (32 + 31 * math.cos(a), 32 + 31 * math.sin(a)), (32 + 22 * math.cos(a + 0.18), 32 + 22 * math.sin(a + 0.18))], '#eceef2', INK, 1.4) for a in [i * math.pi / 5 for i in range(10)]) + C(32, 32, 22, '#46b4e8', INK, 3) + Pg(star(32, 33, 14), '#ffffff', INK, 2),
    'scenecore': Pa('M12,36 A20,20 0 0,1 52,36', stroke='#7c60e0', sw=5) + R(6, 32, 14, 22, '#ff56b2', INK, 2.5, 5) + R(44, 32, 14, 22, '#28a8ff', INK, 2.5, 5) + Pg(star(32, 14, 8), '#ffd628', INK, 1.5),
    'undertow': C(32, 32, 26, '#060a18', '#28beff', 3) + Pa('M40,12 A21,21 0 1,0 40,52 A16,16 0 1,1 40,12 Z', '#e2f4ff') + Pg([(10, 50), (22, 30), (28, 30), (16, 50)], '#e22834'),
    'fogbound': R(4, 10, 56, 44, '#2a2620', INK, 3, 9) + ''.join(R(10 + 5.4 * i, 16, 5.4, 22, c) for i, c in enumerate(('#e2e2e2', '#f0dc00', '#00d2e6', '#00c83c', '#e628c8', '#e61e28', '#1e3ce6'))) + R(10, 38, 38, 10, '#141414') + C(54, 22, 3.5, '#ffd600') + C(54, 34, 3.5, '#ffd600'),
    'ransom': Pg([(32 + 28 * r * math.cos(-math.pi / 2 + i * math.pi / 5), 33 + 28 * r * math.sin(-math.pi / 2 + i * math.pi / 5)) for i, r in enumerate((1, 0.5, 0.9, 0.45, 1.1, 0.5, 0.85, 0.4, 1.05, 0.55))], '#e60018', INK, 2.5, join='miter') + Pa('M32,20 L35,30 L46,33 L35,36 L32,46 L29,36 L18,33 L29,30 Z', '#ffffff'),
    'exfil': R(4, 4, 56, 56, '#2a36e0', rx=2) + Pa('M10,20 L10,10 L20,10 M44,10 L54,10 L54,20 M54,44 L54,54 L44,54 M20,54 L10,54 L10,44', stroke='#deff50', sw=3.5, cap='square') + Pa('M32,20 L32,44 M20,32 L44,32', stroke='#deff50', sw=3.5, cap='square'),
    'wyvern': C(32, 32, 28, '#baec3c', op=0.22) + C(32, 32, 22, '#d6f678') + C(25, 26, 5, '#96c43c') + C(40, 40, 3.5, '#96c43c') + Pa('M32,36 Q22,26 6,24 L14,31 L10,35 L20,36 L24,40 Z M32,36 Q42,26 58,24 L50,31 L54,35 L44,36 L40,40 Z', '#1a0e2a') + Pa('M29,30 L32,24 L35,30 L35,44 Q32,50 29,44 Z', '#1a0e2a'),
    'canopy': C(32, 32, 26, '#13221a', '#deb852', 3) + ''.join(Pa(f'M32,{50 - 6 * k} Q{24 - k},{44 - 6 * k} {18 + 2 * k},{40 - 6 * k} M32,{50 - 6 * k} Q{40 + k},{44 - 6 * k} {46 - 2 * k},{40 - 6 * k}', stroke='#5aa046', sw=3.2) for k in range(4)) + Pa('M32,54 L32,22', stroke='#285c2c', sw=2.5) + Pa('M38,14 q6,-3 12,-1 l4,-2 l-2,3 q-6,4 -14,2 Z', '#dc4028'),
    'squadron': R(4, 8, 56, 48, '#2a1c66', rx=6) + ''.join(Pg([(10 + 4, 16 + 9 * k), (52 + 4, 16 + 9 * k), (52, 16 + 9 * k + h), (10, 16 + 9 * k + h)], '#e2242c') for k, h in enumerate((7, 5.5, 4, 3))) + ''.join(Pg([(10 + 4 - 1.5, 15 + 9 * k - 1), (52 + 4 - 1.5, 15 + 9 * k - 1), (52 - 1.5, 15 + 9 * k + h - 1), (10 - 1.5, 15 + 9 * k + h - 1)], '#ffd600') for k, h in enumerate((7, 5.5, 4, 3))) + C(50, 52, 1.6, '#ffffff') + C(14, 52, 1.2, '#ffffff'),
    'puffstar': Pg(star(28, 36, 24, 0.5), '#ffde28', INK, 6) + C(22, 30, 3.5, '#ffffff', op=0.85) + Pg(star(50, 14, 10, 0.5, rot=-70), '#ff78aa', INK, 4) + C(47, 12, 1.6, '#ffffff', op=0.85),
    'gangplank': ''.join(Pa(f'M14,{50 - 7 * k} A18,6 0 0,0 50,{50 - 7 * k} L50,{45 - 7 * k} A18,6 0 0,0 14,{45 - 7 * k} Z', '#c4840a', '#7a4e08', 1.5) + Pa(f'M14,{45 - 7 * k} A18,6 0 0,1 50,{45 - 7 * k} A18,6 0 0,1 14,{45 - 7 * k} Z', '#ffcc28', '#c4840a', 1.5) for k in range(5)) + Pa('M24,17 A8,2.6 0 0,1 40,17 A8,2.6 0 0,1 24,17 Z', 'none', '#c4840a', 1.5),
    'stairwell': R(4, 4, 56, 56, '#5a8c44', rx=3) + Pa('M8,14 L26,14 L26,24 L36,24 L36,34 L46,34 L46,44 L56,44 L56,56 L8,56 Z', '#e8eae6') + R(12, 22, 30, 6, '#0a0a0c'),
    'bullpen': R(4, 4, 56, 56, '#1a1f2e', rx=2) + ''.join(R(9 + 6 * i, 4, 1, 56, '#c8cee6', op=0.18) for i in range(9)) + R(8, 14, 48, 18, '#ffc400') + Pa('M12,48 L22,40 L30,44 L42,32 L52,36', stroke='#28be5a', sw=3.5) + Pg([(52, 28), (56, 36), (48, 36)], '#28be5a'),
    'ensemble': C(32, 32, 28, '#1a1238') + Pa('M60,6 L4,50', stroke='#6eaaff', sw=3) + Pa('M60,16 L16,60', stroke='#dc46c8', sw=2.4) + Pg(ngon(32, 32, 14, 6, 0), 'none', '#e2b050', 3.5) + Pg(ngon(32, 32, 7, 6, 0), '#d6dcf0'),
    'lamplight': R(4, 4, 56, 56, '#0c0f0e', rx=3) + Pg([(22, 18), (30, 18), (50, 60), (6, 60)], '#f6ecbe', op=0.25) + C(26, 16, 9, '#f6ecbe', op=0.25) + C(26, 16, 5, '#f6ecbe') + R(25, 20, 2.5, 38, '#3a4240') + R(40, 26, 14, 14, '#f6ecbe', '#2a302e', 2, op=0.85),
    'paperback': R(4, 4, 56, 56, '#ce2c28', INK, 3) + R(4, 38, 56, 22, '#1a1210') + Pa('M10,18 L40,18', stroke='#ffd60a', sw=6, cap='butt') + Pa('M10,28 L32,28', stroke='#ffd60a', sw=5, cap='butt') + C(46, 46, 9, '#ffd60a', INK, 2) + R(8, 12, 12, 1.5, '#ffffff', op=0.5),
    'screentone': R(4, 4, 56, 56, '#0a0a0c', '#b8cce2', 2.5) + ''.join(C(10 + 6 * i + (3 if j % 2 else 0), 44 + 5 * j, 0.6 + 0.5 * j, '#b8cce2') for i in range(8) for j in range(3)) + Pa('M18,40 Q22,24 34,12 Q28,26 28,40 Z', '#f6f8fa') + Pa('M34,40 Q38,28 48,20 Q42,30 42,40 Z', '#b8cce2') + ''.join(Pg([(52 - 5 * i, 8), (55 - 5 * i, 8), (46 - 5 * i, 22)], '#f6f8fa') for i in range(2)),
    'breakcore': R(4, 4, 56, 56, '#1e0f1e', '#6e386e', 2) + R(8, 10, 48, 14, '#e22238') + Pg([(15, 12), (20, 21), (10, 21)], '#ffffff') + ''.join(R(26 + d, 14, w_, 7, '#ffffff') for d, w_ in ((0, 1.5), (3, 1), (6, 2.5), (10, 1), (13, 1), (16, 2), (20, 1), (23, 2.5), (27, 1))) + C(32, 42, 10, 'none', '#f0ecf0', 2.5) + Pa('M18,42 L46,42 M32,28 L32,56', stroke='#f0ecf0', sw=2.5),
    'payphone': R(4, 4, 56, 56, '#c4106e', rx=4) + Pa('M8,22 Q20,8 34,16 Q44,10 54,20 Q46,30 30,28 Q14,32 8,22 Z', '#baec3c', op=0.85) + Pa('M30,56 Q31,40 35,30 L37,30 Q34,40 33,56 Z', '#320f46') + Pa('M36,30 Q26,24 18,30 M36,30 Q44,22 52,28 M36,30 Q32,20 26,18 M36,30 Q42,20 48,18', stroke='#320f46', sw=3) + R(8, 46, 48, 3, '#28dcd6') + R(8, 50, 48, 3, '#f0ecfa') + R(8, 54, 48, 3, '#ec1482'),
    'cheshire': C(32, 32, 28, '#1c142e') + ''.join(C(x, y, 0.9, '#ffffff', op=0.8) for x, y in ((14, 20), (48, 14), (22, 46), (44, 48), (30, 10), (52, 34))) + Pa('M10,22 Q20,10 28,24 Q20,26 10,22 Z', '#ff505a') + Pa('M54,22 Q44,10 36,24 Q44,26 54,22 Z', '#ff505a') + Pa('M10,34 Q32,60 54,34 Q32,46 10,34 Z', '#fac4c8', INK, 1.6),
    'ironcrown': R(4, 4, 56, 56, '#161b22', '#785c32', 3) + Pa('M8,8 L22,8 L22,10 L10,10 L10,22 L8,22 Z M56,8 L42,8 L42,10 L54,10 L54,22 L56,22 Z M8,56 L22,56 L22,54 L10,54 L10,42 L8,42 Z M56,56 L42,56 L42,54 L54,54 L54,42 L56,42 Z', '#c4a060') + Pa('M18,40 L18,26 L24,32 L32,20 L40,32 L46,26 L46,40 Z', '#c4a060', '#785c32', 1.5) + R(18, 42, 28, 5, '#c4a060') + C(32, 30, 3, '#d8262c'),
    'takeover': R(4, 4, 56, 56, '#120a18', '#beaadc', 3, rx=8) + R(26, 14, 2, 18, '#beaadc') + R(38, 18, 2, 14, '#beaadc') + C(27, 12, 5, '#e61e8c', '#3ce646', 1.5) + C(39, 16, 4, '#e61e8c', '#3ce646', 1.5) + R(14, 34, 36, 18, '#9632dc', '#3ce646', 2, rx=9) + C(24, 42, 2, '#e6b4ff') + C(34, 46, 1.5, '#e6b4ff') + C(42, 40, 2, '#e6b4ff'),
    'culdesac': R(4, 4, 56, 56, '#2896e6', rx=6) + Pa('M8,30 L14,30 L18,46 L48,46 L54,34 L16,34', stroke=INK, sw=2.6) + ''.join(Pa(f'M{22 + 7 * k},34 L{23 + 7 * k},46', stroke=INK, sw=1.4) for k in range(4)) + C(24, 51, 3.5, '#7864be', INK, 1.4) + C(44, 51, 3.5, '#7864be', INK, 1.4) + C(28, 26, 7, '#e22828', INK, 1.6) + C(42, 27, 6, '#ffd628', INK, 1.6) + C(26, 24, 1.6, '#ffffff') + C(40, 25, 1.4, '#ffffff'),
    'monologue': R(4, 4, 56, 56, '#2a1640', rx=6) + Pa('M8,44 A24,24 0 0,1 56,44 Z', '#f8f6fc', INK, 2) + ''.join(Pa(f'M{32 - r},44 A{r},{r} 0 0,1 {32 + r},44', stroke='#9678c4', sw=3.2) for r in (18, 12, 6)) + R(6, 44, 52, 5, INK) + Pa('M6,52 L12,58 L18,52 L24,58 L30,52 L36,58 L42,52 L48,58 L54,52 L58,52 L58,50 L6,50 Z', '#a0d628'),
    'tendril': R(4, 4, 56, 56, '#16100f', '#b00e22', 2.5, rx=4) + ''.join(Pa(f'M{x},{y} L{x + 14},{y - 2} L{x + 16},{y + 9} L{x + 7},{y + 11} L{x + 7},{y + 4} L{x + 12},{y + 4}', stroke='#b00e22', sw=5, cap='square') + Pa(f'M{x},{y} L{x + 14},{y - 2} L{x + 16},{y + 9} L{x + 7},{y + 11} L{x + 7},{y + 4} L{x + 12},{y + 4}', stroke='#1e1a1c', sw=2.4, cap='square') for x, y in ((10, 14), (34, 26), (14, 40))) + Pa('M36,48 Q46,40 56,48 Q46,56 36,48 Z', '#ffffff') + C(46, 48, 3.5, '#c4e828') + C(46, 48, 1.6, INK),
    'labcoat': R(4, 6, 56, 40, '#aac8e2', INK, 2.5, rx=12) + R(12, 13, 40, 26, '#0c1a14', INK, 1.5, rx=7) + Pa('M18,26 L24,26 L27,20 L31,32 L34,26 L46,26', stroke='#8ccc3c', sw=2.4) + R(14, 48, 6, 14, '#ffffff', INK, 1.3, rx=3) + R(15, 54, 4, 7, '#d62828', rx=2) + R(28, 48, 6, 14, '#ffffff', INK, 1.3, rx=3) + R(29, 52, 4, 9, '#8ccc3c', rx=2) + R(42, 48, 6, 14, '#ffffff', INK, 1.3, rx=3) + R(43, 56, 4, 5, '#7c3cb0', rx=2),
    'scythe': R(4, 4, 56, 56, '#8cc63c', rx=6) + ''.join(C(x, y, r, '#5a9214', op=0.6) for x, y, r in ((12, 14, 1.4), (48, 10, 1), (20, 50, 1.2), (52, 44, 1.6), (30, 28, 0.9))) + Pa('M16,10 Q40,4 54,22 Q40,12 18,16 Z', '#9aa0b4', INK, 1.4) + Pa('M18,13 L12,58', stroke=INK, sw=4) + C(40, 40, 10, '#f2f0e6', INK, 1.6) + R(34, 47, 12, 6, '#f2f0e6', INK, 1.2) + C(36, 39, 2.6, INK) + C(44, 39, 2.6, INK),
    'cryptid': R(4, 4, 56, 56, '#16242a', rx=6) + ''.join(Pg([(x, 54 - h), (x + 7, 54), (x - 7, 54)], '#28605c') for x, h in ((12, 30), (52, 34), (22, 20), (44, 22))) + Pg([(18, 40), (32, 24), (46, 40)], '#16443c') + R(21, 40, 22, 14, '#ba5234') + Pg([(32, 30), (36, 38), (28, 38)], '#fadc78') + R(29, 44, 6, 10, '#16443c') + R(4, 54, 56, 3, '#e87020'),
    'heartburst': R(4, 4, 56, 56, '#e2141e', rx=8) + ''.join(Pa(f'M32,{32 + s * 0.9} C{32 - s * 1.3},{32 + s * 0.1} {32 - s * 0.9},{32 - s * 0.95} 32,{32 - s * 0.35} C{32 + s * 0.9},{32 - s * 0.95} {32 + s * 1.3},{32 + s * 0.1} 32,{32 + s * 0.9} Z', '#e2141e' if i % 2 else '#f0a0b4') for i, s in enumerate((30, 21, 13, 6))) + R(16, 34, 6, 22, '#fa78aa', op=0.9) + R(29, 28, 6, 28, '#46bef0', op=0.9) + R(42, 38, 6, 18, '#6ed23c', op=0.9) + Pg(star(50, 14, 7, 0.45), '#ffec1e'),
    'trenchcoat': R(4, 4, 56, 56, '#e6963a', rx=6) + Pa('M8,30 Q32,22 56,30 Q32,36 8,30 Z', '#78326a') + Pa('M18,29 L19,12 L28,9 L32,13 L36,9 L45,12 L46,29 Z', '#78326a') + R(18, 22, 28, 5, '#141014') + Pa('M22,40 L26,58 L38,58 L42,40 Z', '#fafaf6', INK, 1.4) + C(27, 40, 4, INK) + C(37, 40, 4, INK),
    'vortex': C(32, 32, 28, '#08201a') + ''.join(Pa(f'M{32 + 24 * math.cos(t0):.1f},{32 + 24 * math.sin(t0):.1f} ' + ' '.join(f'L{32 + (24 - k * 2.6) * math.cos(t0 + k * 0.45):.1f},{32 + (24 - k * 2.6) * math.sin(t0 + k * 0.45):.1f}' for k in range(1, 9)), stroke='#28c86e', sw=3.4) for t0 in (0, 2.094, 4.189)) + C(32, 32, 5, '#fff0aa') + C(50, 16, 4, '#46b4ff') + Pa('M12,40 L18,48 L15,49 L20,58', stroke='#f6ce50', sw=2.2),
    'jewelbox': R(4, 4, 56, 56, '#f04696', rx=10) + ''.join(C(12 + 8 * i + (4 if j % 2 else 0), 12 + 8 * j, 1.6, '#fa82b4', op=0.8) for i in range(6) for j in range(6)) + Pa('M20,22 L44,22 L54,32 L32,56 L10,32 Z', '#3cc8b4', INK, 2) + Pa('M20,22 L44,22 L54,32 L10,32 Z', '#8ce6d8') + Pa('M32,32 L54,32 L32,56 Z', '#24887a') + Pa('M50,8 Q51,13 56,14 Q51,15 50,20 Q49,15 44,14 Q49,13 50,8 Z', '#ffffff'),
    'nemes': R(4, 4, 56, 56, '#2a120c', '#c4921e', 2.5, rx=4) + ''.join(R(8 + 8 * i, 8, 8, 14, '#343ec8' if i % 2 == 0 else '#fad028') for i in range(6)) + Pa('M20,42 Q32,30 44,42 Q32,50 20,42 Z', 'none', '#fad028', 2.5) + C(32, 41, 4, '#fad028') + Pa('M30,46 L27,56 M36,45 Q40,54 46,52', stroke='#fad028', sw=2.2) + ''.join(C(10 + 6 * i, 58, 1.8, ('#28a6a0', '#fad028', '#be4028')[i % 3]) for i in range(8)),
    'umbral': R(4, 4, 56, 56, '#0e1016', '#3c4650', 2, rx=3) + Pa('M14,40 L14,14 L50,14 L50,40 L24,40 L24,22 L40,22 L40,32 L32,32', stroke='#3ce6d2', sw=7, op=0.3) + Pa('M14,40 L14,14 L50,14 L50,40 L24,40 L24,22 L40,22 L40,32 L32,32', stroke='#3ce6d2', sw=3) + R(44, 48, 6, 6, '#000000') + R(52, 44, 4, 4, '#000000', op=0.7) + R(48, 40, 3, 3, '#000000', op=0.5) + C(16, 52, 4, '#f0541e') + C(16, 52, 1.6, INK),
    'uplink': R(4, 4, 56, 56, '#0a2468', '#5a96f0', 2, rx=6) + Pa('M8,16 L20,16 L20,30 L28,30 M8,46 L16,46 L16,38', stroke='#ecf6ff', sw=1.2, op=0.4) + C(32, 32, 18, '#82c8ff', op=0.2) + C(32, 32, 13, 'none', '#82c8ff', 6, op=0.5) + C(32, 32, 13, 'none', '#ecf6ff', 2.5) + R(46, 38, 4, 16, '#ecf6ff') + R(52, 30, 4, 24, '#82c8ff'),
    'nullhex': Pg(ngon(32, 32, 27, 6, 30), '#4cf028') + Pg(ngon(32, 32, 18, 6, 30), '#161818') + Pg([(36, 18), (44, 18), (28, 46), (20, 46)], '#ffffff') + R(40, 40, 14, 6, '#161818') + R(42, 42, 14, 6, '#4cf028'),
    'starshard': R(4, 4, 56, 56, '#eef2f6', '#8c98a6', 2, rx=8) + C(28, 32, 20, '#28e6fa', op=0.2) + C(38, 32, 16, '#ff3c96', op=0.18) + ''.join(Pa(f'M{32 + (5 if i % 2 == 0 else 4) * math.cos(math.radians(-90 + i * 45 + 90)):.1f},{32 + (5 if i % 2 == 0 else 4) * math.sin(math.radians(-90 + i * 45 + 90)):.1f} L{32 + (26 if i % 2 == 0 else 16) * math.cos(math.radians(-90 + i * 45)):.1f},{32 + (26 if i % 2 == 0 else 16) * math.sin(math.radians(-90 + i * 45)):.1f} L{32 - (5 if i % 2 == 0 else 4) * math.cos(math.radians(-90 + i * 45 + 90)):.1f},{32 - (5 if i % 2 == 0 else 4) * math.sin(math.radians(-90 + i * 45 + 90)):.1f} Z', '#28e6fa' if math.cos(math.radians(-90 + i * 45)) < 0.3 else '#ff3c96') for i in range(8)) + C(32, 32, 3.5, '#ffffff'),
    'plusmark': R(4, 4, 56, 56, '#140e24', '#4a3e78', 2, rx=6) + Pa('M24,12 L36,12 L36,24 L48,24 L48,36 L36,36 L36,48 L24,48 L24,36 L12,36 L12,24 L24,24 Z', '#f01edc') + R(4, 8, 3, 48, '#28e6fa') + R(44, 48, 5, 5, '#28e6fa') + R(51, 42, 4, 4, '#f01edc') + R(50, 52, 3, 3, '#beb4f0'),
    'pawprint': R(4, 4, 56, 56, '#9a9a9e', rx=12) + Pa('M14,30 L16,6 L28,22 Z M50,30 L48,6 L36,22 Z', '#1e1a18') + Pa('M18,24 L19,12 L25,21 Z M46,24 L45,12 L39,21 Z', '#e2b078') + C(32, 36, 17, '#1e1a18') + Pa('M22,42 Q32,32 42,42 Q42,53 32,54 Q22,53 22,42 Z', '#be7c42') + Pa('M26,47 Q32,44 38,47 Q32,52 26,47 Z', '#e2c8a0') + C(32, 42, 3.4, '#141010') + C(26, 33, 3, '#0a0808') + C(38, 33, 3, '#0a0808') + C(27, 32, 0.9, '#ffffff') + C(39, 32, 0.9, '#ffffff') + C(25, 27, 2, '#be7c42') + C(39, 27, 2, '#be7c42'),
    'doomscroll': R(4, 4, 56, 56, '#1a0e2c', rx=6) + ''.join(Pa(f'M{32 + 20 * math.cos(a):.1f},{30 + 20 * math.sin(a):.1f} L{32 + 30 * math.cos(a):.1f},{30 + 30 * math.sin(a):.1f}', stroke='#c8dcff', sw=1.2, op=0.6) for a in [i * 0.52 for i in range(12)]) + C(32, 30, 16, '#1a1424', '#c8c8d8', 2) + R(23, 24, 18, 13, '#ece2c4') + R(25, 26, 14, 9, '#0e2a2e') + C(14, 48, 7, '#f0a028') + R(10, 56, 44, 3, '#f046dc') + R(18, 52, 28, 2, '#5af0b4'),
    'vectorline': R(4, 4, 56, 56, '#000000', '#7460e2', 1.2) + Pa('M8,14 L26,14 L23,18 L8,18 Z M56,14 L38,14 L41,18 L56,18 Z', '#fafafc') + Pa('M12,24 L52,24 L32,56 Z', stroke='#f01860', sw=1.4) + Pa('M22,30 L42,30 M26,36 L38,36 M30,44 L34,44', stroke='#56e280', sw=1.2) + Pa('M18,46 L28,46', stroke='#7460e2', sw=1.2),
    'redline': R(4, 4, 56, 56, '#ec481e', INK, 2.5) + ''.join(R(6, 10 + 4 * i, 52, 1.4, '#be2814', op=0.6) for i in range(12)) + R(4, 4, 56, 7, INK) + ''.join(Pa(f'M{x},10 L{x + w_},10 L{x + w_},{10 + h - w_ / 2} Q{x + w_ / 2},{10 + h + w_ / 2} {x},{10 + h - w_ / 2} Z', INK) for x, w_, h in ((10, 5, 16), (20, 7, 26), (34, 4, 12))) + R(36, 30, 20, 24, INK) + R(39, 33, 14, 18, '#e80c16') + R(41, 36, 10, 2.4, INK) + R(42, 41, 8, 2.4, INK) + R(40, 46, 12, 2.6, INK),
    'sortie': R(4, 4, 56, 56, '#5892ec', rx=10) + Pa('M4,34 Q20,18 34,28 Q46,36 60,24', stroke='#ffffff', sw=4) + R(10, 38, 12, 22, '#ba80e2', '#323440', 1.6) + R(26, 30, 12, 30, '#c8cede', '#323440', 1.6) + R(42, 42, 12, 18, '#ba80e2', '#323440', 1.6) + R(10, 38, 12, 3, '#96e832') + R(26, 30, 12, 3, '#96e832') + R(42, 42, 12, 3, '#96e832') + Pg([(44, 10), (50, 10), (56, 16), (50, 22), (44, 22), (50, 16)], '#fcd428'),
    'critical': R(4, 4, 56, 56, '#0a080a', '#963822', 1.5) + Pa('M8,8 L18,8 L18,10 L10,10 L10,18 L8,18 Z M56,56 L46,56 L46,54 L54,54 L54,46 L56,46 Z', '#f0602c') + Pg(ngon(26, 30, 12, 6, 0), 'none', '#f0602c', 1.8) + Pg(ngon(26, 30, 5, 6, 0), '#74e246') + Pg([(44, 18), (54, 34), (34, 34)], '#e22828') + R(43, 23, 2, 6, INK) + R(43, 30.5, 2, 2, INK) + ''.join(R(10 + 4 * i, 50, 1, 4 if i % 4 == 0 else 2, '#f0602c') for i in range(8)),
    'mirrorplate': R(4, 4, 56, 56, '#060608', rx=2) + Pa('M6,8 L20,8 L28,16 L28,24 L18,24 L18,16 L6,16 Z M58,8 L44,8 L36,16 L36,24 L46,24 L46,16 L58,16 Z', '#9262ce') + Pa('M6,30 L14,30 L22,38 L22,48 L6,48 Z M58,30 L50,30 L42,38 L42,48 L58,48 Z', '#8a2870') + Pa('M24,42 L30,42 L32,44 L32,48 L26,48 L24,46 Z M40,42 L34,42 L32,44 L32,48 L38,48 L40,46 Z', '#fc8c0a') + Pa('M32,10 L32,36 M26,52 L38,52', stroke='#befa00', sw=1.6) + C(32, 38, 2, 'none', '#befa00', 1.2),
    'buttertoast': R(4, 4, 56, 56, '#7a881e', INK, 2.5, rx=10) + R(10, 4, 2.5, 56, '#fcfaf4') + R(15, 4, 2.5, 56, '#fcfaf4') + R(46.5, 4, 2.5, 56, '#fcfaf4') + R(51.5, 4, 2.5, 56, '#fcfaf4') + Pa('M21,50 L21,26 Q17,18 26,16 Q32,13 38,16 Q47,18 43,26 L43,50 Z', '#a0602c', INK, 2) + Pa('M24.5,47 L24.5,27 Q22,20 28,19 Q32,17 36,19 Q42,20 39.5,27 L39.5,47 Z', '#e8b668') + R(27, 30, 11, 8, '#fce068', INK, 1.4),
    'labelmaker': R(4, 4, 56, 56, '#f6f4ec', '#1e1a20', 2.5, rx=6) + R(4, 4, 4, 56, '#e8382c') + Pa('M10,14 L52,14 L46,22 L52,30 L10,30 Z', '#1e1a20') + ''.join(R(14 + 7 * i, 19, 4, 6, '#faf8f0') for i in range(4)) + Pa('M10,36 L42,36 L37,42 L42,48 L10,48 Z', '#f59e38') + ''.join(R(14 + 6 * i, 40, 3, 4, '#faf8f0') for i in range(3)) + ''.join(R(10 + 4 * i, 53, 1, 5 if i % 3 == 0 else 3, '#6e6878') for i in range(11)),
    'hustle': R(4, 4, 56, 56, '#fde01e', INK, 2.5, rx=10) + R(16, 4, 8, 56, '#ee3a2f') + Pa('M4,14 L60,14 L60,9 L4,9 Z', '#94398f') + C(40, 38, 13, '#f2c02c', INK, 2) + C(40, 38, 8, 'none', '#b88412', 1.8) + R(37.5, 32, 5, 12, '#b88412'),
    'doublewide': R(4, 4, 56, 56, '#4f9a4a', INK, 2.5, rx=10) + R(4, 4, 56, 32, '#fffcf6', rx=10) + R(4, 26, 56, 10, '#fffcf6') + ''.join(C(x, y, 3, '#d8392c') for x, y in ((14, 13), (28, 13), (42, 13), (21, 23), (35, 23), (49, 23), (52, 11))) + R(4, 38, 56, 12, '#704828', INK, 1.5) + ''.join(C(x, 44, 1.6, INK) for x in (40, 47, 54)) + R(12, 34, 20, 20, '#d6d6cc', INK, 1.8) + R(17, 39, 10, 10, '#f0d040', INK, 1.4),
    'parry': R(4, 4, 56, 56, '#1c2038', '#a0a6b6', 2.5, rx=6) + R(8, 14, 14, 9, '#e6eaf4') + R(9, 15.5, 12, 6, '#3cdc46') + R(42, 14, 14, 9, '#e6eaf4') + R(43, 15.5, 12, 6, '#3cdc46') + R(20, 10, 24, 26, '#a0a6b6') + R(22, 12, 20, 22, '#0a0c14') + R(25.5, 15.5, 6, 2.2, '#fcde28') + R(25.5, 22.0, 6, 2.2, '#fcde28') + R(25.5, 28.5, 6, 2.2, '#fcde28') + R(23.5, 17.5, 2.2, 5, '#fcde28') + R(31.5, 17.5, 2.2, 5, '#fcde28') + R(23.5, 24.0, 2.2, 5, '#fcde28') + R(31.5, 24.0, 2.2, 5, '#fcde28') + R(34.5, 15.5, 6, 2.2, '#fcde28') + R(34.5, 22.0, 6, 2.2, '#fcde28') + R(34.5, 28.5, 6, 2.2, '#fcde28') + R(32.5, 17.5, 2.2, 5, '#fcde28') + R(40.5, 17.5, 2.2, 5, '#fcde28') + R(32.5, 24.0, 2.2, 5, '#fcde28') + R(40.5, 24.0, 2.2, 5, '#fcde28') + R(12, 46, 40, 6, '#e6eaf4') + R(13, 47, 22, 4, '#2896ff') + Pg([(8, 56), (18, 42), (18, 56)], '#ff8414'),
    'revenge': R(4, 4, 56, 56, '#1a1818', '#c4c6cc', 2.5, rx=8) + Pa('M8,34 Q22,22 56,26 L52,36 Q30,44 8,34 Z', '#ece6dc') + C(56, 37, 1.6, '#ece6dc') + R(8, 12, 48, 10, '#60626c') + R(9, 13, 46, 4, '#ffa228') + R(9, 17, 46, 4, '#dc2414') + C(22, 46, 8, '#100e0e', '#c4c6cc', 1.4) + Pa('M22,40.5 A5.5,5.5 0 1 1 16.5,46', 'none', '#6ed23c', 2.6) + R(36, 44, 7, 5, '#3ca0fa') + R(45, 44, 7, 5, '#3ca0fa'),
    'drive': R(4, 4, 56, 56, '#141626', '#ec50c8', 2, rx=4) + Pa('M14,16 L52,16 L48,24 L10,24 Z', '#00dcff') + Pa('M18,18 L56,18 L52,26 L14,26 Z', '#ff2850') + Pa('M16,17 L54,17 L50,25 L12,25 Z', '#e82460') + ''.join(Pa(f'M{10 + i * 8 + 2},40 L{10 + i * 8 + 8},40 L{10 + i * 8 + 6},46 L{10 + i * 8},46 Z', '#82dc28' if i < 4 else '#2a2e46') for i in range(6)) + Pg([(28, 30), (36, 30), (32, 35)], '#ffffff') + R(10, 50, 44, 3, '#286ee6'),
    'tagteam': R(4, 4, 56, 56, '#141a34', '#3ce6f0', 2.5, rx=6) + R(8, 44, 48, 7, '#0a0e22') + R(9, 45, 46, 5, '#faec28') + R(9, 48, 46, 2, '#f4aa14') + R(9, 53, 30, 2.5, '#2878f0') + Pa('M38,8 L46,8 L26,40 L18,40 Z', '#ced4e2') + Pa('M18,8 L26,8 L46,40 L38,40 Z', '#e61e32') + Pa('M21,8 L23,8 L43,40 L41,40 Z', '#ff8a96'),
    'thornwork': R(4, 4, 56, 56, '#d8cfc6', '#0e0c0e', 2.5, rx=4) + R(6, 44, 52, 4, '#f0ac96') + R(6, 50, 52, 3, '#2882f0') + Pa('M' + ' L'.join(f'{32 + (19 if k % 2 == 0 else 12) * math.cos(math.pi * k / 10 - math.pi / 2):.2f},{24 + (19 if k % 2 == 0 else 12) * math.sin(math.pi * k / 10 - math.pi / 2):.2f}' for k in range(20)) + ' Z', '#0e0c0e') + C(32, 24, 9, 'none', '#f0ac96', 1.4) + Pa('M26,24 C26,20 30,20 32,24 C34,28 38,28 38,24 C38,20 34,20 32,24 C30,28 26,28 26,24 Z', 'none', '#ece6dc', 1.4),
    # Verdigris: a copper medallion with teal enamel, a whiplash curl and a copper leaf
    'verdigris': C(32, 32, 26, '#1f4a44', '#804222', 6) + C(32, 32, 26, 'none', '#c47242', 3.4) + C(32, 32, 20, 'none', '#34a896', 1.6)
                 + Pa('M17,40 C28,18 44,22 42,34 C41,41 33,41 34,35 C35,31 39,32 38,35', stroke='#8cd6c4', sw=3.2)
                 + Pa('M42,22 Q50,26 46,34 Q40,28 42,22 Z', '#e8a470'),
    # Mulberry: a looped silk skein in lilac with a drop of mulberry dye falling from it
    'mulberry': R(4, 4, 56, 56, '#3a2340', '#b078be', 2.5, rx=12) + Pa('M14,22 C14,10 50,10 50,22 C50,30 14,30 14,22 Z', stroke='#d8b8e0', sw=3.4)
                + Pa('M18,22 C18,30 46,30 46,22', stroke='#9a5fa8', sw=3) + Pa('M32,30 C30,38 25,42 25,47 A7,7 0 0,0 39,47 C39,42 34,38 32,30 Z', '#8a3f8e', '#f0e0f2', 1.6),
    # Rosewater: a scalloped rose tile flecked with terrazzo chips
    'rosewater': Pa('M' + ' '.join(f"{'L' if k else ''}{32 + 25 * math.cos(math.radians(k * 15 - 90)) * (1 if k % 2 == 0 else 0.9):.2f},{32 + 25 * math.sin(math.radians(k * 15 - 90)) * (1 if k % 2 == 0 else 0.9):.2f}" for k in range(24)) + ' Z', '#d89aa4', '#8a4a58', 2.4)
                 + C(32, 32, 15, '#f4dcdc', '#b8965a', 2) + C(26, 28, 2.6, '#7ebeaa') + C(37, 26, 1.8, '#b8965a') + C(35, 37, 2.4, '#c86e80') + C(27, 38, 1.6, '#7ebeaa') + C(40, 32, 1.4, '#8a4a58'),
    # Loam: a soil core of four horizons with a sprout on top
    'loam': R(18, 12, 28, 46, '#5a3e2a', '#2a1c12', 2.5, rx=5) + R(19.5, 14, 25, 9, '#2e2016') + R(19.5, 23, 25, 11, '#7a5636') + R(19.5, 34, 25, 12, '#a8805a') + R(19.5, 46, 25, 10, '#c8a87e', rx=3)
            + Pa('M32,14 L32,5', stroke='#6aa040', sw=2.6) + Pa('M32,9 Q24,2 21,8 Q27,11 32,9 Z', '#8cc850') + Pa('M32,7 Q39,0 43,5 Q37,9 32,7 Z', '#8cc850'),
    # Terrarium: a glass jar with a chartreuse moss mound and a bead of condensation
    'terrarium': R(18, 6, 28, 7, '#6a7a60', '#2a3424', 2, rx=2) + Pa('M16,14 L48,14 Q54,14 54,22 L54,50 Q54,58 46,58 L18,58 Q10,58 10,50 L10,22 Q10,14 16,14 Z', '#dff0d0', '#3a4a34', 2.6, op=0.55)
                 + Pa('M12,46 Q20,34 30,40 Q38,32 52,42 L52,50 Q52,56 46,56 L18,56 Q12,56 12,50 Z', '#a6d22a') + Pa('M16,22 Q14,32 16,40', stroke='#ffffff', sw=2.4, op=0.8)
                 + C(44, 26, 2.4, '#ffffff', op=0.75) + C(40, 32, 1.4, '#ffffff', op=0.6),
    # Kotatsu: a low table under a maroon quilt with a gold trim and a cream tabletop
    'kotatsu': Pa('M6,40 Q6,30 14,28 L50,28 Q58,30 58,40 L58,54 Q58,58 54,58 L10,58 Q6,58 6,54 Z', '#a01e2b', INK, 2.5)
               + Pa('M6,46 L58,46', stroke='#c9a25a', sw=3) + Pa('M12,52 Q20,48 28,52 Q36,56 44,52 Q50,49 54,52', stroke='#5c0e16', sw=1.6, op=0.7)
               + R(4, 20, 56, 9, '#f1ece0', INK, 2.5, 3) + R(20, 13, 24, 7, '#c9a25a', INK, 2, 2),
    # Frontload: a grey slab, the darker lower half ribbed, a red power light
    'frontload': R(6, 14, 52, 38, '#c4c4c4', INK, 2.5, 4) + R(7.5, 32, 49, 18.5, '#5a5a5a', rx=2) + R(12, 36, 40, 2.5, '#141414') + R(12, 41, 40, 2.5, '#141414')
                 + R(12, 46, 40, 2.5, '#141414') + R(14, 20, 36, 7, '#a8a8a8', INK, 1.5, 1) + C(50, 23.5, 2.6, '#e8281e', INK, 1),
    # Quartet: four flat buttons in a diamond on a grey shell
    'quartet': R(6, 6, 52, 52, '#d4d3d8', INK, 2.5, 14) + C(32, 17, 7, '#3466c4', INK, 2) + C(47, 32, 7, '#d33a2c', INK, 2)
               + C(32, 47, 7, '#f0c419', INK, 2) + C(17, 32, 7, '#3aa655', INK, 2),
    # Concave: a slate slab with vent ribs and a purple slider
    'concave': R(6, 12, 52, 40, '#4b4b52', INK, 2.5, 4) + ''.join(R(12 + k * 5, 18, 2.4, 16, '#8a8a94', rx=1) for k in range(9))
               + R(12, 40, 40, 6, '#2b2a33', rx=3) + R(16, 39, 12, 8, '#5a4aa6', INK, 1.5, 3) + R(36, 40, 10, 6, '#b6aee0', INK, 1.5, 3),
    # Sixfold: six domed buttons in two rows on a black pad
    'sixfold': R(4, 14, 56, 36, '#1c1c1f', INK, 2.5, 14) + ''.join(C(16 + k * 16, 26, 5.2, c, INK, 1.4) for k, c in enumerate(('#a079d8', '#4c86e8', '#38b6a0')))
               + ''.join(C(16 + k * 16, 39, 5.8, c, INK, 1.4) for k, c in enumerate(('#e84848', '#f2c21b', '#3fb85a')))
               + ''.join(C(15 + k * 16, 24.5, 1.6, '#ffffff', op=0.55) for k in range(3)),
    # Daydream: a little white memory unit with a pale LCD and orange arcs
    'daydream': R(12, 4, 40, 56, '#f0eee8', INK, 2.5, 9) + R(18, 10, 28, 22, '#c2cfb2', INK, 2, 2) + R(22, 20, 3, 8, '#1d2a2a') + R(27, 16, 3, 12, '#1d2a2a')
                + R(32, 22, 3, 6, '#1d2a2a') + R(37, 18, 3, 10, '#1d2a2a') + Pa('M22,42 A10,10 0 0,1 42,42', stroke='#f26522', sw=3)
                + Pa('M26,47 A6,6 0 0,1 38,47', stroke='#f26522', sw=3) + C(32, 52, 2.2, '#f26522'),
    # Monolith: a matte black slab standing on end, its grooves and a blue light
    'monolith': R(18, 4, 28, 56, '#131317', INK, 2.5, 3) + ''.join(R(21, 12 + k * 6, 22, 1.4, '#34343c') for k in range(7))
                + R(21, 54, 22, 2.4, '#3478ff') + R(21, 54, 22, 2.4, '#7aa8ff', op=0.5),
    # Ribbon: three flowing ribbons on deep blue
    'ribbon': R(4, 4, 56, 56, '#0b1f4a', INK, 2.5, 12) + Pa('M6,40 C18,26 30,50 42,34 C48,26 54,30 58,28', stroke='#ffffff', sw=2.6, op=0.95)
              + Pa('M6,44 C18,32 30,54 42,40 C48,32 54,36 58,34', stroke='#9fc0ff', sw=1.6, op=0.8) + Pa('M6,36 C18,22 30,44 42,28 C48,22 54,24 58,22', stroke='#c8d8ff', sw=1.2, op=0.6),
    # Reactor: a glowing green core in a dark socket
    'reactor': C(32, 32, 27, '#16180f', INK, 2.5) + C(32, 32, 19, '#2c4a12', '#0a0c06', 2) + C(32, 32, 14, '#8dc63f') + C(32, 32, 8, '#d6f59a')
               + C(27, 27, 3.4, '#ffffff', op=0.75) + Pa('M10,32 L18,32 M46,32 L54,32 M32,10 L32,18 M32,46 L32,54', stroke='#5a6a4a', sw=3),
    # Quadrant: a ring of four lights, one lit green
    'quadrant': C(32, 32, 26, '#f4f4f2', INK, 2.5) + C(32, 32, 11, '#d8d8d4', INK, 1.6)
                + Pa('M32,12 A20,20 0 0,1 52,32', stroke='#5dc21e', sw=5, cap='butt') + Pa('M52,32 A20,20 0 0,1 32,52', stroke='#b8bab4', sw=5, cap='butt')
                + Pa('M32,52 A20,20 0 0,1 12,32', stroke='#b8bab4', sw=5, cap='butt') + Pa('M12,32 A20,20 0 0,1 32,12', stroke='#b8bab4', sw=5, cap='butt'),
    # Trident: stacks of chunky cubes in four colours
    'trident': ''.join(R(6 + k * 13.5, 58 - h, 11, h, c, INK, 2, 2) + R(6 + k * 13.5, 58 - h, 11, 3.5, '#ffffff', op=0.35)
                       for k, (h, c) in enumerate(((26, '#e1261c'), (40, '#009a44'), (32, '#0b4ea2'), (48, '#ffc20e')))),
    # Lunchbox: an indigo box with a carrying handle
    'lunchbox': Pa('M22,18 L22,10 Q22,6 26,6 L38,6 Q42,6 42,10 L42,18', stroke=INK, sw=3.4) + R(8, 16, 48, 42, '#4c3f91', INK, 2.5, 7)
                + R(8, 16, 48, 8, '#6a5ccc', INK, 2, 4) + C(32, 41, 8, '#3fb45b', INK, 2) + C(32, 41, 3, '#ffffff', op=0.5),
    # Plaza: a white rounded channel tile with a soft blue glow
    'plaza': R(5, 11, 54, 42, '#34beed', op=0.35, rx=14) + R(8, 14, 48, 36, '#fafafa', '#9aa0a6', 2.5, 11) + R(15, 21, 34, 22, '#e8ecef', '#b8bec4', 1.6, 6)
             + C(32, 32, 5, '#34beed'),
    # Tandem: a wide handheld pad with its own bright screen
    'tandem': R(3, 16, 58, 32, '#1a1a1c', INK, 2.5, 12) + R(17, 20, 30, 24, '#00a3d9', INK, 1.6, 2) + R(17, 20, 30, 7, '#ffffff', op=0.25)
              + C(10, 27, 3.4, '#4a4a50') + C(54, 27, 3.4, '#4a4a50') + C(10, 38, 2.4, '#4a4a50') + C(54, 38, 2.4, '#4a4a50'),
    # Linefall: a stack of bevelled blocks in a well, one row complete
    'linefall': R(8, 4, 48, 56, '#0f380f', INK, 2.5, 3) + ''.join(R(12 + c * 10, 44 - r * 10, 9, 9, col, '#0f380f', 1, 1)
                for r, row in enumerate(((1, 1, 1, 1), (1, 0, 1, 1), (0, 0, 1, 0))) for c, on in enumerate(row) if on for col in ['#9bbc0f' if r else '#e2b046'])
                + R(32, 6, 9, 9, '#c61e1e', '#0f380f', 1, 1) + R(32, 15, 9, 9, '#c61e1e', '#0f380f', 1, 1),
    # Attache: a leather case with brass latches and stitching
    'attache': R(22, 8, 20, 8, 'none', '#3a2414', 3.2, 3) + R(4, 14, 56, 42, '#4a3222', INK, 2.5, 6) + Pa('M8,22 L56,22', stroke='#e2cea0', sw=1.4, op=0.8)
               + R(14, 18, 10, 8, '#cca048', '#6a4c18', 1.5, 1.5) + R(40, 18, 10, 8, '#cca048', '#6a4c18', 1.5, 1.5) + Pa('M8,50 L56,50', stroke='#e2cea0', sw=1.4, op=0.6),
    # Regrowth: a broken tower swallowed by ivy
    'regrowth': Pa('M16,60 L16,14 L24,8 L30,16 L40,6 L48,14 L48,60 Z', '#8a8a80', INK, 2.5) + ''.join(R(22 + (k % 3) * 8, 20 + (k // 3) * 9, 4, 5, '#2a2c26') for k in range(9))
                + Pa('M10,60 Q14,44 22,40 Q30,34 26,26 Q34,30 36,40 Q44,42 54,60 Z', '#5a8c3e') + C(22, 38, 3.4, '#80a050') + C(34, 32, 3, '#80a050') + C(44, 48, 3.4, '#3c6a2c'),
    # Crowbar: an amber HUD box with a segmented bar
    'crowbar': R(4, 10, 56, 44, '#0c0f12', '#ffc838', 2.5, 8) + R(10, 16, 18, 14, '#ffc838', rx=2) + R(32, 16, 4, 14, '#ffc838', op=0.6)
               + ''.join(R(10 + k * 6.5, 40, 4.5, 8, '#ffc838', op=1 if k < 5 else 0.25) for k in range(7)),
    # Plateau: a dark tablet with a glowing cyan eye-less ring and an orange node
    'plateau': R(6, 8, 52, 48, '#132a30', '#56d4f2', 2.5, 10) + C(32, 32, 12, 'none', '#56d4f2', 2.4) + C(32, 32, 4, '#56d4f2')
               + Pa('M12,48 L22,48 L26,44 L38,44 L42,48 L52,48', stroke='#56d4f2', sw=1.6) + C(46, 18, 3, '#f2963c'),
    # Contract: a parchment notice nailed up, with a red wax seal
    'contract': Pa('M10,8 L54,6 L56,56 L8,58 Z', '#ecdcb8', INK, 2.5) + C(32, 12, 3, '#2a2624') + Pa('M16,22 L48,21 M16,30 L46,29 M16,38 L40,37', stroke='#5a4632', sw=2)
                + C(44, 46, 7, '#a8221e', '#6a1410', 2),
    # Styx: an ink disc in a gold ring with a crimson flame
    'styx': C(32, 32, 27, '#1a0a0e', '#e8b446', 3) + C(32, 32, 21, 'none', '#7a5418', 1.4)
            + Pa('M32,14 Q42,28 38,38 Q36,46 32,48 Q26,46 25,38 Q24,30 29,26 Q30,32 33,32 Q36,24 32,14 Z', '#be1a28', '#ffd27a', 1.6),
    # Glade: a heart beside a cut green gem
    'glade': Pa('M22,54 C4,40 8,22 22,32 C36,22 40,40 22,54 Z', '#e23434', '#5a0a0a', 2.5) + Pa('M46,10 L56,22 L56,40 L46,54 L36,40 L36,22 Z', '#3cc86e', '#0e3a1a', 2.5)
             + Pa('M46,16 L51,24 L46,30 L41,24 Z', '#ffffff', op=0.5),
    # Courtyard: a milled gold coin over a red-and-cream checkerboard
    'courtyard': ''.join(R(4 + c * 8, 44 + r * 8, 8, 8, '#e22828' if (r + c) % 2 else '#fffaf0') for r in range(2) for c in range(7))
                 + C(32, 26, 18, '#be780a') + C(32, 26, 15, '#fcc828', '#be780a', 2) + R(29, 16, 6, 18, '#ffffff', rx=3, op=0.6),
    # Relay: an orange holo hexagon with a blue and a red wedge
    'relay': Pa('M32,4 L56,18 L56,46 L32,60 L8,46 L8,18 Z', '#0e121a', '#ff8c32', 2.5) + Pa('M32,32 L48,14 A24,24 0 0,1 54,30 Z', '#3c8cff')
             + Pa('M32,32 L54,34 A24,24 0 0,1 46,50 Z', '#e63c3c') + C(32, 32, 7, '#0e121a', '#ff8c32', 2),
    # Bathysphere: a brass porthole with a gauge needle and bubbles
    'bathysphere': C(30, 34, 24, '#0c2a30', '#c8a050', 5) + C(30, 34, 16, '#16505a') + Pa('M30,34 L40,24', stroke='#f0d080', sw=3) + C(30, 34, 3, '#f0d080')
                   + C(52, 14, 4, 'none', '#7ad8e0', 2) + C(58, 26, 2.5, 'none', '#7ad8e0', 1.6),
    # Freeway: a comic panel holding a sunset and a palm
    'freeway': R(6, 6, 52, 52, '#f48c28', INK, 4) + R(8, 8, 48, 20, '#ec6e78') + C(32, 40, 10, '#ffd048') + R(8, 44, 48, 12, INK)
               + Pa('M46,44 L47,22', stroke=INK, sw=3) + Pa('M47,22 Q38,18 34,26 M47,22 Q56,18 58,26 M47,22 Q44,12 38,12', stroke=INK, sw=2.5),
    # Lonestone: a stone giant's silhouette in fog under a shaft of light
    'lonestone': R(4, 4, 56, 56, '#d8d4c8', rx=10) + Pa('M30,4 L34,4 L36,40 L28,40 Z', '#fffcec', op=0.9)
                 + Pa('M16,56 L18,40 L14,30 L22,16 L32,12 L42,18 L48,30 L44,40 L48,56 Z', '#5a5850') + C(28, 22, 2, '#fffcec') + Pa('M18,18 Q26,12 34,16', stroke='#6e7c54', sw=4),
    # Runestone: a carved slate stone with a glowing blue rune
    'runestone': Pa('M14,58 L12,22 Q14,6 32,6 Q50,6 52,22 L50,58 Z', '#3a424a', '#8cc8ec', 2.5)
                 + Pa('M32,16 L32,48 M32,30 L22,18 M32,30 L42,18', stroke='#8cc8ec', sw=4) + R(14, 52, 36, 4, '#b01e1e'),
    # Coinop: a red arcade push-button over a yellow lifebar
    'coinop': R(4, 6, 56, 14, '#101010', '#f4f0e0', 2) + R(7, 9, 38, 8, '#fad628') + R(45, 9, 12, 8, '#dc281e')
              + C(32, 42, 16, '#8a1418') + C(32, 40, 14, '#d62428') + Pa('M24,34 Q30,30 36,32', stroke='#ffffff', sw=3, op=0.6),
    # Ghillie: a phosphor-green radar with a reticle
    'ghillie': C(32, 32, 27, '#06100a', '#78ff78', 2.5) + C(32, 32, 17, 'none', '#78ff78', 1.2, 0.6) + Pa('M32,32 L32,5 A27,27 0 0,1 55,18 Z', '#78ff78', op=0.35)
               + Pa('M10,18 L10,10 L18,10 M46,10 L54,10 L54,18 M54,46 L54,54 L46,54 M18,54 L10,54 L10,46', stroke='#78ff78', sw=2) + C(42, 40, 3, '#e63c32'),
    # Sector: a glowing green orb in a riveted steel socket
    'sector': R(4, 4, 56, 56, '#3a4246', '#141818', 2.5, 8) + C(10, 10, 2, '#8a9296') + C(54, 10, 2, '#8a9296') + C(10, 54, 2, '#8a9296') + C(54, 54, 2, '#8a9296')
              + C(32, 32, 18, '#0a0c0e', '#8a9296', 3) + C(32, 32, 13, '#5af096') + C(28, 27, 4, '#e6fff0', op=0.8),
    # Bounty: a tacked-up wanted poster with a sundown over a mesa
    'bounty': Pa('M10,6 L54,8 L52,58 L12,56 Z', '#ecdcb4', '#342418', 2.5) + C(16, 12, 2.2, '#8a6a30') + C(48, 13, 2.2, '#8a6a30') + R(18, 18, 28, 4, '#342418')
              + R(18, 28, 28, 20, '#e8a060') + C(32, 42, 7, '#e26e28') + Pa('M18,48 L18,40 L24,40 L26,36 L34,36 L36,44 L46,44 L46,48 Z', '#342418'),
    # Brimstone: a red digit in a stone well over flames
    'brimstone': Pa('M8,58 Q12,40 18,46 Q20,28 28,38 Q32,20 38,36 Q44,26 46,44 Q52,38 56,58 Z', '#fa7814', '#d21e14', 2)
                 + R(14, 8, 36, 30, '#5a4e42', '#141010', 2.5, 2) + R(18, 12, 28, 22, '#2a221c') + Pa('M26,16 L38,16 L30,30', stroke='#d21e14', sw=4.5),
    # Barrow: a silver lozenge compass mark over a dark ridge, with three vital bars
    'barrow': R(4, 4, 56, 56, '#141a24', '#ced2d4', 2.5, 6) + Pa('M32,10 L42,24 L32,38 L22,24 Z', 'none', '#ced2d4', 2.5) + C(32, 24, 3, '#ced2d4')
              + R(12, 44, 40, 3, '#46964f') + R(12, 49, 40, 3, '#b02822') + R(12, 54, 40, 3, '#3c6ec8'),
    # Ringfall: a ring arcing up over a horizon with a shield bar
    'ringfall': C(32, 32, 28, '#5a8ca0') + Pa('M6,40 Q32,-4 58,40', stroke='#e8f6ff', sw=4) + R(4, 42, 56, 18, '#5c6e44', rx=0)
                + ''.join(Pa(f'M{8 + i * 10},14 L{11 + i * 10},8 L{17 + i * 10},8 L{14 + i * 10},14 Z', '#5aaaff') for i in range(5)),
    # Covert: a gold-bezel watch face with a red laser dot
    'covert': C(32, 32, 27, '#8a6e32') + C(32, 32, 24, '#d4b05a') + C(32, 32, 19, '#141416') + R(20, 26, 24, 13, '#a8c080', rx=2)
              + C(44, 18, 3, '#e61e1e'),
    # Ledger: a leather journal with a red title card and a pencil line
    'ledger': R(10, 6, 44, 52, '#64402a', '#2a1a10', 2.5, 4) + R(16, 10, 36, 44, '#efe7d2', rx=1) + R(20, 16, 22, 7, '#a81a16')
              + Pa('M20,34 L28,28 L34,32 L42,24 L48,30', stroke='#6e6860', sw=2) + Pa('M20,44 L46,44', stroke='#6e6860', sw=1.5),
    # Timegate: a brass clock face over a blue swirl
    'timegate': C(32, 32, 28, '#141a3c') + Pa('M10,32 A22,22 0 0,1 54,32', stroke='#4682f0', sw=3) + Pa('M14,40 A18,18 0 0,0 50,40', stroke='#6edce6', sw=2)
                + C(32, 32, 15, '#f0e4c4', '#c8963c', 3) + Pa('M32,32 L32,22 M32,32 L39,35', stroke='#2a1e12', sw=2.5),
    # Hilltop: a round green hill under a sky with a red berry
    'hilltop': R(4, 4, 56, 56, '#6ebefa', INK, 3, 12) + Pa('M6,58 L6,46 A20,20 0 0,1 46,46 L46,58 Z', '#50be46', INK, 3)
               + C(46, 18, 7, '#e63232', INK, 2.5) + C(44, 16, 2, '#ffffff'),
    # Belfry: a stained-glass rose window in gilt
    'belfry': C(32, 32, 28, '#d6ac50') + C(32, 32, 24, '#120c18') + ''.join(C(32 + 13 * math.cos(math.radians(45 * k)), 32 + 13 * math.sin(math.radians(45 * k)), 6, ['#6e3caa', '#aa1428', '#3250be', '#c89628'][k % 4]) for k in range(8))
              + C(32, 32, 6, '#f4dc9a'),
    # Gaslamp: an amber gas lamp in an iron cage against a pale moon
    'gaslamp': C(40, 22, 18, '#e8e2c8') + R(30, 30, 4, 30, '#141416') + Pa('M22,14 L42,14 L39,34 L25,34 Z', '#f0aa50', '#141416', 3)
               + Pa('M20,14 L32,4 L44,14 Z', '#141416'),
    # Alert: a red exclamation over a cyan radar grid
    'alert': R(4, 4, 56, 56, '#0e141c', '#5adce6', 2.5, 3) + Pa('M18,4 L18,60 M32,4 L32,60 M46,4 L46,60 M4,18 L60,18 M4,32 L60,32 M4,46 L60,46', stroke='#5adce6', sw=1, op=0.35)
             + R(28, 12, 8, 26, '#dc1e24', rx=2) + R(28, 44, 8, 8, '#dc1e24', rx=2),
    # Testbed: a white sign with a blue and an orange opening
    'testbed': R(6, 4, 52, 56, '#f4f6f6', '#18181a', 2.5, 4) + Pa('M20,16 m-7,0 a7,12 0 1,0 14,0 a7,12 0 1,0 -14,0', 'none', '#288cf0', 3.5)
               + Pa('M44,16 m-7,0 a7,12 0 1,0 14,0 a7,12 0 1,0 -14,0', 'none', '#fa8c1e', 3.5) + R(12, 40, 40, 4, '#18181a') + R(12, 48, 26, 4, '#9a9c9e'),
    # Fortune: an old map with a dashed route to a red X
    'fortune': Pa('M6,10 L58,6 L56,58 L8,56 Z', '#e8d4a8', '#5a3a22', 2.5) + Pa('M14,48 Q24,30 34,36 T50,18', stroke='#a81e1a', sw=2.4, op=1) + Pa('M44,12 L54,22 M54,12 L44,22', stroke='#a81e1a', sw=3)
               + Pa('M14,30 L22,18 L30,30 Z', 'none', '#5a3a22', 1.8),
    # Pilgrim: a red scarf streaming from a small robed figure on a dune, with a beam of light
    'pilgrim': R(4, 4, 56, 56, '#f0b070', rx=10) + R(44, 4, 3, 32, '#fff8dc') + Pa('M4,46 Q32,34 60,44 L60,60 L4,60 Z', '#d08848')
               + Pa('M18,42 L24,24 L30,42 Z', '#7a1e22') + Pa('M25,26 Q38,22 54,28', stroke='#b02428', sw=3.5),
    # Gelworks: three gel drops, blue, orange and white, over a seventies stripe
    'gelworks': R(4, 44, 56, 4, '#d6a832') + R(4, 48, 56, 4, '#fa821e') + R(4, 52, 56, 4, '#6e4628')
                + Pa('M14,8 C17,14 22,18 22,24 A8,8 0 0,1 6,24 C6,18 11,14 14,8 Z', '#2882e6', INK, 2) + Pa('M32,12 C35,18 40,22 40,28 A8,8 0 0,1 24,28 C24,22 29,18 32,12 Z', '#fa821e', INK, 2)
                + Pa('M50,8 C53,14 58,18 58,24 A8,8 0 0,1 42,24 C42,18 47,14 50,8 Z', '#f0f0ec', INK, 2),
    # Bonfire: a sword driven into a small fire
    'bonfire': C(32, 50, 20, '#ec8232', op=0.3) + Pa('M20,56 Q24,40 28,48 Q30,30 34,46 Q38,36 44,56 Z', '#ec8232') + R(30, 10, 4, 40, '#9a9a9a') + R(24, 12, 16, 3, '#3a3632')
               + R(4, 54, 56, 6, '#4a4640', rx=3),
    # Curtaincall: red curtains drawn back from a stage with a bolted block
    'curtaincall': R(4, 4, 56, 56, '#78c8f0', rx=4) + Pa('M4,4 L20,4 Q14,30 18,60 L4,60 Z', '#be1e28') + Pa('M60,4 L44,4 Q50,30 46,60 L60,60 Z', '#be1e28')
                   + R(4, 4, 56, 8, '#be1e28') + R(24, 22, 16, 16, '#f0963c', '#241818', 2.5, 2) + ''.join(R(4 + i * 8, 52, 8, 8, '#241818' if i % 2 else '#f8f4e8') for i in range(7)),
    # Swarm: a console screen with purple creep and a green readout
    'swarm': R(4, 4, 56, 56, '#2a3034', '#0a0c0e', 3, 4) + R(10, 10, 44, 26, '#061008') + R(14, 16, 22, 4, '#5ae66e') + R(14, 24, 30, 4, '#3aa04a')
             + C(40, 48, 12, '#965aa0') + C(28, 52, 8, '#5a2864'),
    # Pitlane: a start-light gantry over a red-and-white kerb
    'pitlane': R(10, 6, 44, 18, '#1a1a1e', rx=4) + C(20, 15, 5, '#e62828') + C(32, 15, 5, '#fac81e') + C(44, 15, 5, '#3cc846')
               + ''.join(R(4 + i * 8, 40, 8, 8, '#dc2828' if i % 2 == 0 else '#fafafa') for i in range(7)) + R(4, 48, 56, 10, '#5a5a64'),
    # Augment: a body diagram in cyan with an amber torso
    'augment': R(4, 4, 56, 56, '#0e1420', '#6ed2e6', 2, 3) + C(32, 14, 6, '#5ac86e') + Pa('M24,22 L40,22 L38,40 L26,40 Z', '#f0aa32') + Pa('M22,22 L16,38 M42,22 L48,38', stroke='#5ac86e', sw=3)
               + Pa('M28,42 L26,56 M36,42 L38,56', stroke='#5ac86e', sw=3),
    # Starfarer: a cyan hologram planet over a brass emitter
    'starfarer': R(4, 4, 56, 56, '#0a1020', '#c4a660', 2.5, 6) + Pa('M24,52 L14,26 L50,26 L40,52 Z', '#6edce6', op=0.25) + C(32, 24, 11, '#6edce6', op=0.4) + C(32, 24, 11, 'none', '#bff4fa', 1.6)
                 + Pa('M16,26 Q32,34 48,22', stroke='#bff4fa', sw=1.2) + R(22, 50, 20, 6, '#c4a660', rx=2),
    # Aria: a gilt medallion with a music note on velvet
    'aria': C(32, 32, 28, '#dcb45a') + C(32, 32, 23, '#82142a') + Pa('M28,42 L28,16 L42,12 L42,36', stroke='#f8e4b8', sw=3)
            + C(24, 43, 5, '#f8e4b8') + C(38, 37, 5, '#f8e4b8'),
    # Precinct: four thick daubs of paint, one in each colour of the mind
    'precinct': R(4, 4, 56, 56, '#e8e0cc', rx=6) + Pa('M8,16 Q30,8 54,14 L54,22 Q30,18 8,24 Z', '#468cbe') + Pa('M8,28 Q30,24 56,30 L54,36 Q30,32 10,38 Z', '#785ab4')
                + Pa('M10,40 Q30,38 54,42 L52,48 Q30,46 8,50 Z', '#c84650') + Pa('M12,52 Q30,50 50,54 L50,58 Q30,56 12,58 Z', '#dcb43c'),
    # Moth: a fine-line moth on slate
    'moth': R(4, 4, 56, 56, '#1e2424', rx=6) + Pa('M32,30 C24,10 6,12 8,28 C10,36 24,34 32,30 C40,34 54,36 56,28 C58,12 40,10 32,30 Z', '#96c8d2', '#dcd6c4', 1.6, 0.6)
            + Pa('M32,30 C22,34 14,48 26,50 C30,48 32,40 32,30 C32,40 34,48 38,50 C50,48 42,34 32,30 Z', '#beb4d2', '#dcd6c4', 1.6, 0.5) + R(30, 22, 4, 26, '#dcd6c4', rx=2),
    # Encore: five note gems on a dark highway
    'encore': Pa('M22,4 L42,4 L58,60 L6,60 Z', '#1e1c24') + C(14, 52, 5, '#3cc850') + C(23, 44, 4.6, '#e63232') + C(32, 34, 4.2, '#fad228') + C(41, 24, 3.8, '#3278f0') + C(49, 14, 3.4, '#fa8c1e'),
    # Kickflip: a skateboard deck covered in stickers
    'kickflip': Pa('M8,22 Q8,14 16,14 L48,14 Q56,14 56,22 L56,42 Q56,50 48,50 L16,50 Q8,50 8,42 Z', '#222224') + R(14, 20, 14, 10, '#f03c8c', rx=2) + R(32, 26, 16, 10, '#aae628', rx=2)
                + R(18, 36, 12, 8, '#3caaf0', rx=2) + C(16, 54, 4, '#f03c8c') + C(48, 54, 4, '#f03c8c'),
    # Sanctum: a red life orb and a blue mana orb in carved stone
    'sanctum': R(4, 18, 56, 40, '#3c3834', '#c8aa64', 2, 3) + C(18, 32, 12, '#0a0808', '#c8aa64', 2) + Pa('M7,34 Q18,30 29,34 A11,11 0 0,1 7,34 Z', '#b41414')
               + C(46, 32, 12, '#0a0808', '#c8aa64', 2) + Pa('M35,30 Q46,26 57,30 A11,11 0 0,1 35,30 Z', '#1e32be'),
    # Cascade: an orange hazard-suit badge over hazard tape
    'cascade': R(4, 44, 56, 14, '#f0c828') + ''.join(Pa(f'M{4 + i * 10},58 L{9 + i * 10},58 L{15 + i * 10},44 L{10 + i * 10},44 Z', '#1a1a1a') for i in range(6))
               + R(14, 6, 36, 34, '#e26e1e', '#3a2a20', 2.5, 6) + Pa('M24,32 L32,14 L40,32 M27,26 L37,26', stroke='#ffffff', sw=3),
    # Crateyard: a stack of wooden crates with a stencilled A
    'crateyard': R(6, 30, 26, 26, '#aa7846', '#6e4a28', 2.5) + R(32, 30, 26, 26, '#aa7846', '#6e4a28', 2.5) + R(19, 6, 26, 24, '#aa7846', '#6e4a28', 2.5)
                 + Pa('M8,32 L30,54 M30,32 L8,54', stroke='#6e4a28', sw=1.6) + Pa('M26,24 L32,10 L38,24 M28,19 L36,19', stroke='#dc3c28', sw=2.6),
    # Static: a pocket radio with a red dial needle in fog
    'static': R(4, 4, 56, 56, '#b8b8b2', rx=4) + R(14, 10, 36, 46, '#3a3632', '#1a1816', 2.5, 5) + ''.join(C(20 + (i % 4) * 8, 18 + (i // 4) * 7, 2, '#0a0908') for i in range(12))
              + R(18, 42, 28, 8, '#d8d0b8') + R(30, 42, 2, 8, '#aa1414'),
    # Downpour: rain falling on a stone wall with a little window of sunny sea
    'downpour': R(4, 4, 56, 56, '#4a4e54', rx=4) + R(30, 10, 24, 18, '#5aa8dc') + R(30, 22, 24, 6, '#2e86c0') + R(30, 26, 24, 2, '#e6d4a8')
                + ''.join(Pa(f'M{8 + i * 9},{8 + (i % 3) * 14} L{5 + i * 9},{18 + (i % 3) * 14}', stroke='#c8dcf0', sw=1.6) for i in range(6)) + R(4, 46, 56, 14, '#5c6064'),
    # Marionette: a puppet control bar with strings on black, and a red rose
    'marionette': R(4, 4, 56, 56, '#0c0b0a', rx=4) + R(14, 14, 36, 4, '#8a6a44') + R(30, 8, 4, 16, '#8a6a44') + ''.join(R(16 + i * 8, 18, 0.8, 22 + (i % 2) * 6, '#e8e2d6') for i in range(5))
                  + C(44, 48, 7, '#a8141e') + Pa('M44,48 m-3,0 a3,3 0 1,1 6,0', stroke='#5a0a10', sw=1.2),
    # Snowglobe: a glass snow globe with a cabin, on a black base
    'snowglobe': C(32, 28, 22, '#e8eef2', INK, 2.5) + Pa('M22,34 L32,24 L42,34 Z', '#3a3632') + R(25, 33, 14, 9, '#3a3632') + R(16, 46, 32, 12, '#1e1814', rx=2)
                 + C(24, 18, 1.6, '#ffffff') + C(38, 16, 1.4, '#ffffff') + C(30, 12, 1.4, '#ffffff'),
    # Vigilante: a dark skyline with one building on fire
    'vigilante': R(4, 4, 56, 56, '#0e141c', rx=4) + R(8, 30, 10, 30, '#2a3444') + R(20, 22, 10, 38, '#2a3444') + R(44, 26, 12, 34, '#2a3444')
                 + R(32, 34, 10, 26, '#2a3444') + Pa('M32,34 Q34,24 37,18 Q40,26 42,34 Z', '#f06e1e') + R(10, 36, 3, 3, '#ffc86e') + R(23, 28, 3, 3, '#ffc86e'),
    # Successor: a sepia oval cameo with a lantern string
    'successor': Pa('M6,14 Q32,24 58,14', stroke='#6e5032', sw=1.4) + C(16, 19, 3, '#be3228') + C(32, 22, 3, '#f0e6c8') + C(48, 19, 3, '#468246')
                 + Pa('M32,58 m-14,-14 a14,16 0 1,0 28,0 a14,16 0 1,0 -28,0', '#c8a660') + Pa('M32,54 m-10,-10 a10,12 0 1,0 20,0 a10,12 0 1,0 -20,0', '#c4a070'),
    # Spiral: a black spiral on an orange-red field
    'spiral': R(4, 4, 56, 56, '#e25028', rx=2) + C(32, 32, 22, '#f6f2ea') + Pa('M32,32 ' + ' '.join(f'L{32 + (i / 60) * 18 * math.cos(i / 60 * 4.2 * math.pi):.1f},{32 + (i / 60) * 18 * math.sin(i / 60 * 4.2 * math.pi):.1f}' for i in range(1, 61)), stroke='#121010', sw=3),
    # Verdict: twelve chairs round a long table
    'verdict': R(4, 4, 56, 56, '#aab69c', rx=4) + R(16, 22, 32, 20, '#6e4a2c', '#4a2e18', 1.5) + ''.join(R(16 + i * 8, 14, 6, 5, '#3a2a1c') + R(16 + i * 8, 45, 6, 5, '#3a2a1c') for i in range(4))
               + R(8, 29, 5, 6, '#3a2a1c') + R(51, 29, 5, 6, '#3a2a1c') + R(20, 26, 8, 5, '#f6f4ea') + R(36, 26, 8, 5, '#aa2822'),
    # Beacon: a chain of peaks with signal fires
    'beacon': R(4, 4, 56, 56, '#2a2e44', rx=4) + Pa('M4,50 L16,30 L26,44 L36,24 L48,42 L60,28 L60,60 L4,60 Z', '#6a6e7a') + Pa('M13,30 Q16,22 19,30 Z', '#fa8c28')
              + Pa('M33,24 Q36,15 39,24 Z', '#fa8c28') + Pa('M57,28 Q60,20 60,28 Z', '#fa8c28') + R(4, 52, 56, 8, '#e8e6e0'),
    # Remembrance: a single candle on grey, with one red thread
    'remembrance': R(4, 4, 56, 56, '#1e1e1e', rx=2) + R(26, 30, 12, 26, '#d8d4c8') + Pa('M29,30 Q30,20 32,14 Q34,20 35,30 Z', '#ffe296') + C(32, 22, 10, '#fac86e', op=0.25)
                   + Pa('M10,50 L22,46', stroke='#aa1e22', sw=2),
    # Greenhill: a round green door in a grassy hill with a gold ring above
    'greenhill': R(4, 4, 56, 56, '#8cc4e6', rx=10) + Pa('M4,60 L4,40 Q32,14 60,40 L60,60 Z', '#6ea044') + C(32, 46, 11, '#7a5030') + C(32, 46, 9, '#286440') + C(32, 46, 2, '#d2aa46')
                 + C(46, 16, 6, 'none', '#e6be3c', 2.5),
    # Dimenovel: a worn yellow paperback with a red title box
    'dimenovel': R(10, 4, 44, 56, '#e6c86e', '#181412', 2, 2) + R(14, 8, 36, 14, '#c4241e', '#181412', 1.5) + C(32, 40, 10, '#fad25a', op=0.6) + R(24, 38, 16, 10, '#3a2a1e')
                 + C(46, 52, 5, '#f4e6c4', '#181412', 1.2),
    # Tatami: a paper screen with a little red kettle
    'tatami': R(4, 4, 56, 56, '#f4f0e2', '#8a6a44', 2.5) + Pa('M18,4 L18,44 M32,4 L32,44 M46,4 L46,44 M4,18 L60,18 M4,32 L60,32', stroke='#8a6a44', sw=1.5)
              + R(4, 44, 56, 16, '#d4c690') + Pa('M30,58 m-10,0 a10,7 0 1,1 20,0 Z', '#c42822') + Pa('M40,54 L48,48', stroke='#c42822', sw=3),
    # Standoff: three black figures in a circle on a scorching orange sun
    'standoff': C(32, 32, 28, '#e89c3c') + C(32, 34, 18, 'none', '#18120e', 2) + C(32, 14, 4, '#18120e') + C(16, 42, 4, '#18120e') + C(48, 42, 4, '#18120e')
                + C(32, 34, 6, '#c8a050'),
    # Riders: a green banner with a white running horse on a pole
    'riders': R(10, 6, 4, 54, '#4a3018') + Pa('M14,8 L54,8 L54,40 L34,34 L14,40 Z', '#286432') + Pa('M22,26 Q30,16 42,20 L46,16 L44,24 Q36,30 24,30 Z', '#f0ece0'),
    # Chateau: gilt organ pipes in a deco arch
    'chateau': Pa('M8,60 L8,24 Q32,0 56,24 L56,60 Z', '#5a3822', '#c8a65a', 2.5) + ''.join(R(14 + i * 8, 52 - (10 + (i % 3) * 8), 5, 10 + (i % 3) * 8, '#e6c878') for i in range(5))
               + R(12, 52, 40, 6, '#286e6e'),
    # Feather: a white feather drifting over a chocolate
    'feather': R(4, 4, 56, 56, '#96c8ec', rx=10) + Pa('M10,34 Q24,12 50,16 Q34,34 10,34 Z', '#fafaf8') + Pa('M8,36 L50,16', stroke='#b4b8bc', sw=1.5)
               + C(40, 48, 8, '#f0e2c8') + C(40, 48, 6, '#543220'),
    # Soapbar: a bar of pink soap
    'soapbar': R(4, 4, 56, 56, '#22261e', rx=4) + R(8, 18, 48, 30, '#d8849c', rx=12) + R(10, 16, 44, 28, '#f8b8c8', rx=11) + R(16, 22, 32, 16, 'none', '#e898ac', 2, 6),
    # Scaffold: a black launch-tower lattice over a red circus drum
    'scaffold': R(4, 4, 56, 56, '#f4f4f2', rx=2) + Pa('M20,50 L28,6 M44,50 L36,6 M22,40 L42,40 M24,28 L40,28 M26,16 L38,16 M22,40 L40,28 M42,40 L24,28 M24,28 L38,16 M40,28 L26,16', stroke='#101010', sw=1.6)
                + R(8, 46, 16, 12, '#b41e1e') + Pa('M16,46 m-8,0 a8,2.5 0 1,0 16,0 a8,2.5 0 1,0 -16,0', '#f4f2ec'),
    # Dreamfold: an impossible staircase and a brass spinning top
    'dreamfold': R(4, 4, 56, 56, '#1c222c', rx=4) + R(8, 42, 10, 14, '#465466') + R(18, 34, 10, 22, '#56667a') + R(28, 26, 10, 30, '#6a7a8e') + R(38, 18, 10, 38, '#7e8ea2')
                 + Pa('M50,52 L42,42 Q42,36 50,36 Q58,36 58,42 Z', '#bea064') + R(49, 28, 2, 8, '#8a6e3a'),
    # Intertitle: a black title card in a double silver frame with a diamond
    'intertitle': R(4, 8, 56, 48, '#131312', '#c4c4be', 2) + R(10, 14, 44, 36, 'none', '#c4c4be', 1, op=0.6) + Pg([(32, 24), (38, 32), (32, 40), (26, 32)], 'none', '#ecebe2', 2),
    # Redsauce: a white plate of sauce on gingham
    'redsauce': R(4, 4, 56, 56, '#f6eee0', rx=6) + ''.join(R(4 + (i % 4) * 14, 4 + (i // 4) * 14, 7, 7, '#c42424', op=0.8) for i in range(16))
                + C(32, 32, 18, '#fbf8f0', '#d4aa50', 2) + C(32, 32, 10, '#c42a24'),
    # Wormhole: a black sphere with a lensed amber ring
    'wormhole': R(4, 4, 56, 56, '#060607', rx=10) + C(32, 30, 18, 'none', '#f0aa5a', 4) + Pa('M6,34 Q32,44 58,34', stroke='#ffe2b4', sw=4) + C(32, 32, 10, '#000000'),
    # Doorframe: a dark doorway onto a red butte under blue sky
    'doorframe': R(4, 4, 56, 56, '#2c1c10', rx=2) + R(18, 10, 28, 46, '#96c4e0') + Pg([(18, 56), (18, 36), (24, 30), (34, 30), (36, 42), (46, 42), (46, 56)], '#be542c') + R(18, 48, 28, 8, '#e6c890'),
    # Ward: a white paper cup on mint tile
    'ward': R(4, 4, 56, 56, '#b0d4be', rx=4) + Pa('M4,24 L60,24 M4,42 L60,42 M22,4 L22,60 M42,4 L42,60', stroke='#8cb49e', sw=1.5) + Pg([(20, 18), (44, 18), (40, 50), (24, 50)], '#fafaf4', '#7a8684', 2),
    # Scrawl: struck-through tally marks on yellowed paper
    'scrawl': R(4, 4, 56, 56, '#ece4c8', rx=2) + ''.join(Pa(f'M{16 + i * 8},16 L{17 + i * 8},48', stroke='#1e2234', sw=3) for i in range(4)) + Pa('M10,40 L52,22', stroke='#8c3c28', sw=3),
    # Lamppost: a yellow umbrella under a glowing lamp
    'lamppost': R(4, 4, 56, 56, '#141a30', rx=12) + C(46, 16, 10, '#ffe4a0', op=0.4) + R(44, 14, 4, 42, '#0c0e16') + R(41, 11, 10, 8, '#ffe4a0')
                + Pa('M8,36 Q22,12 36,36 Z', '#f8cc28') + Pa('M22,36 L22,52 Q22,56 18,54', stroke='#e8e4d8', sw=2.5),
    # Wingbell: a gold bell with a holly bow on night blue
    'wingbell': R(4, 4, 56, 56, '#141a2c', rx=8) + Pa('M14,46 Q17,40 18,30 Q19,14 32,14 Q45,14 46,30 Q47,40 50,46 Z', '#e4ba5a') + C(32, 50, 4, '#8a6a28')
                + Pg([(32, 14), (22, 6), (24, 16)], '#b4242c') + Pg([(32, 14), (42, 6), (40, 16)], '#b4242c'),
    # Mothwing: an amber moth on pale grey-blue
    'mothwing': R(4, 4, 56, 56, '#d6dee4', rx=6) + Pa('M32,26 Q14,10 8,30 Q20,34 32,30 Z', '#c4965a') + Pa('M32,26 Q50,10 56,30 Q44,34 32,30 Z', '#c4965a')
                + Pa('M32,30 Q18,34 22,46 Q30,42 32,32 Z', '#a87a44') + Pa('M32,30 Q46,34 42,46 Q34,42 32,32 Z', '#a87a44') + R(30, 20, 4, 24, '#3c2a1c', rx=2),
    # Rainbanner: an ink banner on a pole in slanting rain, with a red seal
    'rainbanner': R(4, 4, 56, 56, '#2a2a28', rx=2) + ''.join(Pa(f'M{10 + i * 10},6 L{6 + i * 10},20', stroke='#9a988e', sw=1.4) for i in range(5)) + R(20, 10, 3, 48, '#6a5a44')
                  + R(23, 14, 18, 34, '#e8e4d8') + R(23, 14, 18, 16, '#1c1c1a') + R(44, 44, 10, 10, '#b02820', rx=1),
    # Routine: a cream stove knob on teal tile
    'routine': R(4, 4, 56, 56, '#5e9a94', rx=4) + Pa('M4,22 L60,22 M4,42 L60,42 M22,4 L22,60 M42,4 L42,60', stroke='#e8e0cc', sw=1.5) + C(32, 32, 15, '#f0e8d6', '#786450', 2) + R(30, 18, 4, 12, '#5c3e28', rx=2),
    # Furlough: a compass rose on khaki canvas
    'furlough': R(4, 4, 56, 56, '#5a5c48', rx=4) + C(32, 32, 20, '#efe8d4', '#aa8c50', 3) + Pg([(32, 14), (36, 32), (32, 50), (28, 32)], '#3a3c30') + Pg([(32, 14), (36, 32), (28, 32)], '#8a2a1c'),
    # Mercy: a wooden spool on green linoleum with a rising light
    'mercy': R(4, 4, 56, 56, '#84b08c', rx=6) + C(46, 14, 6, '#ffe68c', op=0.35) + C(46, 14, 2.5, '#fff0b4') + R(18, 26, 26, 28, '#e8dcb8') + R(14, 22, 34, 6, '#96683c', rx=2) + R(14, 52, 34, 6, '#96683c', rx=2),
    # Upriver: a black palm against an orange sun
    'upriver': R(4, 4, 56, 56, '#d85a1e', rx=2) + C(36, 34, 16, '#f8b450') + R(4, 50, 56, 10, '#100a06') + Pa('M18,52 Q20,34 24,18', stroke='#100a06', sw=3)
               + Pa('M24,18 Q34,14 42,22 M24,18 Q14,14 8,24 M24,18 Q28,8 36,8 M24,18 Q18,8 10,10', stroke='#100a06', sw=2.5),
    # Darkroom: little painted houses stacked on a sunny hill
    'darkroom': R(4, 4, 56, 56, '#f6c43c', rx=4) + R(8, 40, 14, 16, '#ce6032') + R(22, 34, 14, 22, '#28aaaa') + R(36, 42, 12, 14, '#ec7896') + R(48, 36, 10, 20, '#96be3c')
                + R(12, 26, 14, 14, '#28aaaa') + R(30, 20, 14, 14, '#ce6032') + R(13, 44, 4, 4, '#3a2010') + R(27, 40, 4, 4, '#3a2010'),
    # Gladheart: a cypress on a golden hill under a Tuscan sky
    'gladheart': R(4, 4, 56, 56, '#9cc8e0', rx=10) + Pa('M4,48 Q32,28 60,46 L60,60 L4,60 Z', '#e0bc6c') + Pa('M38,10 Q44,26 41,40 L35,40 Q32,26 38,10 Z', '#32502f') + C(18, 18, 6, '#fff0c0'),
    # Nightshift: a lit cab roof light with neon streaks on wet black
    'nightshift': R(4, 4, 56, 56, '#121014', rx=3) + R(12, 18, 40, 16, '#f4c41e', rx=4) + R(12, 30, 40, 4, '#28262a') + R(14, 42, 3, 14, '#e6328c') + R(24, 46, 3, 10, '#32c8c8') + R(36, 40, 3, 16, '#e62828') + R(46, 46, 3, 10, '#e6328c'),
    # Quicksilver: a chrome bead under a red target bracket
    'quicksilver': R(4, 4, 56, 56, '#2a303c', rx=6) + C(32, 34, 16, '#b8c2d0') + C(26, 28, 5, '#ffffff', op=0.9) + Pa('M10,10 L10,18 M10,10 L18,10 M54,10 L54,18 M54,10 L46,10 M10,54 L10,46 M10,54 L18,54 M54,54 L54,46 M54,54 L46,54', stroke='#ff3a2a', sw=2.5),
    # Twinsun: two suns over a dune with a white dome
    'twinsun': R(4, 4, 56, 56, '#f4e2c0', rx=6) + C(24, 22, 9, '#ffe08a') + C(42, 28, 6, '#fa9650') + Pa('M4,46 Q24,34 44,42 Q52,44 60,40 L60,60 L4,60 Z', '#d8b480') + Pa('M10,50 A10,10 0 0,1 30,50 Z', '#ece6d8'),
    # Clocktower: a clock face struck by a lightning bolt
    'clocktower': R(4, 4, 56, 56, '#28143a', rx=4) + C(30, 36, 18, '#f6f0dc', '#c8a85a', 3) + Pa('M30,36 L30,24 M30,36 L38,40', stroke='#2a2228', sw=2.5)
                  + Pg([(44, 4), (36, 18), (42, 18), (34, 32), (50, 14), (44, 14), (50, 4)], '#ffec6e'),
    # Pasteup: crooked pasted posters on a grey wall
    'pasteup': R(4, 4, 56, 56, '#8a8880', rx=2) + Pg([(8, 12), (32, 10), (34, 40), (10, 42)], '#e0d8c4') + Pg([(28, 18), (54, 20), (52, 54), (26, 52)], '#b04c3c') + R(32, 28, 16, 4, '#ece6d4'),
    # Bathhouse: red paper lanterns on a cord over teal night water
    'bathhouse': R(4, 4, 56, 56, '#14262e', rx=8) + Pa('M4,14 Q32,22 60,14', stroke='#8a5a3a', sw=1.5) + ''.join(R(9 + i * 16, 18, 12, 18, '#d23228', rx=6) for i in range(3)) + R(4, 46, 56, 14, '#1e5a64'),
    # Nocturne: ivory and ebony keys under a red felt strip
    'nocturne': R(4, 4, 56, 56, '#f4eedc', rx=3) + R(4, 4, 56, 8, '#781e24', rx=3) + ''.join(R(4 + i * 11, 12, 0.8, 48, '#8a8478') for i in range(1, 5)) + ''.join(R(11 + i * 11, 12, 7, 28, '#181616') for i in (0, 1, 3)),
    # Layover: a Moorish arch framing a foggy beacon, with a zellige star
    'layover': R(4, 4, 56, 56, '#2a2622', rx=6) + Pa('M14,60 L14,30 Q14,12 32,8 Q50,12 50,30 L50,60', '#6a6c70', '#c8c2b4', 3) + C(32, 44, 3, '#ff5040') + R(18, 50, 28, 4, '#a8a8a8', op=0.5),
    # Wheatfield: golden ears of wheat on a dusky sky
    'wheatfield': R(4, 4, 56, 56, '#e8a860', rx=3) + R(4, 40, 56, 20, '#c89a4a') + ''.join(Pa(f'M{14 + i * 12},58 Q{15 + i * 12},40 {18 + i * 12},22', stroke='#f0ce78', sw=2) + ''.join(C(18 + i * 12 - 1 + k * 0.3, 24 + k * 5, 3, '#f0ce78') for k in range(3)) for i in range(4)),
    # Vacancy: a red diamond key fob on a hook
    'vacancy': R(4, 4, 56, 56, '#18181a', rx=2) + C(32, 12, 4, 'none', '#c8aa5a', 2) + R(31, 16, 2, 10, '#c8aa5a') + Pg([(32, 26), (48, 42), (32, 58), (16, 42)], '#c82832') + R(26, 40, 12, 4, '#ece6d4'),
    # Telephoto: a viewfinder crosshair over a brick wall of windows
    'telephoto': R(4, 4, 56, 56, '#9a5640', rx=3) + ''.join(R(8 + (i % 3) * 17, 8 + (i // 3) * 17, 12, 12, '#ffd682' if i in (1, 4, 6) else '#3a3436') for i in range(9))
                 + C(32, 32, 14, 'none', '#141414', 3) + Pa('M18,32 L46,32 M32,18 L32,46', stroke='#141414', sw=1.5),
    # Firefly: a red tin of fruit drops under a glowing firefly
    'firefly': R(4, 4, 56, 56, '#12262c', rx=8) + C(46, 14, 7, '#d2f06e', op=0.3) + C(46, 14, 2.5, '#e6ff96') + Pa('M8,42 A24,10 0 0,1 56,42 L56,48 A24,10 0 0,1 8,48 Z', '#be3c32')
               + C(22, 42, 4, '#f09632') + C(32, 40, 4, '#6ebe5a') + C(42, 42, 4, '#e6d24a'),
    # Courtship: a rose wax seal on an ivory letter
    'courtship': R(6, 12, 52, 40, '#fbf6ec', '#c8aa64', 2) + Pa('M6,12 L32,34 L58,12', stroke='#c8aa64', sw=1.5) + C(32, 34, 9, '#962832') + C(32, 34, 5, 'none', '#6e1c24', 1),
    # Northlight: a brass dial under green aurora
    'northlight': R(4, 4, 56, 56, '#0a1020', rx=6) + Pa('M4,18 Q20,8 32,16 T60,14', stroke='#5ae6a0', sw=3) + Pa('M4,24 Q20,16 32,22 T60,20', stroke='#966ee0', sw=2)
                  + C(32, 42, 14, '#c8a050') + C(32, 42, 11, '#f2eadc') + Pa('M32,42 L38,33', stroke='#2a1e14', sw=2),
    # Improbable: a friendly purple gadget with a lime screen on a striped towel
    'improbable': ''.join(R(4, 4 + i * 11.2, 56, 11.2, c) for i, c in enumerate(['#f05a8c', '#faa032', '#aae63c', '#28b4be', '#46285a'])) + R(12, 12, 40, 40, '#46285a', rx=8) + R(17, 17, 30, 20, '#c8ff6e', rx=3) + C(24, 44, 3, '#f05a8c') + C(40, 44, 3, '#faa032'),
    # Bluefire: a stone goblet burning blue
    'bluefire': R(4, 4, 56, 56, '#12141c', rx=4) + Pa('M32,6 Q44,18 38,30 L26,30 Q20,18 32,6 Z', '#4696ff') + Pa('M32,14 Q37,22 34,30 L30,30 Q27,22 32,14 Z', '#c8e6ff')
                + Pa('M18,30 L46,30 Q44,44 36,46 L35,52 L42,56 L22,56 L29,52 L28,46 Q20,44 18,30 Z', '#6e6e76'),
    # Knothole: a pocket watch in an oak's knothole
    'knothole': R(4, 4, 56, 56, '#6e5036', rx=3) + Pa('M20,8 L20,56 M44,10 L44,54', stroke='#4e3622', sw=2) + C(32, 32, 18, '#2a1a0e') + C(32, 30, 10, '#c8b48c') + C(32, 30, 7.5, '#f4eedc') + Pa('M32,30 L32,24 M32,30 L36,32', stroke='#2a2016', sw=1.5),
    # Honeypot: a honey pot in pencil and watercolour
    'honeypot': R(4, 4, 56, 56, '#faf4e4', rx=10) + Pa('M18,20 Q10,36 18,54 L46,54 Q54,36 46,20 Z', '#ecaa32', '#5a544c', 2) + R(15, 14, 34, 7, '#c8965a', '#5a544c', 1.5) + R(23, 32, 18, 11, '#faf4e4', '#5a544c', 1.2),
    # Overseen: a watching eye over a red rule
    'overseen': R(4, 4, 56, 56, '#242526', rx=1) + Pa('M8,30 Q32,10 56,30 Q32,50 8,30 Z', '#d8d8d0') + C(32, 30, 9, '#5a5e5a') + C(32, 30, 4, '#0c0c0c') + R(4, 50, 56, 6, '#c81e1e'),
    # Wintergate: a lamp burning among snowy firs
    'wintergate': R(4, 4, 56, 56, '#5a6e8c', rx=4) + R(4, 48, 56, 12, '#f4f8fc') + Pg([(14, 14), (22, 48), (6, 48)], '#2e4a42') + Pg([(50, 18), (58, 48), (42, 48)], '#2e4a42')
                  + R(31, 26, 3, 22, '#1c1c20') + R(27, 18, 11, 9, '#ffe0a0', '#1c1c20', 1.5) + C(32, 22, 10, '#fac86e', op=0.3),
    # Governess: a garnet button on dove-grey linen
    'governess': R(4, 4, 56, 56, '#e4e2da', rx=2) + ''.join(Pa(f'M{8 + i * 8},6 A4,3 0 0,0 {16 + i * 8},6', stroke='#969490', sw=1.2) for i in range(6)) + C(32, 36, 14, '#5a1a22') + C(32, 36, 10, '#781822') + C(28, 32, 2.5, '#ffffff', op=0.6),
    # Redtape: a red rubber stamp on a manila folder, tied in red tape
    'redtape': R(6, 10, 52, 44, '#e2ce96', rx=2) + R(6, 10, 20, 6, '#d2bc80') + R(30, 10, 4, 44, '#d23232') + C(42, 38, 9, 'none', '#c82828', 2.5) + C(42, 38, 5, 'none', '#c82828', 1.2),
    # Moorland: a wind-bent thorn tree on the heather under a grey sky
    'moorland': R(4, 4, 56, 56, '#9aa0a8', rx=2) + R(4, 40, 56, 20, '#8a5a82') + Pa('M18,56 Q22,36 50,20', stroke='#2a241e', sw=4) + Pa('M30,36 L52,30 M36,30 L56,26 M26,44 L46,40', stroke='#2a241e', sw=2),
    # Poppyfield: red poppies on a green meadow under a pale sky
    'poppyfield': R(4, 4, 56, 56, '#cfe2ea', rx=4) + R(4, 34, 56, 26, '#8ca064') + ''.join(C(x, y, 5, '#d22824') + C(x, y, 1.8, '#1a1410') for x, y in ((16, 38), (34, 46), (50, 36), (24, 54))),
    # Covehouse: crimson rhododendrons in front of a grey sea
    'covehouse': R(4, 4, 56, 56, '#c8d0d4', rx=4) + R(4, 26, 56, 14, '#466e82') + R(4, 40, 56, 20, '#324a38') + ''.join(C(x, y, 4, '#aa1a2e') for x, y in ((14, 44), (22, 50), (32, 44), (42, 52), (50, 44))),
    # Carousel: a red-and-cream carousel canopy with a gold pole
    'carousel': R(4, 4, 56, 56, '#1e2230', rx=4) + ''.join(Pg([(32, 6), (8 + i * 6, 28), (14 + i * 6, 28)], '#c82828' if i % 2 == 0 else '#f4ecd8') for i in range(8)) + R(30, 28, 4, 28, '#c8a050') + R(20, 38, 24, 10, '#f4ecd8', rx=5),
    # Riverbank: a red-and-white float on a blue river with willow leaves
    'riverbank': R(4, 4, 56, 56, '#dce8d0', rx=8) + R(4, 34, 56, 26, '#5a88a4') + R(30, 14, 2, 10, '#2a2a2a') + R(26, 22, 10, 10, '#dc3c32', rx=5) + R(26, 30, 10, 10, '#f6f0de', rx=5) + Pa('M8,46 Q16,42 24,46 M40,50 Q48,46 56,50', stroke='#82a05a', sw=2.5),
    # Marshlight: a stopped clock caught in a cobweb
    'marshlight': R(4, 4, 56, 56, '#241e16', rx=2) + C(30, 34, 16, '#c8bc98', '#5a4a30', 3) + Pa('M30,34 L24,26 M30,34 L30,22', stroke='#2a2016', sw=2)
                  + Pa('M60,4 L36,4 M60,4 L60,28 M60,4 L42,20 M48,4 A12,12 0 0,0 60,16 M40,4 A20,20 0 0,0 60,24', stroke='#e6e0ce', sw=1),
    # Hearthside: a plum ball of wool with knitting needles by the fire
    'hearthside': R(4, 4, 56, 56, '#f0e6d8', rx=8) + C(30, 38, 16, '#6e3250') + Pa('M18,30 Q30,44 42,30 M16,40 Q30,52 44,40', stroke='#8a4a6a', sw=1.5) + Pa('M20,10 L40,58 M46,10 L26,58', stroke='#c8b48c', sw=2.5),
    # Mandolin: a mandolin rosette over a Greek key on blue
    'mandolin': R(4, 4, 56, 56, '#1e6eaa', rx=4) + C(32, 28, 16, '#d8b07a') + C(32, 28, 7, '#2a1c12') + C(32, 28, 9, 'none', '#1e6eaa', 2)
                + Pa('M8,56 L8,48 L16,48 L16,54 L12,54 M18,56 L18,48 L26,48 L26,54 L22,54 M28,56 L28,48 L36,48 L36,54 L32,54 M38,56 L38,48 L46,48 L46,54 L42,54 M48,56 L48,48 L56,48 L56,54 L52,54', stroke='#f8f6f0', sw=1.5),
    # Samovar: a brass samovar with steam
    'samovar': R(4, 4, 56, 56, '#eae6dc', rx=4) + Pa('M24,18 L40,18 Q52,26 50,40 Q48,50 40,52 L24,52 Q16,50 14,40 Q12,26 24,18 Z', '#d2a452') + R(28, 10, 8, 8, '#b48a40') + R(20, 52, 24, 6, '#8a6424') + C(32, 36, 7, '#f4ecd4') + Pa('M30,8 Q26,4 30,2 M36,8 Q40,4 36,2', stroke='#ffffff', sw=1.5),
    # Redclay: a black oak against a burning orange sky over red earth
    'redclay': R(4, 4, 56, 56, '#e06024', rx=4) + C(22, 36, 10, '#fcc46a') + R(4, 44, 56, 16, '#7a2e18') + R(38, 26, 4, 20, '#18100c') + Pa('M24,30 Q24,14 40,12 Q56,12 56,28 Q48,32 40,28 Q32,34 24,30 Z', '#18100c'),
    # Pulsar: one bright oscilloscope trace on a graticule
    'pulsar': R(4, 4, 56, 56, '#080808', rx=6) + ''.join(Pa(f'M{8 + k * 8},8 L{8 + k * 8},56', stroke='#2a2a28', sw=0.8) for k in range(7)) + ''.join(Pa(f'M8,{8 + k * 8} L56,{8 + k * 8}', stroke='#2a2a28', sw=0.8) for k in range(7)) + Pa('M8,40 L16,38 L22,42 L28,24 L32,44 L38,30 L44,36 L50,20 L56,26', stroke='#f0f0ec', sw=1.8) + C(56, 26, 2.6, '#ffffff'),
    # Crosswalk: a zebra crossing with an amber globe
    'crosswalk': R(4, 4, 56, 56, '#606264', rx=4) + ''.join(R(8, 10 + k * 10, 34, 6, '#f6f6f2') for k in range(5)) + R(49, 22, 3, 34, '#1e2020') + C(50.5, 16, 7, '#faaa28'),
    # Refract: a total eclipse ringed by spectrum arcs
    'refract': R(4, 4, 56, 56, '#08080a') + C(32, 32, 14, '#dcdce4', op=0.35) + C(32, 32, 10, '#08080a') + ''.join(Pa(f'M{32 + r * math.cos(-1.5708):.1f},{32 - r:.1f} A{r},{r} 0 {1 if fr > 0.5 else 0},1 {32 + r * math.sin(fr * 6.283):.1f},{32 - r * math.cos(fr * 6.283):.1f}', stroke=c, sw=2.4) for r, fr, c in ((16, 0.8, '#e63232'), (20, 0.6, '#fae63c'), (24, 0.7, '#3cbe50'), (27, 0.45, '#3c8ce6'))),
    # Bassinet: a black star charm on a gold mobile bar against white
    'bassinet': R(4, 4, 56, 56, '#fafaf8', '#e4e4e0', 1) + R(10, 10, 44, 3, '#d6aa3c') + R(31, 13, 1, 14, '#8a8a86') + Pg([(32, 26), (35, 34), (44, 34), (37, 39), (40, 48), (32, 43), (24, 48), (27, 39), (20, 34), (29, 34)], '#0e0e0e'),
    # Whiteshirt: a triangle of window light on a white wall beside a dark jacket
    'whiteshirt': R(4, 4, 56, 56, '#cfcdc8') + Pg([(60, 4), (60, 60), (26, 60), (44, 4)], '#faf9f6') + Pa('M18,10 L10,18 L8,52 L28,52 L26,18 Z', '#1a1a1c'),
    # Soilfunk: a seedling over a root in dark soil under an ultraviolet sky
    'soilfunk': R(4, 4, 56, 56, '#5a2a82', rx=6) + R(4, 30, 56, 30, '#3a281c') + Pa('M32,30 Q36,40 30,48 Q26,54 32,58', stroke='#c89660', sw=2.5) + Pa('M32,30 Q30,22 34,16', stroke='#78a046', sw=2.5) + C(36, 14, 4, '#8cb450'),
    # Bassbreak: hot pink and green over grainy black
    'bassbreak': R(4, 4, 56, 56, '#1a1a1a') + R(10, 14, 22, 18, '#f05096') + R(30, 30, 24, 18, '#3cc85a') + Pa('M8,52 L20,44 L28,50 L40,38 L56,42', stroke='#ececE8', sw=2),
    # Boardwalk: a ferris wheel in candy colours on a blue sky
    'boardwalk': R(4, 4, 56, 56, '#8cc8ec', rx=12) + C(32, 28, 18, 'none', '#dc3c82', 3) + ''.join(R(32 + 18 * math.cos(k * math.pi / 2) - 4, 28 + 18 * math.sin(k * math.pi / 2) - 2, 8, 7, c) for k, c in enumerate(['#f46eaa', '#5ad2b4', '#fadc46', '#5a96f0'])) + R(4, 52, 56, 8, '#c4a06e'),
    # Swimhook: a striped swim ring floating over deep pool blue with bubbles
    'swimhook': R(4, 4, 56, 56, '#0e4a86', rx=6) + Pa('M4,18 Q18,12 32,18 T60,18', stroke='#8cc8f0', sw=1.4) + Pa('M4,30 Q18,24 32,30 T60,30', stroke='#5aa0d8', sw=1.2) + C(32, 22, 10, 'none', '#e04a3a', 5) + Pa('M24,15 A10,10 0 0,1 32,12', stroke='#f4f4f0', sw=5) + Pa('M40,29 A10,10 0 0,1 32,32', stroke='#f4f4f0', sw=5) + C(22, 48, 3, 'none', '#dcf0ff', 1.5) + C(40, 44, 2, 'none', '#dcf0ff', 1.2) + C(30, 52, 2.4, 'none', '#dcf0ff', 1.2),
    # Popfruit: a grid of four pop-art silkscreen prints
    'popfruit': R(4, 4, 56, 56, '#fdfdfb', '#e4e4e0', 1) + ''.join(R(8 + (q % 2) * 25, 8 + (q // 2) * 25, 23, 23, bg) + C(20 + (q % 2) * 25, 21 + (q // 2) * 25, 6, fg, '#0e0e0e', 1.5) for q, (bg, fg) in enumerate((('#e6428c', '#fad632'), ('#fa8c28', '#3cc8dc'), ('#64c850', '#e6428c'), ('#3c64dc', '#fa8c28')))),
    # Celebration: a vinyl record over a black-and-white crowd
    'celebration': R(4, 4, 56, 56, '#3a3a38') + ''.join(C(8 + k * 10, 46, 4, '#0c0c0c') + R(4 + k * 10, 48, 8, 12, '#0c0c0c') for k in range(6)) + C(32, 26, 15, '#0c0c0c') + C(32, 26, 10, 'none', '#3a3a3a', 1) + C(32, 26, 5, '#e6e6e2'),
    # Promqueen: a rhinestone tiara on pink satin with a red rose
    'promqueen': R(4, 4, 56, 56, '#f8d6e0', rx=8) + Pa('M8,42 L14,30 L20,38 L26,22 L32,36 L38,22 L44,38 L50,30 L56,42 Z', '#d6b45a') + Pg([(32, 18), (36, 24), (32, 30), (28, 24)], '#e6ecfa') + C(48, 52, 6, '#a81834'),
    # Brassband: a painted bass drum in satin pink and gold
    'brassband': R(4, 4, 56, 56, '#fcf0d6', rx=6) + C(32, 34, 22, '#d23c78') + C(32, 34, 18, '#d6aa46') + C(32, 34, 15, '#fbf4e2') + R(20, 30, 24, 3, '#3cbed2') + R(22, 36, 20, 3, '#fad228'),
    # Sourzest: a lemon slice on black and white
    'sourzest': R(4, 4, 56, 56, '#dcdcd6', rx=4) + C(32, 32, 20, '#e6b41e') + C(32, 32, 17, '#fadc3c') + ''.join(Pa(f'M32,32 L{32 + 16 * math.cos(k * math.pi / 4):.1f},{32 + 16 * math.sin(k * math.pi / 4):.1f}', stroke='#fcf6d6', sw=1.5) for k in range(8)) + C(32, 32, 3, '#fcf6d6'),
    # Blockfaded: sepia tower blocks with lit windows
    'blockfaded': R(4, 4, 56, 56, '#d8c4a4', rx=2) + ''.join(R(8 + k * 16, 60 - h, 12, h - 4, '#7a5038') for k, h in enumerate((40, 50, 36))) + ''.join(R(10 + k * 16 + (j % 2) * 5, 24 + (j // 2) * 6 + (10 if k == 0 else (0 if k == 1 else 14)), 3, 3, '#fadc96') for k in range(3) for j in range(4)),
    # Windowsill: a sunny window with a tabby cat on the sill
    'windowsill': R(4, 4, 56, 56, '#e8d6b8', rx=8) + R(12, 8, 40, 34, '#c8dce4', '#f4ecdc', 3) + R(30, 8, 3, 34, '#f4ecdc') + R(8, 42, 48, 5, '#96643a') + Pa('M18,42 Q20,32 32,32 Q42,32 44,42 Z', '#c8945a') + C(42, 32, 5, '#c8945a'),
    # Slagheap: a lone concrete pillar on a grey slag heap
    'slagheap': R(4, 4, 56, 56, '#c4c8cc') + Pa('M4,60 L4,46 Q32,30 60,46 L60,60 Z', '#4a4846') + R(28, 10, 8, 32, '#b8b6ae') + R(33, 10, 3, 32, '#a09e96'),
    # Inkflag: black-and-white stripes, a chrome saucer and a red beam
    'inkflag': ''.join(R(4, 4 + k * 8, 56, 8, '#101010' if k % 2 == 0 else '#f4f4f0') for k in range(7)) + Pg([(28, 30), (36, 30), (46, 58), (18, 58)], '#e62832', op=0.7) + Pa('M14,26 Q32,14 50,26 Q32,34 14,26 Z', '#c8ccd2'),
    # Millpond: a mill wheel by a black pond under a pink-green sky
    'millpond': R(4, 4, 56, 56, '#c896a0', rx=2) + R(4, 40, 56, 20, '#141614') + R(30, 16, 24, 24, '#5a524a') + C(26, 34, 12, 'none', '#2a241e', 3) + ''.join(Pa(f'M26,34 L{26 + 14 * math.cos(k * math.pi / 3):.1f},{34 + 14 * math.sin(k * math.pi / 3):.1f}', stroke='#2a241e', sw=2) for k in range(6)),
    # Outrider: a revolver cylinder end-on against a violet nebula
    'outrider': R(4, 4, 56, 56, '#0e1022', rx=6) + C(40, 20, 14, '#5a2a8a', op=0.6) + C(32, 34, 20, '#8a90a0') + ''.join(C(32 + 11 * math.cos(k * 1.047 - 1.5708), 34 + 11 * math.sin(k * 1.047 - 1.5708), 5, '#3cdcd2', '#c8a050', 2) for k in range(6)) + C(32, 34, 3, '#2a2e36'),
    # Lakeshrine: a red shrine gate on a green hill above a blue lake
    'lakeshrine': R(4, 4, 56, 56, '#f6d29a', rx=8) + Pa('M4,40 Q30,14 60,34 L60,46 L4,46 Z', '#4e8a3e') + R(4, 46, 56, 14, '#5a96c8') + R(22, 20, 3, 16, '#c8382c') + R(39, 20, 3, 16, '#c8382c') + R(18, 18, 28, 3, '#c8382c') + R(16, 16, 32, 2, '#2a2a2a'),
    # Redstring: push-pins on cork joined with red string
    'redstring': R(4, 4, 56, 56, '#b8905e', '#6a4a26', 3) + R(10, 12, 18, 14, '#fbf6e8') + R(36, 36, 18, 14, '#fbf6e8') + Pa('M19,14 L45,38', stroke='#d2282e', sw=1.6) + C(19, 14, 3, '#1e3264') + C(45, 38, 3, '#d2282e'),
    # Blackledger: a candle beside an open ledger at midnight
    'blackledger': R(4, 4, 56, 56, '#0c0a0c', rx=2) + C(18, 20, 14, '#f0be64', op=0.25) + R(14, 24, 8, 22, '#e8dcc0') + Pa('M18,24 Q14,18 18,12 Q22,18 18,24 Z', '#ffd88c') + R(26, 38, 30, 16, '#f2e8d0') + Pa('M41,38 L41,54', stroke='#5a1a1e', sw=1.2) + Pa('M29,43 L38,43 M29,48 L36,48 M44,43 L53,43', stroke='#1c1416', sw=1),
    # Gambitcrown: a gold crown over a purple chequerboard
    'gambitcrown': ''.join(R(4 + (k % 4) * 14, 4 + (k // 4) * 14, 14, 14, '#5a2a8c' if (k % 4 + k // 4) % 2 else '#1a1224') for k in range(16)) + Pa('M18,36 L18,22 L25,29 L32,18 L39,29 L46,22 L46,36 Z', '#d6b050', '#7a5a1e', 1.5),
    # Scrollrun: an unrolled scroll with brush strokes between wooden rods
    'scrollrun': R(4, 4, 56, 56, '#f4dcae', rx=6) + R(12, 14, 40, 36, '#f2e4c0') + R(8, 12, 5, 40, '#7a4a24') + R(51, 12, 5, 40, '#7a4a24') + ''.join(Pa(f'M17,{22 + k * 8} L{24 + (k * 11) % 24},{22 + k * 8}', stroke='#1e1814', sw=4) for k in range(4)),
    # Duskgate: a huge pale moon over black rooftops with one crimson slash
    'duskgate': R(4, 4, 56, 56, '#0e0e12') + C(36, 26, 16, '#f4eedc') + Pa('M4,60 L4,46 Q16,38 28,46 Q42,36 60,46 L60,60 Z', '#08080a') + Pa('M12,40 Q28,28 50,10', stroke='#c81828', sw=2.4),
    # Wispgate: a red shrine gate opening onto a teal swirl with a wisp
    'wispgate': R(4, 4, 56, 56, '#1a2a48', rx=4) + C(32, 34, 14, '#2a8a8a', op=0.7) + R(14, 20, 4, 36, '#8a2a24') + R(46, 20, 4, 36, '#8a2a24') + R(8, 14, 48, 5, '#8a2a24') + Pa('M28,44 Q28,50 32,50 Q36,50 36,44 Q35,38 38,32 Q30,36 28,44 Z', '#78f0e6'),
    # Redtrail: red tail-light streaks racing down a dark highway
    'redtrail': R(4, 4, 56, 56, '#07070c') + Pg([(30, 22), (34, 22), (60, 60), (4, 60)], '#16161e') + Pa('M14,56 L28,28', stroke='#ec1e24', sw=3) + Pa('M50,56 L36,28', stroke='#ec1e24', sw=3) + C(14, 56, 2.4, '#ffe6dc') + C(50, 56, 2.4, '#ffe6dc') + R(12, 10, 3, 12, '#3cdcf0') + R(48, 8, 3, 14, '#faaa32'),
    # Aurablast: a golden aura blazing out of a crater under amber HUD brackets
    'aurablast': R(4, 4, 56, 56, '#3a2430', rx=2) + R(4, 46, 56, 14, '#4a3426') + Pa('M22,48 L24,30 L28,38 L32,16 L36,38 L40,30 L42,48 Z', '#ffd63c') + Pa('M27,48 L32,28 L37,48 Z', '#fffadc') + Pa('M8,16 L8,8 L16,8 M48,8 L56,8 L56,16', stroke='#ffb028', sw=2),
    # Wirehum: power lines sagging across a pale sky from a pole with a red lamp
    'wirehum': R(4, 4, 56, 56, '#c8c8c4', rx=2) + R(4, 44, 56, 16, '#121214') + R(16, 10, 4, 36, '#141416') + R(8, 14, 20, 2, '#141416') + ''.join(Pa(f'M8,{15 + k * 4} Q34,{28 + k * 4} 60,{22 + k * 5}', stroke='#141416', sw=1) for k in range(3)) + C(18, 9, 2.4, '#c81e28'),
}

def svg(slug):
    body = ICONS[slug]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">{body}</svg>\n'
