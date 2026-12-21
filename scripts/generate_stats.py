#!/usr/bin/env python3
"""Generate the profile stats cards (light + dark) from the GitHub API.

Self-owned by design: no third-party card service is involved at render
time. The daily workflow (.github/workflows/stats.yml) runs this script
and commits assets/stats-light.svg / assets/stats-dark.svg back to the repo.
"""
import json
import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

LOGIN = os.environ.get("GITHUB_REPOSITORY_OWNER", "JinxX404")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    following { totalCount }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC) { totalCount }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount } }
      }
    }
  }
}
"""

THEMES = {
    "light": dict(bg="#fffaf2", panel="#ffffff", ink="#14213d", muted="#5b6b82",
                  accent="#ff6b35", teal="#0e9594", border="#e8dcc8", grid="#f0e4cf"),
    "dark": dict(bg="#0d1526", panel="#121e33", ink="#f4f1ea", muted="#9fb0c3",
                 accent="#ff8a5c", teal="#2dd4bf", border="#26334d", grid="#1b2942"),
}


def fetch():
    if not TOKEN:
        sys.exit("GH_TOKEN/GITHUB_TOKEN is required")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"Bearer {TOKEN}",
                 "Content-Type": "application/json",
                 "User-Agent": "readme-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        sys.exit(f"GraphQL errors: {payload['errors']}")
    return payload["data"]["user"]


def sparkline(weeks):
    totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    peak = max(totals) or 1
    step = 1060 / max(len(totals) - 1, 1)
    pts = " ".join(
        f"{70 + i * step:.1f},{272 - (t / peak) * 44:.1f}" for i, t in enumerate(totals)
    )
    return pts


def render(theme, stats, points):
    c = THEMES[theme]
    metrics = [
        (f"{stats['contributions']:,}", "contributions · last year"),
        (str(stats["repos"]), "public repositories"),
        (str(stats["followers"]), "followers"),
        (str(stats["following"]), "following"),
    ]
    cells = ""
    for i, (value, label) in enumerate(metrics):
        x = 70 + i * 272
        cells += (
            f'<text x="{x}" y="158" font-size="54" font-weight="800" fill="{c["ink"]}">{value}</text>'
            f'<text x="{x + 2}" y="188" font-size="19" fill="{c["muted"]}">{label}</text>'
            f'<rect x="{x + 2}" y="202" width="64" height="6" rx="3" fill="{c["accent"] if i == 0 else c["teal"]}">'
            f'<animate attributeName="width" values="18;64;64" keyTimes="0;0.6;1" dur="3s" repeatCount="indefinite"/></rect>'
        )
    dots = "".join(
        f'<circle cx="{70 + i * 46}" cy="52" r="4" fill="{c["grid"]}"/>' for i in range(24)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="GitHub stats for {LOGIN}">
  <rect width="1200" height="320" rx="24" fill="{c['bg']}"/>
  <rect x="1" y="1" width="1198" height="318" rx="23" fill="none" stroke="{c['border']}" stroke-width="2"/>
  <g font-family="'Segoe UI', system-ui, -apple-system, sans-serif">
    {dots}
    <circle cx="76" cy="86" r="7" fill="{c['teal']}">
      <animate attributeName="r" values="6;9;6" dur="2.4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="1;0.55;1" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <text x="96" y="95" font-size="27" font-weight="700" fill="{c['ink']}">GitHub, self-owned</text>
    <text x="1130" y="95" text-anchor="end" font-size="18" fill="{c['muted']}">generated in this repo · {date.today().isoformat()}</text>
    {cells}
    <polyline points="{points}" fill="none" stroke="{c['accent']}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1400" stroke-dashoffset="1400">
      <animate attributeName="stroke-dashoffset" values="1400;0;0" keyTimes="0;0.55;1" dur="7s" repeatCount="indefinite"/>
    </polyline>
    <text x="70" y="300" font-size="17" fill="{c['muted']}">weekly contributions, last 12 months — no third-party card service</text>
  </g>
</svg>
'''


def main():
    user = fetch()
    calendar = user["contributionsCollection"]["contributionCalendar"]
    stats = {
        "contributions": calendar["totalContributions"],
        "repos": user["repositories"]["totalCount"],
        "followers": user["followers"]["totalCount"],
        "following": user["following"]["totalCount"],
    }
    points = sparkline(calendar["weeks"])
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for theme in THEMES:
        (out / f"stats-{theme}.svg").write_text(render(theme, stats, points), encoding="utf-8")
    print(stats)


if __name__ == "__main__":
    main()
