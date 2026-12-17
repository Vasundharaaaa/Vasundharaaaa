"""Rebuilds assets/banner.svg only. Run: python scripts/build_banner.py"""
import random
from kit import *
random.seed(11)
def path(pts): return "M" + "L".join(f"{x} {y}" for x, y in pts)
def hexagon(cx, cy, r): return path([(cx, cy-r), (cx+r*.866, cy-r*.5), (cx+r*.866, cy+r*.5), (cx, cy+r), (cx-r*.866, cy+r*.5), (cx-r*.866, cy-r*.5)]) + "Z"

defs = (f'<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2=".4"><stop offset=".35" stop-color="{BURGUNDY}" stop-opacity="0"/><stop offset="1" stop-color="{BURGUNDY}" stop-opacity=".9"/></linearGradient>'
        f'<radialGradient id="l"><stop stop-color="{ROSE}" stop-opacity=".32"/><stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="h"><stop stop-color="{BLUSH}" stop-opacity=".55"/><stop offset="1" stop-color="{BLUSH}" stop-opacity="0"/></radialGradient></defs>')
body = defs + (f'<rect x="9" y="9" width="1182" height="402" rx="12" fill="url(#a)"/>'
    f'<path d="M640 411L880 9H1010L770 411Z" fill="{BURGUNDY}" fill-opacity=".22"/><path d="M850 411L1090 9H1140L900 411Z" fill="{ROSE}" fill-opacity=".07"/>'
    f'<ellipse cx="920" cy="210" rx="290" ry="200" fill="url(#l)"/>')

# Far layer: faint mesh
far = [(640,70),(712,128),(668,232),(735,330),(810,52),(1095,44),(1160,122),(1138,262),(1166,362),(1040,378),(885,372),(780,180)]
links = [(0,1),(1,4),(1,11),(11,2),(2,3),(3,10),(10,9),(9,8),(8,7),(7,6),(6,5),(4,11),(7,9)]
body += f'<g class="far"><path d="{"".join(path([far[a], far[b]]) for a,b in links)}" fill="none" stroke="{ROSE}" stroke-opacity=".35"/>'
body += "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{ROSE}"/>' for x,y in far) + '</g>'

# Circuit traces into a hexagonal core, with travelling pulses
traces = [[(710,100),(790,100),(850,160),(878,184)], [(700,300),(775,300),(830,245),(878,236)], [(920,162),(920,112),(968,64),(1050,64)],
          [(962,184),(1000,184),(1042,142),(1125,142)], [(962,236),(1010,236),(1070,296),(1120,296)], [(920,258),(920,305),(880,345),(805,345)]]
for i, t in enumerate(traces):
    d, (x, y) = path(t), t[0] if t[0][0] < 800 or t[0][1] > 300 else t[-1]
    if i in (2, 5): x, y = t[-1]
    body += (f'<path d="{d}" fill="none" stroke="{ROSE}" stroke-width="1.3"/>'
             f'<path d="{d}" pathLength="100" fill="none" stroke="{CREAM}" stroke-width="2" stroke-linecap="round" stroke-dasharray="7 143" class="s" style="animation-delay:-{i*1.3:.1f}s"/>'
             f'<circle cx="{x}" cy="{y}" r="16" fill="url(#h)" class="q" style="animation-delay:-{i*.8:.1f}s"/><circle cx="{x}" cy="{y}" r="4" fill="{CHERRY}" stroke="{BLUSH}" stroke-width="1.6"/>')
    mx, my = t[1]; body += f'<rect x="{mx-2.5}" y="{my-2.5}" width="5" height="5" fill="{BLUSH}"/>'
body += (f'<path d="{hexagon(920,210,74)}" fill="none" stroke="{ROSE}" stroke-opacity=".5" stroke-dasharray="26 8" class="m"/>'
         f'<path d="{hexagon(920,210,52)}" fill="{CHERRY}" stroke="{BLUSH}" stroke-width="1.5"/><path d="{hexagon(920,210,40)}" fill="{BURGUNDY}" stroke="{ROSE}"/>'
         f'<path d="M908 208V199a12 12 0 0 1 24 0V208" fill="none" stroke="{CREAM}" stroke-width="2"/><rect x="902" y="208" width="36" height="27" rx="4" fill="{CHERRY}" stroke="{CREAM}" stroke-width="2"/>'
         f'<path d="M920 217V226" stroke="{BLUSH}" stroke-width="2.5" stroke-linecap="round"/>')
body += "".join(f'<circle cx="{random.randint(600,1175)}" cy="{random.randint(30,390)}" r="{random.choice([1,1.4,2])}" fill="{random.choice([BLUSH,CREAM])}" class="p" style="animation-delay:-{random.random()*12:.1f}s"/>' for _ in range(26))
body += text("Vasundhara",68,170,94,"d") + text("Dhayalan",68,258,94,"d")
body += f'<path d="M72 296H136" stroke="{ROSE}" stroke-width="2"/>' + text("Cybersecurity  |  Software Development  |  Intelligent Systems",72,338,19,"s",BLUSH)

svg("banner.svg",1200,420,body,"Vasundhara Dhayalan. Cybersecurity, Software Development, Intelligent Systems.",
    ".s{animation:s 7s linear infinite}@keyframes s{from{stroke-dashoffset:7}to{stroke-dashoffset:-143}}"
    ".q{animation:q 5s ease-in-out infinite}@keyframes q{0%,100%{opacity:.25}50%{opacity:.9}}"
    ".m{animation:m 8s linear infinite}@keyframes m{to{stroke-dashoffset:-68}}"
    ".far{animation:far 14s ease-in-out infinite}@keyframes far{50%{transform:translate(-6px,4px);opacity:.65}}"
    ".p{animation:p 12s ease-in-out infinite}@keyframes p{0%,100%{opacity:.15;transform:translateY(0)}50%{opacity:.6;transform:translateY(-12px)}}")
