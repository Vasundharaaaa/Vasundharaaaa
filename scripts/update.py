"""Fetches real GitHub data and redraws the graph, stats and languages. Standard library only."""
import datetime as dt, json, os, re, sys, urllib.request
from kit import *
USER, FIRST_YEAR = "Vasundharaaaa", 2023

def get(url, token=False):
    h = {"User-Agent": "profile-readme"}
    if token and os.getenv("GITHUB_TOKEN"): h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30).read().decode()

def calendar(query=""):
    page = get(f"https://github.com/users/{USER}/contributions{query}")
    ids = {}
    for tag in re.findall(r"<td[^>]*data-date[^>]*>", page):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', tag)); ids[a["id"]] = [a["data-date"], int(a["data-level"]), 0]
    for i, t in re.findall(r'<tool-tip[^>]*for="(contribution-day[^"]*)"[^>]*>([^<]*)<', page):
        m = re.match(r"\s*([\d,]+) contribution", t)
        if m and i in ids: ids[i][2] = int(m.group(1).replace(",", ""))
    days = sorted(ids.values())
    head = re.search(r"([\d,]+)\s+contributions?\s+in", page)
    if not days or not head or int(head.group(1).replace(",", "")) != sum(d[2] for d in days):
        sys.exit("GitHub's page format changed; keeping the previous images.")
    return days

today = dt.datetime.now(dt.timezone.utc).date()
recent = [d for d in calendar() if d[0] <= today.isoformat()]
every = {}
for yr in range(FIRST_YEAR, today.year + 1):
    for d, _, n in calendar(f"?from={yr}-01-01&to={yr}-12-31"):
        if d <= today.isoformat(): every[d] = n
for d, _, n in recent: every[d] = n

longest = run = 0
for d in sorted(every):
    run = run + 1 if every[d] else 0; longest = max(longest, run)
day = today if every.get(today.isoformat()) else today - dt.timedelta(1)
current = 0
while every.get(day.isoformat()): current += 1; day -= dt.timedelta(1)
year_total = sum(d[2] for d in recent)

# Graph
start = dt.date.fromisoformat(recent[0][0]); start -= dt.timedelta((start.weekday() + 1) % 7)
FILL = [BLUSH, BURGUNDY, ROSE, BLUSH, CREAM]
cell = lambda x, y, lv, extra="": f'<rect x="{x}" y="{y}" width="11" height="11" rx="2.5" fill="{FILL[lv]}"' + (' fill-opacity=".1"' if lv == 0 else "") + f'>{extra}</rect>'
body = text("A year of contributions", 36, 52, 23, "i") + text(f"{year_total} in the last year", 764, 50, 17, "s", BLUSH, "end")
month, last_x = None, 0
for d, level, n in recent:
    date = dt.date.fromisoformat(d); off = (date - start).days; wk, wd = off // 7, off % 7
    x, y = 58 + wk * 13.5, 102 + wd * 13.5
    if date.month != month and date.day <= 14 and x - last_x > 30:
        body += text(date.strftime("%b"), x, 90, 12, "s", BLUSH); last_x = x
    month = date.month
    body += f'<g class="c" style="animation-delay:{wk*.045:.2f}s">{cell(x, y, level, f"<title>{d}: {n}</title>")}</g>'
for i, l in [(1, "Mon"), (3, "Wed"), (5, "Fri")]: body += text(l, 26, 111.5 + i * 13.5, 12, "s", BLUSH)
body += text(f"{recent[0][0]} to {recent[-1][0]}", 36, 224, 12, "s", BLUSH) + text("Less", 650, 224, 12, "s", BLUSH, "end") + text("More", 735, 224, 12, "s", BLUSH)
body += "".join(cell(658 + i * 15, 214, i) for i in range(5))
svg("contributions.svg", 800, 244, body, f"Contribution calendar: {year_total} contributions in the last year",
    ".c{animation:c 14s ease-out infinite both}@keyframes c{0%{opacity:.15}7%,93%{opacity:1}100%{opacity:.15}}")

# Stats
repos = set()
for page in range(1, 5):
    found = re.findall(rf'href="/{USER}/([\w.-]+)"\s+itemprop="name codeRepository"', get(f"https://github.com/{USER}?tab=repositories&page={page}"))
    if not found: break
    repos |= set(found)
if not repos: sys.exit("Could not read the repository list.")
cells = [(sum(every.values()), f"contributions since {min(d for d in every if every[d])[:4]}"), (current, "current streak, days"), (longest, "longest streak, days"),
         (year_total, "in the last year"), (sum(1 for d in recent if d[2]), "active days this year"), (len(repos), "public repositories")]
body = ""
for i, (v, l) in enumerate(cells):
    x, y = 150 + (i % 3) * 250, 76 + (i // 3) * 112
    body += text(str(v), x, y, 40, "d", CREAM if i < 3 else BLUSH, "middle") + text(l, x, y + 30, 15, "s", BLUSH, "middle")
body += f'<path d="M275 40V220M525 40V220M50 134H750" stroke="{ROSE}" stroke-opacity=".35"/>'
svg("stats.svg", 800, 250, body, "GitHub statistics. " + ", ".join(f"{v} {l}" for v, l in cells))

# Languages (bytes per language, own non-fork repositories)
try:
    langs = {}
    for r in json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner", True)):
        if r["fork"] or r["name"] == USER: continue
        for k, v in json.loads(get(r["languages_url"], True)).items(): langs[k] = langs.get(k, 0) + v
    note = "By code size, from the GitHub API"
except Exception as e:
    if os.getenv("GITHUB_ACTIONS"): sys.exit(f"Language lookup failed: {e}")
    langs = json.loads((ROOT / "scripts/languages-seed.json").read_text())
    note = "Estimate from file sizes until the first workflow run"
langs.pop("TypeScript", None)
note = note.replace("By code size", "Selected languages, by code size")
top = sorted(langs.items(), key=lambda kv: -kv[1])[:6]; s = sum(langs.values())
body = text("Most used languages", 36, 52, 23, "i") + text(note, 764, 50, 13, "s", BLUSH, "end")
for i, (k, v) in enumerate(top):
    y = 90 + i * 30; w = max(6, 470 * v / top[0][1])
    body += text(k, 36, y + 11, 15) + f'<rect x="190" y="{y}" width="{w:.0f}" height="12" rx="6" fill="{[CREAM,BLUSH,ROSE][min(i,2)]}" class="w" style="animation-delay:{i*.15}s"/>' + text(f"{100*v/s:.1f}%", 764, y + 11, 14, "s", BLUSH, "end")
svg("languages.svg", 800, 100 + len(top) * 30, body, "Most used languages: " + ", ".join(f"{k} {100*v/s:.1f}%" for k, v in top),
    ".w{transform-origin:190px 0;animation:w 1.4s ease-out both}@keyframes w{from{transform:scaleX(.15)}}")
print("total", sum(every.values()), "year", year_total, "current", current, "longest", longest, "repos", len(repos), top)
