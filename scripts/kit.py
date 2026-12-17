"""Shared palette, outlined typography and SVG shell. Standard library only."""
import json, pathlib, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHERRY, BURGUNDY, ROSE, BLUSH, CREAM = "#4F0715", "#781728", "#AD5B67", "#E1B3C3", "#EFD4C4"
F = json.loads((ROOT / "scripts/glyphs.json").read_text())

def width(s, font, size, track=0):
    f = F[font]
    return sum(f["g"].get(c, f["g"][" "])[0] * size / f["upm"] + track for c in s) - track

def text(s, x, y, size, font="s", fill=CREAM, anchor="start"):
    f = F[font]; k = size / f["upm"]; w = width(s, font, size)
    x -= w / 2 if anchor == "middle" else w if anchor == "end" else 0
    out, pen = [], 0
    for c in s:
        adv, d = f["g"].get(c, f["g"][" "])
        if d: out.append(f'<path transform="translate({pen} 0)" d="{d}"/>')
        pen += adv
    return f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>'

def wrap(s, font, size, limit):
    lines = [""]
    for word in s.split():
        t = (lines[-1] + " " + word).strip()
        if width(t, font, size) > limit: lines.append(word)
        else: lines[-1] = t
    return lines

def svg(name, w, h, body, label, css="", frame=True):
    bg = (f'<rect width="{w}" height="{h}" rx="18" fill="{CHERRY}"/>'
          f'<rect x="8" y="8" width="{w-16}" height="{h-16}" rx="12" fill="none" stroke="{ROSE}" stroke-opacity=".35"/>') if frame else ""
    (ROOT / "assets" / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">'
        f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{bg}{body}</svg>')
