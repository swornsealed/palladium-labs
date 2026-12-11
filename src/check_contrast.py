#!/usr/bin/env python3
"""Report WCAG 2.2 contrast for every Palladium Labs token pairing in use.

    python3 src/check_contrast.py

Run after any colour token change. Exits non-zero if a pairing the design
system relies on drops below its required ratio.
"""
import json, sys
from pathlib import Path

T = json.loads((Path(__file__).resolve().parent.parent / "assets/brand/brand-tokens.json").read_text())["color"]
C = {k: v["value"] for g in T.values() for k, v in g.items()}

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def ratio(a, b):
    x, y = sorted((lum(C[a]), lum(C[b])), reverse=True)
    return (x + 0.05) / (y + 0.05)

# (foreground, background, minimum, usage). 4.5 = body text, 3.0 = large text / UI boundaries.
REQUIRED = [
    ("silver", "bg", 4.5, "body text on page background"),
    ("silver", "surface", 4.5, "body text on cards"),
    ("silver", "navy", 4.5, "body text on navy sections"),
    ("white", "navy", 4.5, "headings on navy"),
    ("muted", "bg", 4.5, "secondary text on page background"),
    ("muted", "surface", 4.5, "secondary text on cards"),
    ("muted", "navy", 4.5, "secondary text on navy"),
    ("blue", "bg", 4.5, "links / eyebrows on page background"),
    ("blue", "surface", 4.5, "links on cards"),
    ("blue", "navy", 4.5, "links on navy"),
    ("blue-hover", "navy", 4.5, "hovered links"),
    ("navy", "blue", 4.5, "primary button label"),
    ("navy", "blue-hover", 4.5, "primary button label, hover"),
    ("muted", "navy", 3.0, "form control / secondary button borders"),
    ("navy", "white", 4.5, "text on light documents"),
    ("blue-text-on-light", "white", 4.5, "links on light documents (owner-supplied)"),
    ("muted-on-light", "white", 4.5, "secondary text on light documents (proposed)"),
]
# Pairings that FAIL and must not be used for text.
FORBIDDEN = [("white", "blue"), ("blue", "white"), ("blue", "silver"), ("muted", "white"), ("border", "bg")]

fail = 0
print(f"{'fg':20} {'bg':12} {'ratio':>6} {'min':>4}  usage")
for fg, bg, mn, use in REQUIRED:
    r = ratio(fg, bg); ok = r >= mn; fail += not ok
    print(f"{fg:20} {bg:12} {r:6.2f} {mn:4}  {'PASS' if ok else 'FAIL'}  {use}")
print("\nNot permitted for text (below 4.5:1):")
for fg, bg in FORBIDDEN:
    print(f"  {fg} on {bg}: {ratio(fg, bg):.2f}")
sys.exit(1 if fail else 0)
