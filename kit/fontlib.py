"""Builds the Theme Deck font library: ~200 open-licence families from Google Fonts, plus an index of every font the
themes themselves ship, so any of them can be picked for any theme.

    python3 kit/fontlib.py <google-fonts checkout> <picked.json> <theme library dir> <out dir>

out/files/<family-dir>/...   the font files and their licence, as published (nothing is subset or renamed)
out/index.tsv                family  category  source  themes  files
                             source "library": files are relative to files/
                             source "theme":   files are "<ThemeDir>/fonts/<file>", relative to the deck's theme library
"""
import json, os, re, shutil, subprocess, sys

GF, PICK, THEMELIB, OUT = sys.argv[1:5]
CAT = {'SANS_SERIF': 'Sans', 'SERIF': 'Serif', 'DISPLAY': 'Display', 'HANDWRITING': 'Handwriting', 'MONOSPACE': 'Monospace'}

def meta(path):
    """family name and category from a METADATA.pb"""
    s = open(path, encoding='utf-8').read()
    name = re.search(r'^name: "([^"]+)"', s, re.M)
    cat = re.search(r'^category: "([^"]+)"', s, re.M)
    return (name.group(1) if name else None), CAT.get(cat.group(1) if cat else '', 'Display')

def family_of(f):
    r = subprocess.run(['fc-scan', '--format', '%{family[0]}\n', f], capture_output=True, text=True).stdout.split('\n')
    return r[0].strip() if r and r[0].strip() else None

# every family Google Fonts knows about in the checkout, by name -> category (for the themes' fonts too)
cats = {}
for lic in ('ofl', 'apache'):
    base = os.path.join(GF, lic)
    for d in os.listdir(base) if os.path.isdir(base) else []:
        p = os.path.join(base, d, 'METADATA.pb')
        if os.path.exists(p):
            n, c = meta(p)
            if n: cats[n.lower()] = c

shutil.rmtree(os.path.join(OUT, 'files'), ignore_errors=True)
os.makedirs(os.path.join(OUT, 'files'))
rows, seen = [], set()

# the themes' own fonts first: they're already on disk with the themes, so the library only points at them
theme_fams = {}
for tdir in sorted(os.listdir(THEMELIB)):
    fdir = os.path.join(THEMELIB, tdir, 'fonts')
    if not os.path.isdir(fdir): continue
    for fn in sorted(os.listdir(fdir)):
        if not fn.lower().endswith(('.ttf', '.otf', '.ttc')): continue
        fam = family_of(os.path.join(fdir, fn))
        if not fam: continue
        e = theme_fams.setdefault(fam, {'themes': [], 'files': []})
        if tdir not in e['themes']: e['themes'].append(tdir)
        if not any(x.split('/')[-1] == fn for x in e['files']): e['files'].append(f'{tdir}/fonts/{fn}')
for fam, e in sorted(theme_fams.items(), key=lambda x: x[0].lower()):
    rows.append((fam, cats.get(fam.lower(), 'Display'), 'theme', ','.join(e['themes']), ';'.join(e['files'])))
    seen.add(fam.lower())

# then the library
total = 0
for lic, d, files, lics in json.load(open(PICK)):
    src = os.path.join(GF, lic, d)
    fam, cat = meta(os.path.join(src, 'METADATA.pb'))
    if not fam or fam.lower() in seen: continue
    dst = os.path.join(OUT, 'files', d); os.makedirs(dst)
    for f in files + lics:
        shutil.copy(os.path.join(src, f), dst); total += os.path.getsize(os.path.join(src, f))
    if not lics:   # every family carries its licence; Apache ones say so in METADATA
        open(os.path.join(dst, 'LICENSE.txt'), 'w').write(f'{fam} is published by Google Fonts under the licence named in its METADATA ({lic}).\n')
    rows.append((fam, cat, 'library', '-', ';'.join(f'{d}/{f}' for f in files)))   # '-': an empty field would vanish in a shell read
    seen.add(fam.lower())

open(os.path.join(OUT, 'README.txt'), 'w').write(
    "Theme Deck font library\n\n"
    "files/ holds font families from the Google Fonts collection (github.com/google/fonts), each in its own folder\n"
    "with its licence (OFL.txt: SIL Open Font License 1.1; LICENSE.txt: Apache 2.0). They are copied as published:\n"
    "nothing is subset, renamed or changed. index.tsv lists them, and the fonts the themes bring, for `themes font`.\n")
with open(os.path.join(OUT, 'index.tsv'), 'w') as fh:
    fh.write('# family\tcategory\tsource\tthemes\tfiles\n')
    for r in sorted(rows, key=lambda r: r[0].lower()): fh.write('\t'.join(r) + '\n')
by = {}
for r in rows: by[(r[2], r[1])] = by.get((r[2], r[1]), 0) + 1
print(f'{len(rows)} families ({sum(1 for r in rows if r[2] == "library")} library, {len(theme_fams)} from themes), library files {total / 1e6:.1f} MB')
for k in sorted(by): print(' ', k, by[k])
