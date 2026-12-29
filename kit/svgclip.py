"""Trim drawing that spills outside its KSvg element box, in place: python3 svgclip.py <svg files or dirs>"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kvec import clip_shape
GROUP = re.compile(r'(<g id="[^"]+">\s*<rect x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*/>)(.*?)(</g>)', re.S)
CHILD = re.compile(r'<(?:path|circle|ellipse|polygon|rect)\b[^>]*/>', re.S)
def fix(text):
    def g(m):
        x, y, w, h = map(float, m.group(2, 3, 4, 5))
        body = CHILD.sub(lambda c: clip_shape(c.group(0), x, y, w, h), m.group(6))
        return m.group(1) + body + m.group(7)
    return GROUP.sub(g, text)
n = 0
for a in sys.argv[1:]:
    fs = [os.path.join(r, f) for r, _, ff in os.walk(a) for f in ff if f.endswith('.svg')] if os.path.isdir(a) else [a]
    for f in fs:
        s = open(f).read(); t = fix(s)
        if t != s: open(f, 'w').write(t); n += 1
print(f'{n} files trimmed')
