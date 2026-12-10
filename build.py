"""Build wishlink from data.json + template.html.

  python build.py                 -> index.html for the website (images load from img/)
  python build.py --inline FILE   -> one self-contained HTML file (images and fonts embedded)
"""
import base64, json, pathlib, sys

ROOT = pathlib.Path(__file__).parent
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()

data = json.loads((ROOT / "data.json").read_text())
keys = set()
for w in data["wishes"]:
    keys.add(w["hero"]); keys.update(g[0] for g in (w.get("shots") or w["gallery"]))
for x in data.get("experiences", []):
    keys.update(x["photos"])
for m in data.get("memories", []):
    keys.add(m["img"])
missing = [k for k in keys if not (ROOT / "img" / f"{k}.webp").exists()]
if missing: sys.exit(f"missing images: {missing}")

inline = "--inline" in sys.argv
out = pathlib.Path(sys.argv[sys.argv.index("--inline") + 1]) if inline else ROOT / "index.html"
img = {k: ("data:image/webp;base64," + b64(ROOT / "img" / f"{k}.webp")) if inline else f"img/{k}.webp" for k in sorted(keys)}

def face(family, file, weight, style="normal", rng=None):
    src = f"url(data:font/woff2;base64,{b64(ROOT/'fonts'/file)})" if inline else f"url(fonts/{file})"
    r = f"unicode-range:{rng};" if rng else ""
    return f'@font-face{{font-family:"{family}";src:{src} format("woff2");font-weight:{weight};font-style:{style};font-display:swap;{r}}}'
fonts = "".join([
    face("Inter Tight", "inter-tight-latin-wght-normal.woff2", "100 900"),
    face("Inter Tight", "inter-tight-latin-ext-wght-normal-rupee.woff2", "100 900", rng="U+20B9"),
    face("Instrument Serif", "instrument-serif-latin-400-italic.woff2", "400", "italic"),
    face("Instrument Serif", "instrument-serif-latin-400-normal.woff2", "400"),
    face("Caveat", "caveat-latin-500-normal.woff2", "400 500"),
    face("Caveat", "caveat-latin-700-normal.woff2", "600 700"),
    face("Geist Mono", "geist-mono-latin-400-normal.woff2", "400"),
    face("Geist Mono", "geist-mono-latin-500-normal.woff2", "500 700"),
    face("Geist Mono", "geist-mono-latin-ext-400-normal-rupee.woff2", "400", rng="U+20B9"),
    face("Geist Mono", "geist-mono-latin-ext-500-normal-rupee.woff2", "500 700", rng="U+20B9"),
])
html = (ROOT / "template.html").read_text()
import time
html = html.replace("/*__BUILD__*/", time.strftime("%Y%m%d%H%M%S"))
html = html.replace("/*__FONTS__*/", fonts)
html = html.replace("/*__DATA__*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
html = html.replace("/*__IMG__*/", json.dumps(img))
out.write_text(html)
xs = data.get("experiences", [])
print(f"{out.name}: {out.stat().st_size/1e3:.0f} KB · {len(data['wishes'])} wishes · ₹{sum(w['price'] for w in data['wishes']):,} · {len(xs)} experiences ({sum(1 for x in xs if x.get('done'))} done)")

# Books page (Random stuff · 02): books.json + books.template.html -> books.html
bj = ROOT / "books.json"
if bj.exists() and not inline:
    books = json.loads(bj.read_text())
    miss = [b["c"] for b in books["books"] if not (ROOT / "img" / "books" / f"{b['c']}.webp").exists()]
    if miss: sys.exit(f"missing book covers: {miss}")
    page = (ROOT / "books.template.html").read_text().replace("/*__BOOKS__*/", json.dumps(books, ensure_ascii=False).replace("</", "<\\/"))
    (ROOT / "books.html").write_text(page)
    print(f"books.html: {len(books['books'])} books")

# Reading list (Random stuff · 03): reading.json + reading.template.html -> reading.html
rj = ROOT / "reading.json"
if rj.exists() and not inline:
    reading = json.loads(rj.read_text())
    page = (ROOT / "reading.template.html").read_text().replace("/*__READING__*/", json.dumps(reading, ensure_ascii=False).replace("</", "<\\/"))
    (ROOT / "reading.html").write_text(page)
    print(f"reading.html: {len(reading['articles'])} articles")
