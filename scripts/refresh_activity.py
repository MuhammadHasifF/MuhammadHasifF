"""Refresh public GitHub statistics and recent merged PRs. Standard library only."""
import datetime as dt
import html
import json
import os
import pathlib
import re
import urllib.parse
import urllib.request

USER = "MuhammadHasifF"
ROOT = pathlib.Path(__file__).resolve().parent.parent
TOKEN = os.environ.get("GITHUB_TOKEN", "")
QUERY = f"author:{USER} is:pr is:merged is:public"
START, END = "<!-- ACTIVITY:START -->", "<!-- ACTIVITY:END -->"
PROFILE = f"{USER}/{USER}"

def get(path, **params):
    url = "https://api.github.com/" + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = {"Accept": "application/vnd.github+json",
               "X-GitHub-Api-Version": "2022-11-28",
               "User-Agent": "github-profile-activity"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)

def search(**kwargs):
    data = get("search/issues", q=kwargs.pop("q", QUERY), **kwargs)
    if data.get("incomplete_results"):
        raise RuntimeError("GitHub search returned incomplete results; retain previous snapshot")
    return data

def repo_name(item):
    return item["repository_url"].split("/repos/", 1)[-1]

def merged_at(item):
    return item.get("pull_request", {}).get("merged_at") or item.get("closed_at") or ""

def month_shift(date, offset):
    value = date.year * 12 + date.month - 1 + offset
    return dt.date(value // 12, value % 12 + 1, 1)

def snapshot(now):
    first = search(sort="updated", order="desc", per_page=100, page=1)
    total = first["total_count"]
    items = first["items"]
    # Search exposes at most 1000 rows. Query monthly totals independently when
    # necessary, and obtain the latest merged items from the newest results.
    for page in range(2, min(10, (total + 99) // 100) + 1):
        items.extend(search(sort="updated", order="desc", per_page=100, page=page)["items"])
    items = list({i["id"]: i for i in items}.values())
    if total <= 1000 and len(items) != total:
        raise RuntimeError("Search changed during pagination; retain previous snapshot")
    recent = sorted((i for i in items if repo_name(i).lower() != PROFILE.lower()),
                    key=merged_at, reverse=True)[:8]
    public = 0
    for page in range(1, 101):
        repos = get(f"users/{USER}/repos", type="owner", per_page=100, page=page)
        public += sum(not r.get("private", True) and r["owner"]["login"].lower() == USER.lower() for r in repos)
        if len(repos) < 100:
            break
    else:
        raise RuntimeError("Repository pagination limit reached")
    months = [month_shift(now.date(), n) for n in range(-12, 0)]
    labels = [m.strftime("%b").upper() for m in months]
    if total <= 1000:
        counts = [sum(merged_at(i).startswith(m.strftime("%Y-%m")) for i in items) for m in months]
    else:
        counts = [search(q=QUERY + " merged:" + m.isoformat() + ".." +
                         (month_shift(m, 1) - dt.timedelta(days=1)).isoformat(),
                         per_page=1)["total_count"] for m in months]
    return public, total, labels, counts, recent

def chart(public, total, labels, counts, stamp):
    maxval = max(1, *counts)
    bars = []
    for i, (label, value) in enumerate(zip(labels, counts)):
        x = 355 + i * 51.2
        h = max(2, 132 * value / maxval)
        fill = "url(#recent)" if i == 11 else "url(#standard)"
        bars.append(f'<rect x="{x}" y="{199-h}" width="33" height="{h}" rx="3" fill="{fill}"/>'
                    f'<text x="{x+16.5}" y="{191-h}" text-anchor="middle" fill="#f4f1dc" font-size="13">{value}</text>'
                    f'<text x="{x+16.5}" y="220" text-anchor="middle" fill="#e2d9ba" font-size="11">{label}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="265" viewBox="0 0 1000 265" role="img" aria-labelledby="title">
<title id="title">Public GitHub activity: {public} repositories, {total} merged pull requests</title>
<defs>
  <linearGradient id="field" x2="100%" y2="92%">
    <stop stop-color="#23372b"/><stop offset=".55" stop-color="#384730"/><stop offset="1" stop-color="#4b3e29"/>
  </linearGradient>
  <linearGradient id="standard" x2="0" y2="100%">
    <stop stop-color="#c8d3a1"/><stop offset="1" stop-color="#829762"/>
  </linearGradient>
  <linearGradient id="recent" x2="0" y2="100%">
    <stop stop-color="#f0d099"/><stop offset="1" stop-color="#b28a52"/>
  </linearGradient>
</defs>
<rect x="1" y="1" width="998" height="263" rx="17" fill="url(#field)" stroke="#8f8666"/>
<rect x="13" y="13" width="298" height="239" rx="13" fill="#19281e" fill-opacity=".54"/>
<path d="M323 24v216M350 199H970M350 159H970M350 119H970M350 79H970" stroke="#bfc693" stroke-opacity=".31" fill="none"/>
<g font-family="Arial, sans-serif">
<text x="28" y="35" fill="#d8d9b7" font-size="12" letter-spacing="2">PUBLIC REPOSITORIES</text>
<text x="26" y="91" fill="#f5f2df" font-size="48" font-family="Georgia,serif">{public}</text>
<text x="28" y="127" fill="#d8d9b7" font-size="12" letter-spacing="2">MERGED PULL REQUESTS</text>
<text x="26" y="183" fill="#f5f2df" font-size="48" font-family="Georgia,serif">{total}</text>
<text x="28" y="234" fill="#d8d9b7" font-size="13">Updated {stamp} SGT · public only</text>
<text x="350" y="35" fill="#e2d9ba" font-size="13" letter-spacing="1.7">MERGED PRS / LAST 12 COMPLETE MONTHS</text>
{''.join(bars)}
<text x="350" y="242" fill="#e2d9ba" font-size="12">Authored PRs in public repositories · includes own and shared repositories</text>
</g></svg>
'''

def safe_text(value):
    return html.escape(" ".join(str(value).split()), quote=True)

def render_feed(public, total, recent, stamp):
    lines = [f"**{public} public repositories · {total} public merged PRs** (includes this profile repository)",
             "", "### Recent merged pull requests", ""]
    for item in recent:
        url = item["html_url"]
        if not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/pull/\d+", url):
            raise RuntimeError("Unexpected PR URL")
        lines.append("- " + chr(96) + merged_at(item)[:10] + chr(96) + " · "
                     + f'<a href="{html.escape(url, quote=True)}">{safe_text(item["title"])}</a>'
                     + f' — <sub>{safe_text(repo_name(item))}</sub>')
    if not recent:
        lines.append("No public merged project pull requests found.")
    lines.extend(["", f"<sub>Last refreshed: {stamp} SGT. Recent feed excludes profile maintenance.</sub>"])
    return "\n".join(lines)

def main():
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    stamp = now.date().isoformat()
    public, total, labels, counts, recent = snapshot(now)
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise RuntimeError("Activity markers missing or duplicated")
    before, remainder = readme.split(START)
    _, after = remainder.split(END)
    new = before + START + "\n" + render_feed(public, total, recent, stamp) + "\n" + END + after
    svg = chart(public, total, labels, counts, stamp)
    # Validate XML before replacing files; API or parse errors leave the prior data intact.
    import xml.etree.ElementTree as ET
    ET.fromstring(svg)
    readme_path.write_text(new, encoding="utf-8")
    (ROOT / "assets" / "activity.svg").write_text(svg, encoding="utf-8")
    print(f"Refreshed {public} repositories and {total} merged PRs")

if __name__ == "__main__":
    main()
