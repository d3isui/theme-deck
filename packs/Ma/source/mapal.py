# Ma — two variants. Shu (vermilion) is the only accent.
SUMI = dict(  # dark
    name='Sumi', id='MaSumi',
    bg0=(19, 20, 24), win=(24, 25, 29), view=(19, 20, 24), surf=(32, 33, 38), header=(22, 23, 27),
    line=(44, 45, 51), text=(233, 229, 221), muted=(140, 138, 132), faint=(96, 95, 92),
    accent=(224, 85, 58), selbg=(206, 74, 50), seltext=(255, 255, 255),
    link=(126, 160, 196), visited=(168, 150, 196), pos=(143, 168, 106), neu=(212, 165, 74), neg=(222, 88, 100),
    wall_top=(17, 18, 22), wall_bot=(25, 26, 31), mist=(36, 37, 43), mist2=(44, 45, 52), sun=(217, 84, 58),
    shadow_a=0.55,
)
WASHI = dict(  # light
    name='Washi', id='MaWashi',
    bg0=(236, 232, 223), win=(243, 240, 233), view=(250, 248, 243), surf=(234, 230, 221), header=(239, 236, 228),
    line=(218, 212, 200), text=(29, 30, 33), muted=(119, 116, 109), faint=(165, 160, 150),
    accent=(200, 67, 42), selbg=(200, 67, 42), seltext=(255, 255, 255),
    link=(61, 95, 134), visited=(110, 84, 140), pos=(95, 127, 58), neu=(168, 120, 28), neg=(184, 50, 63),
    wall_top=(244, 241, 234), wall_bot=(233, 228, 218), mist=(229, 223, 211), mist2=(220, 213, 199), sun=(200, 67, 42),
    shadow_a=0.20,
)
def hx(c): return '#%02x%02x%02x' % tuple(c)
