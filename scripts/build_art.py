"""Rebuilds the hand-designed artwork. Run after editing: python scripts/build_art.py"""
import random, re
from kit import *
random.seed(7)

intro = ("I study Computer Science and Engineering with a specialisation in Cybersecurity. "
         "I like building things that make security easier to see: attack-path analysis, detection labs and decoy files.")
y, body = 62, ""
for line in wrap(intro,"d",22,600): body += text(line,400,y,22,"d",CREAM,"middle"); y += 32
for i,row in enumerate(["Cybersecurity  ·  Software development  ·  Artificial intelligence","Cloud computing  ·  Security automation  ·  Intelligent systems"]):
    body += text(row,400,y+20+i*26,14,"s",BLUSH,"middle")
svg("about.svg",800,y+72,body,intro+" Interests: cybersecurity, software development, artificial intelligence, cloud computing, security automation, intelligent systems.")

for slug,title in [("work","Selected work"),("stack","Toolkit"),("activity","Activity"),("contact","Get in touch")]:
    w = width(title,"i",28)
    line = lambda a,b: f'<path d="M{a:.0f} 34H{b:.0f}" stroke="{ROSE}" stroke-opacity=".6"/><path d="M{a:.0f} 34H{b:.0f}" stroke="{BLUSH}" stroke-width="2.5" stroke-dasharray="44 600" class="g"/>'
    body = f'<rect width="800" height="68" rx="34" fill="{CHERRY}"/>' + line(40,400-w/2-24) + line(400+w/2+24,760) + text(title,400,43,28,"i",CREAM,"middle")
    svg(f"h-{slug}.svg",800,68,body,title,".g{animation:g 6s linear infinite}@keyframes g{from{stroke-dashoffset:44}to{stroke-dashoffset:-600}}",False)

ICONS = ROOT.parent / "b/node_modules/simple-icons/icons"
def icon(slug,x,y,s=34):
    f = ICONS / f"{slug}.svg"
    if not f.exists(): return text(slug,x+s/2,y+s*.72,17,"s",CREAM,"middle")
    d = re.search(r' d="([^"]+)"', f.read_text()).group(1)
    return f'<path fill="{CREAM}" transform="translate({x} {y}) scale({s/24:.3f})" d="{d}"/>'
groups = [("Languages",[("cplusplus","C++"),("python","Python"),("SQL","SQL")]),
 ("Development",[("html5","HTML"),("css3","CSS"),("javascript","JavaScript"),("git","Git"),("github","GitHub")]),
 ("Security",[("linux","Linux"),("kalilinux","Kali Linux"),("wireshark","Wireshark"),("Nmap","Nmap"),("Wazuh","Wazuh"),("elasticstack","ELK Stack")]),
 ("Platforms",[("visualstudiocode","VS Code"),("docker","Docker"),("amazonaws","AWS"),("mysql","MySQL")])]
body, y, n = "", 30, 0
for title, items in groups:
    body += text(title,32,y+38,21,"i",BLUSH)
    for i,(slug,label) in enumerate(items):
        x = 196 + i*82
        body += (f'<g class="u" style="animation-delay:-{n*.37:.2f}s"><rect x="{x}" y="{y}" width="72" height="62" rx="14" fill="{BURGUNDY}" stroke="{ROSE}" stroke-opacity=".6"/>'
                 f'{icon(slug,x+19,y+14)}</g>' + text(label,x+36,y+72,13,"s",CREAM,"middle")); n += 1
    y += 108
svg("toolkit.svg",800,y+10,body,"Toolkit. " + " ".join(f"{t}: {', '.join(l for _,l in i)}." for t,i in groups),
    ".u{animation:u 5s ease-in-out infinite}@keyframes u{50%{transform:translateY(-4px)}}")

def art(kind):
    c = f'stroke="{BLUSH}" stroke-width="2" fill="none"'
    dot = lambda x,y,i,r=9: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROSE}" stroke="{CREAM}" class="p" style="animation-delay:{i*.5}s"/>'
    if kind=="graph": return f'<path d="M40 160L85 85L150 115L195 55M85 85L105 195L180 180L150 115" {c} class="m"/>' + "".join(dot(x,y,i) for i,(x,y) in enumerate([(40,160),(85,85),(150,115),(195,55),(105,195),(180,180)]))
    if kind=="soc": return "".join(f'<circle cx="118" cy="122" r="{r}" {c} stroke-opacity=".45"/>' for r in (30,60,90)) + f'<g class="s"><path d="M118 122L118 32A90 90 0 0 1 196 77Z" fill="{ROSE}" fill-opacity=".45"/></g>' + dot(150,90,0,5)+dot(70,150,3,5)+dot(160,165,6,5)
    if kind=="food": return f'<path d="M55 130H181C181 175 153 200 118 200S55 175 55 130Z" {c}/><path d="M118 130C118 90 140 62 175 55C178 92 155 120 118 130ZM118 130C105 105 85 95 62 95C68 118 90 132 118 130" {c} class="m"/>' + dot(95,165,0,7)+dot(125,172,1,7)+dot(150,160,2,7)
    return f'<path d="M62 42H142L174 74V200H62ZM142 42V74H174" {c}/><path d="M82 100H154M82 122H154M82 144H125" {c} class="m"/>' + dot(154,176,0,17) + f'<circle cx="154" cy="176" r="28" {c} class="p"/>'
projects = [
 ("pathwise","PathWise","Identity attack-path analysis","Models identities, roles and assets as a graph, traces attack paths, scores risk and simulates permission cuts. Runs on synthetic data.",["Python","Streamlit","NetworkX","Plotly"],"graph"),
 ("retray","ReTray","Surplus food redistribution","Verified restaurants list surplus food and coordinate pickups with recipient organisations and volunteers, with AI-assisted listing.",["Express","Prisma","Role-based access","AI-assisted"],"food"),
 ("soc","SOC Lab","Ransomware detection","A lab that collects Windows endpoint logs with Sysmon and NXLog, then analyses them in Wazuh and ELK with custom detection rules.",["Wazuh","ELK Stack","Sysmon","NXLog"],"soc"),
 ("decoydocs","DecoyDocs","Deception-based access alerts","Decoy documents for spotting unwanted access: one script writes a local access record, another sends an email alert.",["Python","SMTP","Decoy PDFs"],"doc")]
for slug,name,kicker,desc,tags,kind in projects:
    body = f'<rect x="24" y="24" width="236" height="252" rx="14" fill="{BURGUNDY}"/><g transform="translate(24 28)">{art(kind)}</g>'
    body += text(name,290,80,36,"d") + text(kicker,290,108,18,"i",BLUSH)
    y = 144
    for l in wrap(desc,"s",15,470): body += text(l,290,y,15); y += 24
    x = 290
    for t in tags:
        w = width(t,"s",14)+22
        body += f'<rect x="{x:.0f}" y="232" width="{w:.0f}" height="28" rx="14" fill="{BURGUNDY}" stroke="{ROSE}"/>' + text(t,x+11,251,14); x += w+8
    svg(f"{slug}.svg",800,300,body,f"{name}: {desc} Built with {', '.join(tags)}.",
        ".p{animation:p 3s ease-in-out infinite}@keyframes p{50%{opacity:.4}}.m{stroke-dasharray:14 6;animation:m 6s linear infinite}@keyframes m{to{stroke-dashoffset:-80}}"
        ".s{transform-origin:118px 122px;animation:s 7s linear infinite}@keyframes s{to{transform:rotate(360deg)}}")

for slug,label,ic in [("linkedin","LinkedIn","linkedin"),("github","GitHub","github"),("email","Email","gmail")]:
    body = f'<rect x="1" y="1" width="178" height="52" rx="26" fill="{CHERRY}" stroke="{ROSE}" stroke-width="1.5"/>' + icon(ic,34,16,22) + text(label,72,34,19,"s",BLUSH)
    svg(f"btn-{slug}.svg",180,54,body,label,"",False)
