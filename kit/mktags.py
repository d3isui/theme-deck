"""Builds kit/tags.json: for every theme, the colour families it shows, where its vibe comes from, and its moods.
Read by kcommon.theme_env (written to theme.env as COLORS / SOURCE / MOODS) and so by `themes json` and the picker's filters."""
import os, re, json, glob, colorsys, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = [('games console', 'Consoles'), ('game', 'Games'), ('film', 'Movies'), ('book', 'Books'), ('album cover', 'Albums'), ('console', 'Consoles'), ('anime', 'Anime')]
MOODS = {
 'Cozy':      r'\b(cos[yi]|coz[yi]|warm|hearth|tea|cottage|candle|afternoon|quilt|kitchen|honey|cat|knit|blanket|porch|garden|bakery|cocoa|fireplace|sweater|lamplight)\b',
 'Moody':     r'\b(noir|midnight|rain|gothic|shadow|storm|eerie|grief|melanchol|bleak|fog|mist|dusk|lonely|brooding|smok|overcast|ash)\w*',
 'Neon':      r'\b(neon|cyber\w*|synth\w*|hacker|megacity|chrome|laser|hologra\w*|glitch|terminal|circuit|data|grid|hud|scanline)\b',
 'Retro':     r'\b(retro|vintage|pixel\w*|crt|cassette|vhs|arcade|8-bit|16-bit|cartridge|floppy|80s|90s|70s|60s|dither\w*|tape|vinyl|record)\b',
 'Nature':    r'\b(forest|meadow|lake|river|sea|ocean|moor\w*|leaf|leaves|mountain|field|flower\w*|tree\w*|fern|moss|beach|wave\w*|jungle|bracken|heather|pond)\b',
 'Space':     r'\b(space|stars?|starry|nebula\w*|planet\w*|orbit\w*|moons?|galax\w*|cosmic|comet|astronaut|rocket|satellite|eclipse)\b',
 'Minimal':   r'\b(minimal\w*|sleek|understated|restrained|spare|uncluttered|whitespace|white space|zen|clean|calm|quiet|plain)\b',
 'Playful':   r'\b(bubblegum|candy|cartoon|toy|stickers?|confetti|party|fun|silly|bouncy|cute|sweet\w*|balloon\w*|comic|carnival|fair|rainbow|pastel)\b',
 'Elegant':   r'\b(gold\w*|art deco|ballroom|royal|marble|velvet|silk|satin|filigree|regal|ornate|gilded|brass|crystal|chandelier)\b',
 'Spooky':    r'\b(ghost\w*|spirit\w*|haunt\w*|horror|witch\w*|skull\w*|graveyard|eerie|undead|demon\w*|wisp\w*|cobweb\w*|tomb\w*|curse\w*)\b',
 'Japanese':  r'\b(japan\w*|shrine|torii|sakura|cherry|kimono|lantern\w*|ninja|tatami|shoji|kanji|zen|koi|bamboo|ramen|noodle\w*|kotatsu)\b',
 'Action':    r'\b(fight\w*|battle\w*|blast\w*|sword\w*|combat|racing|race|speed|explosion\w*|bullet\w*|gun\w*|war|duel|arena|punch\w*|chase)\b',
}
FAM = ['Red', 'Orange', 'Yellow', 'Green', 'Teal', 'Blue', 'Purple', 'Pink', 'Brown', 'Black', 'White', 'Grey']
def fam(rgb):
    r, g, b = [x / 255 for x in rgb]; h, l, s = colorsys.rgb_to_hls(r, g, b); h *= 360
    if s < 0.16 or l < 0.08 or l > 0.94:
        return 'Black' if l < 0.22 else ('White' if l > 0.86 else 'Grey')
    if 15 <= h < 50 and l < 0.42: return 'Brown'
    if h >= 345 or h < 15: return 'Red' if l < 0.72 else 'Pink'
    if h < 40: return 'Orange'
    if h < 66: return 'Yellow'
    if h < 165: return 'Green'
    if h < 195: return 'Teal'
    if h < 255: return 'Blue'
    if h < 290: return 'Purple'
    return 'Pink'
def sat(rgb):
    return colorsys.rgb_to_hls(*[x / 255 for x in rgb])[2]
def fam_neutral(rgb):
    l = colorsys.rgb_to_hls(*[x / 255 for x in rgb])[1]
    return 'Black' if l < 0.3 else ('White' if l > 0.75 else 'Grey')
def scheme_colours(path):
    sec, out = None, {}
    for line in open(path, errors='ignore'):
        line = line.strip()
        if line.startswith('['): sec = line[1:-1]; continue
        if '=' in line and sec in ('Colors:Window', 'Colors:Selection', 'WM', 'General', 'Colors:View'):
            k, v = line.split('=', 1)
            m = re.match(r'^(\d+),(\d+),(\d+)', v)
            if m: out[(sec, k)] = tuple(int(x) for x in m.groups())
    return out
def read_env(p):
    e = {}
    for line in open(p):
        m = re.match(r"^(?:export )?([A-Za-z_]\w*)='?([^']*)'?$", line.strip())
        if m: e[m.group(1)] = m.group(2)
    return e
def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
tags = {}
for tdir in sorted(glob.glob(os.path.join(ROOT, 'packs', '*'))):
    name = os.path.basename(tdir)
    rd = os.path.join(tdir, 'README.md')
    if not os.path.isfile(rd): rd = os.path.join(ROOT, 'readmes', name + '.md')
    if not os.path.isfile(rd): continue
    env = read_env(os.path.join(tdir, 'theme.env')) if os.path.isfile(os.path.join(tdir, 'theme.env')) else {}
    readme = open(rd).read()
    low = readme.lower()
    src = 'Originals'
    m = re.search(r'just the vibe:\*\* inspired by a (?:much-loved )?([a-z ]+?)(?:\'s| colours)', low)
    if m:
        for k, lab in SRC:
            if m.group(1).startswith(k): src = lab; break
    body = re.sub(r'\*\*just the vibe.*', '', low)
    scores = {mood: len(re.findall(rx, body)) for mood, rx in MOODS.items()}
    NEED = {'Action': 3, 'Elegant': 3, 'Minimal': 2}
    moods = [mm for mm, s in sorted(scores.items(), key=lambda kv: -kv[1]) if s >= NEED.get(mm, 2)][:4]
    if not moods: moods = [mm for mm, s in sorted(scores.items(), key=lambda kv: -kv[1]) if s >= 1][:2]
    cols = {}
    for cs in glob.glob(os.path.join(tdir, 'share', 'color-schemes', '*.colors')):
        c = scheme_colours(cs)
        for key, wgt, bg in ((('Colors:Window', 'DecorationFocus'), 3, False), (('WM', 'activeBackground'), 1, True), (('Colors:Window', 'BackgroundNormal'), 1, True)):
            if key in c and (not bg or sat(c[key]) > 0.3): f = fam(c[key]); cols[f] = cols.get(f, 0) + wgt
    for k, v in env.items():
        if k.startswith('V_') and k.endswith('_SOLID') and v.startswith('#'):
            rgb = hexrgb(v); f = fam(rgb) if sat(rgb) > 0.3 else fam_neutral(rgb); cols[f] = cols.get(f, 0) + 2
    colours = [f for f, s in sorted(cols.items(), key=lambda kv: -kv[1])][:4]
    tags[name] = dict(source=src, moods=moods, colours=colours)
json.dump(tags, open(os.path.join(HERE, 'tags.json'), 'w'), indent=1, sort_keys=True)
with open(os.path.join(ROOT, 'tags.tsv'), 'w') as f:   # read by `themes json`: folder, source, moods, colours
    f.write('# theme folder\tinspired by\tmoods\tcolours  (written by kit/mktags.py)\n')
    for k in sorted(tags): f.write(f"{k}\t{tags[k]['source']}\t{','.join(tags[k]['moods'])}\t{','.join(tags[k]['colours'])}\n")
if '-v' in sys.argv:
    import collections
    print(collections.Counter(t['source'] for t in tags.values()))
    print(collections.Counter(m for t in tags.values() for m in t['moods']))
    print(collections.Counter(c for t in tags.values() for c in t['colours']))
    print(sum(1 for t in tags.values() if not t['moods']), 'without moods')
print(len(tags), 'themes tagged')
