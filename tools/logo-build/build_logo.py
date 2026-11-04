"""Build the final Rankindle logo package (Logo 7: Rising Candles Badge + Rankindle wordmark)."""
import os, sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
NAVY, ORANGE, WHITE = "#0F172A", "#FF6A1A", "#FFFFFF"

# ---------- mark (64 x 64 units) ----------
FLAME = "M32 6 C36.5 11 39 14.5 39 18.5 A7 7 0 0 1 25 18.5 C25 15.5 27 13.5 29 11 C29.8 13.3 30.8 14.5 32 15.3 C32.2 12.3 31.6 9 32 6 Z"
SPECS = [(17, 9, 14, 0.78), (32, 9, 22, 0.89), (47, 9, 30, 1.0)]

def mark(bg, body, flame, square=False, inset=0.0):
    """Badge mark. inset shrinks candles toward centre (for maskable icons)."""
    k = 1 - inset
    g = f'<g transform="translate({32 - 32 * k:.2f} {32 - 32 * k:.2f}) scale({k:.3f})">'
    for cx, w, h, s in SPECS:
        top = 54 - h
        g += f'<rect x="{cx - w / 2}" y="{top}" width="{w}" height="{h}" rx="2.5" fill="{body}"/>'
        g += (f'<path transform="translate({cx} {top - 1.2}) scale({0.72 * s:.3f}) translate(-32 -25.5)" '
              f'd="{FLAME}" fill="{flame}"/>')
    g += '</g>'
    rx = 0 if square else 15
    return f'<rect width="64" height="64" rx="{rx}" fill="{bg}"/>' + g

# ---------- wordmark outlines ----------
f = TTFont(FONT)
f = instantiateVariableFont(f, {"wght": 800, "opsz": 96, "wdth": 100}, inplace=False)
upm = f["head"].unitsPerEm
cap = f["OS/2"].sCapHeight
cmap, gs, hmtx = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]

def kern_pairs():
    pairs = {}
    try:
        import uharfbuzz  # noqa
    except Exception:
        pass
    return pairs

def shape(text, tracking_em=-0.028):
    try:
        import uharfbuzz as hb
        blob = hb.Blob(open(FONT, "rb").read())
        face = hb.Face(blob); font = hb.Font(face)
        font.set_variations({"wght": 800, "opsz": 96, "wdth": 100})
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(font, buf, {"kern": True, "liga": False})
        names = [font.glyph_to_string(i.codepoint) for i in buf.glyph_infos]
        adv = [p.x_advance for p in buf.glyph_positions]
    except Exception:
        names = [cmap[ord(c)] for c in text]
        adv = [hmtx[n][0] for n in names]
    adv = [a + tracking_em * upm for a in adv]
    return names, adv

def wordmark_path(text, size):
    """Return (svg path d, width) for text at font size `size`, baseline at y=0."""
    names, adv = shape(text)
    sc = size / upm
    x, ds = 0.0, []
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (sc, 0, 0, -sc, x, 0)))
        ds.append(pen.getCommands())
        x += a * sc
    return " ".join(ds), x - (-0.028 * upm * sc)

TEXT_SIZE, GAP = 48.0, 14.0
wd, ww = wordmark_path("Rankindle", TEXT_SIZE)
cap_px = cap * TEXT_SIZE / upm
baseline = 32 + cap_px / 2

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.0f}" height="{h:.0f}" role="img">'
            f'<title>{title}</title>{body}</svg>\n')

def horizontal(text_color, bg, body, flame, pad=0):
    W = 64 + GAP + ww
    b = mark(bg, body, flame) + f'<path transform="translate({64 + GAP:.2f} {baseline:.2f})" d="{wd}" fill="{text_color}"/>'
    return svg(W, 64, b, "Rankindle")

def stacked(text_color, bg, body, flame):
    W = max(ww, 64)
    mx = (W - 64) / 2
    tb = 64 + 18 + cap_px
    b = f'<g transform="translate({mx:.2f} 0)">{mark(bg, body, flame)}</g>'
    b += f'<path transform="translate({(W - ww) / 2:.2f} {tb:.2f})" d="{wd}" fill="{text_color}"/>'
    return svg(W, tb + 4, b, "Rankindle")

files = {
    "svg/rankindle-logo.svg": horizontal(NAVY, NAVY, WHITE, ORANGE),
    "svg/rankindle-logo-reversed.svg": horizontal(WHITE, WHITE, NAVY, ORANGE),
    "svg/rankindle-logo-stacked.svg": stacked(NAVY, NAVY, WHITE, ORANGE),
    "svg/rankindle-logo-stacked-reversed.svg": stacked(WHITE, WHITE, NAVY, ORANGE),
    "svg/rankindle-icon.svg": svg(64, 64, mark(NAVY, WHITE, ORANGE), "Rankindle"),
    "svg/rankindle-icon-reversed.svg": svg(64, 64, mark(WHITE, NAVY, ORANGE), "Rankindle"),
    "svg/rankindle-icon-square.svg": svg(64, 64, mark(NAVY, WHITE, ORANGE, square=True), "Rankindle"),
    "svg/rankindle-icon-maskable.svg": svg(64, 64, mark(NAVY, WHITE, ORANGE, square=True, inset=0.22), "Rankindle"),
    "svg/rankindle-wordmark.svg": svg(ww, cap_px + 2, f'<path transform="translate(0 {cap_px + 1:.2f})" d="{wd}" fill="{NAVY}"/>', "Rankindle"),
    "svg/rankindle-wordmark-white.svg": svg(ww, cap_px + 2, f'<path transform="translate(0 {cap_px + 1:.2f})" d="{wd}" fill="{WHITE}"/>', "Rankindle"),
    "favicon/favicon.svg": svg(64, 64, mark(NAVY, WHITE, ORANGE), "Rankindle"),
}

# Social / OG images (SVG sources, rendered to PNG later)
tag = wordmark_path("Get found on Google, Maps and AI.", 40)
og_body = (f'<rect width="1200" height="630" fill="{NAVY}"/>'
           f'<g transform="translate(120 200) scale(2.6)">{mark(WHITE, NAVY, ORANGE)}'
           f'<path transform="translate({64 + GAP:.2f} {baseline:.2f})" d="{wd}" fill="{WHITE}"/></g>'
           f'<path transform="translate(124 478)" d="{tag[0]}" fill="#CBD5E1"/>'
           f'<rect x="124" y="512" width="96" height="6" rx="3" fill="{ORANGE}"/>')
files["social/og-image-1200x630.svg"] = svg(1200, 630, og_body, "Rankindle")
files["social/profile-800.svg"] = svg(800, 800, f'<g transform="scale(12.5)">{mark(NAVY, WHITE, ORANGE, square=True, inset=0.12)}</g>', "Rankindle")
banner = (f'<rect width="1500" height="500" fill="{NAVY}"/>'
          f'<g transform="translate({(1500 - (64 + GAP + ww) * 2) / 2:.1f} 186) scale(2)">{mark(WHITE, NAVY, ORANGE)}'
          f'<path transform="translate({64 + GAP:.2f} {baseline:.2f})" d="{wd}" fill="{WHITE}"/></g>')
files["social/banner-1500x500.svg"] = svg(1500, 500, banner, "Rankindle")

for p, s in files.items():
    fp = os.path.join(OUT, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(s)
json.dump({"wordmark_width": ww, "cap": cap_px}, open(os.path.join(OUT, ".meta.json"), "w"))
print("wrote", len(files), "svgs; wordmark width", round(ww, 1))
