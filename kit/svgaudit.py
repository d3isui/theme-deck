"""Find frame-SVG elements whose drawing spills outside their own box.

KSvg sizes an element by the bounding box of everything inside its <g id>. The first child of each group is an
invisible rect with the intended size; if any other child reaches past it, Plasma/Aurorae scales the element
to fit, and the pieces of the frame no longer line up (banding, notches, seams). Usage:
    python3 svgaudit.py <dir-or-svg>...      prints offenders, exit 1 if any
"""
import sys, os, re
import xml.etree.ElementTree as ET
import svgelements as se

NS = '{http://www.w3.org/2000/svg}'
TOL = 0.25

def bbox(el):
    tag = el.tag.replace(NS, '')
    a = el.attrib
    f = lambda k, d=0.0: float(a.get(k, d))
    if tag == 'rect': return (f('x'), f('y'), f('x') + f('width'), f('y') + f('height'))
    if tag == 'circle':
        sw = stroke_w(a) / 2
        return (f('cx') - f('r') - sw, f('cy') - f('r') - sw, f('cx') + f('r') + sw, f('cy') + f('r') + sw)
    if tag == 'ellipse': return (f('cx') - f('rx'), f('cy') - f('ry'), f('cx') + f('rx'), f('cy') + f('ry'))
    if tag == 'path':
        b = se.Path(a['d']).bbox()
        if not b: return None
        sw = stroke_w(a) / 2
        return (b[0] - sw, b[1] - sw, b[2] + sw, b[3] + sw)
    if tag == 'polygon':
        pts = [float(v) for v in re.split(r'[ ,]+', a['points'].strip())]
        xs, ys = pts[0::2], pts[1::2]; return (min(xs), min(ys), max(xs), max(ys))
    return None

def stroke_w(a):
    st = a.get('style', '')
    if 'stroke:none' in st or 'stroke:' not in st: return 0.0
    m = re.search(r'stroke-width:([\d.]+)', st); return float(m.group(1)) if m else 1.0

def audit(path):
    bad = []
    try: root = ET.parse(path).getroot()
    except ET.ParseError as e: return [(path, '?', f'parse error {e}')]
    for g in root.iter(NS + 'g'):
        gid = g.attrib.get('id')
        kids = list(g)
        if not gid or not kids or kids[0].tag != NS + 'rect' or g.attrib.get('transform'): continue
        x0, y0 = float(kids[0].attrib['x']), float(kids[0].attrib['y'])
        x1, y1 = x0 + float(kids[0].attrib['width']), y0 + float(kids[0].attrib['height'])
        over = 0.0
        for k in kids[1:]:
            if k.attrib.get('transform'): continue
            b = bbox(k)
            if not b: continue
            over = max(over, x0 - b[0], y0 - b[1], b[2] - x1, b[3] - y1)
        if over > TOL: bad.append((path, gid, f'{over:.1f}px outside'))
    return bad

if __name__ == '__main__':
    files = []
    for a in sys.argv[1:]:
        if os.path.isdir(a):
            for d, _, fs in os.walk(a): files += [os.path.join(d, f) for f in fs if f.endswith('.svg')]
        else: files.append(a)
    bad = [b for f in sorted(files) for b in audit(f)]
    for p, gid, msg in bad: print(f'{p}: {gid}: {msg}')
    print(f'{len(files)} files, {len(bad)} elements spill outside their box')
    sys.exit(1 if bad else 0)
