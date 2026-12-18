"""Draw an animated SVG from GitHub's public contribution calendar."""
import json
import os
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

def calendar():
    query = """{ user(login:"arupb4531") { contributionsCollection {
      contributionCalendar { weeks { contributionDays { date weekday contributionCount contributionLevel } } }
    } } }"""
    request = Request("https://api.github.com/graphql", json.dumps({"query":query}).encode(),
        {"Authorization":"Bearer " + os.environ["GH_TOKEN"], "Content-Type":"application/json"})
    with urlopen(request, timeout=30) as response:
        data = json.load(response)
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]

def render(weeks):
    days = [day for week in weeks for day in week["contributionDays"]]
    total = sum(d["contributionCount"] for d in days)
    active = sum(d["contributionCount"] > 0 for d in days)
    colors = dict(zip("NONE FIRST_QUARTILE SECOND_QUARTILE THIRD_QUARTILE FOURTH_QUARTILE".split(),
                      ["#212343","#493c8a","#9964f7","#ff809e","#ffdb94"]))
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 300" width="1120" height="300">
<title>{total} contributions on {active} active days, {days[0]["date"]} to {days[-1]["date"]}</title>
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#171534"/><stop offset="1" stop-color="#090c21"/></linearGradient></defs>
<style>text{{font:16px monospace;fill:#bbb9df}}.label{{font:bold 21px monospace;fill:#fff1d6}}@media(prefers-reduced-motion:reduce){{.moving{{display:none}}}}</style>
<rect width="1120" height="300" rx="18" fill="url(#sky)"/>
<text x="32" y="40" class="label">STAR COURIER</text>
<text x="1086" y="40" text-anchor="end" class="label">{total:,} contributions · {active} active days</text>''']
    step = 1056 / len(weeks)
    route = []
    last_label = -4
    for i,week in enumerate(weeks):
        x = 32 + step*i
        peak = max(week["contributionDays"],key=lambda d:d["contributionCount"])
        y = 106+peak["weekday"]*19 if peak["contributionCount"] else 163
        route.append(f"{x+8:.1f},{y}")
        for day in week["contributionDays"]:
            when = date.fromisoformat(day["date"])
            if when.day == 1 and i-last_label>=4 and i<len(weeks)-1:
                svg.append(f'<text x="{x:.1f}" y="80">{when:%b}</text>')
                last_label=i
            color=colors[day["contributionLevel"]]
            svg.append(f'<rect x="{x:.1f}" y="{98+19*day["weekday"]}" width="16" height="16" rx="3" fill="{color}"/>')
    path="M"+" L".join(route)
    svg.append(f'''<path d="{path}" fill="none" stroke="#97f5ff" stroke-width="1.5" stroke-dasharray="3 6" opacity=".52"/>
<g class="moving"><animateMotion dur="24s" repeatCount="indefinite" path="{path}"/>
<path fill="#61efff" d="M-10 -4H-22L-30 0L-22 4H-10Z"/><path fill="#fff7dd" stroke="#15102b" stroke-width="2" d="M-16 -14 L15 0 L-16 14 L-9 0Z"/>
<path fill="#fa618e" d="M-10 -8L-4 -7L3 -2H-6ZM-10 8L-4 7L3 2H-6Z"/>
<rect x="-4" y="-2" width="8" height="4" fill="#343769"/></g>
<text x="32" y="272">{days[0]["date"]}  /  {days[-1]["date"]}</text>
<text x="874" y="272" text-anchor="end">Less</text>''')
    for i,c in enumerate(colors.values()):
        svg.append(f'<rect x="{887+i*24}" y="258" width="16" height="16" rx="3" fill="{c}"/>')
    return "\n".join(svg+['<text x="1019" y="272">More</text></svg>'])

if __name__ == "__main__":
    out=Path("assets/flight.svg")
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(calendar()),encoding="utf8")
