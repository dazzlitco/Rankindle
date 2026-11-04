"""Render the logo SVGs to PNG/ICO and write the web manifest + preview sheet."""
import os, sys, re
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = sys.argv[1]
def p(*a): return os.path.join(OUT, *a)

def size_of(svg_text):
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg_text)
    return float(m.group(1)), float(m.group(2))

JOBS = [  # (svg, png, width_px, transparent)
    ("svg/rankindle-logo.svg", "png/rankindle-logo-1200w.png", 1200, True),
    ("svg/rankindle-logo.svg", "png/rankindle-logo-600w.png", 600, True),
    ("svg/rankindle-logo-reversed.svg", "png/rankindle-logo-reversed-1200w.png", 1200, True),
    ("svg/rankindle-logo-stacked.svg", "png/rankindle-logo-stacked-800w.png", 800, True),
    ("svg/rankindle-logo-stacked-reversed.svg", "png/rankindle-logo-stacked-reversed-800w.png", 800, True),
    ("svg/rankindle-icon.svg", "png/rankindle-icon-1024.png", 1024, True),
    ("svg/rankindle-icon-reversed.svg", "png/rankindle-icon-reversed-1024.png", 1024, True),
    ("svg/rankindle-icon.svg", "favicon/favicon-16.png", 16, True),
    ("svg/rankindle-icon.svg", "favicon/favicon-32.png", 32, True),
    ("svg/rankindle-icon.svg", "favicon/favicon-48.png", 48, True),
    ("svg/rankindle-icon-square.svg", "favicon/apple-touch-icon.png", 180, False),
    ("svg/rankindle-icon.svg", "favicon/icon-192.png", 192, True),
    ("svg/rankindle-icon.svg", "favicon/icon-512.png", 512, True),
    ("svg/rankindle-icon-maskable.svg", "favicon/icon-maskable-512.png", 512, False),
    ("social/og-image-1200x630.svg", "social/og-image-1200x630.png", 1200, False),
    ("social/profile-800.svg", "social/profile-800.png", 800, False),
    ("social/banner-1500x500.svg", "social/banner-1500x500.png", 1500, False),
]

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page()
    for src, dst, w, transp in JOBS:
        s = open(p(src)).read()
        vw, vh = size_of(s)
        h = round(w * vh / vw)
        s = re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{w}" height="{h}"', s, count=1)
        pg.set_viewport_size({"width": w, "height": h})
        pg.set_content(f'<html><body style="margin:0;background:transparent">{s}</body></html>')
        os.makedirs(os.path.dirname(p(dst)), exist_ok=True)
        pg.locator("svg").screenshot(path=p(dst), omit_background=transp)
    b.close()

ims = [Image.open(p(f"favicon/favicon-{s}.png")).convert("RGBA") for s in (16, 32, 48)]
ims[2].save(p("favicon/favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)], append_images=ims[:2])

open(p("favicon/site.webmanifest"), "w").write("""{
  "name": "Rankindle",
  "short_name": "Rankindle",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "theme_color": "#0F172A",
  "background_color": "#FFFFFF",
  "display": "standalone"
}
""")
print("rendered", len(JOBS))
