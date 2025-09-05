import os, json
from svgpathtools import svg2paths

KANJI_DIR = "../data/kanjivg/"
OUT_FILE = "../data/kanji_strokes.json"

def parse_svg(file):
    paths, _ = svg2paths(file)
    strokes = []
    for p in paths:
        pts = [(seg.start.real, seg.start.imag) for seg in p]
        pts.append((p[-1].end.real, p[-1].end.imag))
        strokes.append(pts)
    return strokes

data = {}
for i, file in enumerate(os.listdir(KANJI_DIR)):
    if file.endswith(".svg") and i < 20:  # just 20 kanji for demo
        char = file.split("-")[1][:-4]     # e.g. kanji_6728 木
        data[char] = parse_svg(os.path.join(KANJI_DIR, file))

with open(OUT_FILE,"w",encoding="utf8") as f:
    json.dump(data,f)

print("Saved strokes for", len(data), "kanji.")
