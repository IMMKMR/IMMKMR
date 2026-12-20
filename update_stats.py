"""Fetch live GitHub GraphQL stats for IMMKMR and regenerate stats.svg & langs.svg."""
import json
import os
import urllib.request

USERNAME = os.environ.get("GH_USERNAME", "IMMKMR")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
OUT = os.path.join(os.path.dirname(__file__), "assets")
MONO = "ui-monospace, SFMono-Regular, 'Fira Code', Menlo, Monaco, Consolas, monospace"

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER) {
      totalCount
      nodes {
        isPrivate
        languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount } }
      }
    }
  }
}
"""

def fetch_data():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8"),
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "immkmr-readme-stats",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    return payload["data"]["user"]

def build_sparkline(weeks):
    totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks[-26:]]
    if not totals:
        return "28,144 892,144"
    hi = max(totals) or 1
    pts = []
    for i, val in enumerate(totals):
        x = 28 + (i / max(1, len(totals) - 1)) * 864
        y = 148 - (val / hi) * 22
        pts.append(f"{x:.1f},{y:.1f}")
    return " ".join(pts)

def main():
    if not TOKEN:
        raise SystemExit("Missing GITHUB_TOKEN / GH_TOKEN environment variable.")
    u = fetch_data()
    repos = u["repositories"]["nodes"]
    total_repos = u["repositories"]["totalCount"]
    public_repos = sum(1 for r in repos if not r["isPrivate"])
    cc = u["contributionsCollection"]
    total_contribs = cc["contributionCalendar"]["totalContributions"]
    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    total_act = commits + cc["totalPullRequestContributions"] + cc["totalIssueContributions"]
    commit_pct = round(commits * 100 / total_act) if total_act else 0
    spark = build_sparkline(cc["contributionCalendar"]["weeks"])

    stats_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 166" width="920" height="166" role="img" aria-label="GitHub Stats">
  <defs>
    <linearGradient id="sparkGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.15"/>
      <stop offset="50%" stop-color="#fbbf24" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.55"/>
    </linearGradient>
    <clipPath id="sc"><rect width="920" height="166" rx="14"/></clipPath>
  </defs>
  <style>
    .num {{ font-family: {MONO}; font-size: 32px; font-weight: 800; fill: #fbbf24; }}
    .lbl {{ font-family: {MONO}; font-size: 10.5px; fill: #94a3b8; letter-spacing: 1.5px; }}
  </style>
  <g clip-path="url(#sc)">
    <rect width="920" height="166" fill="#0d1117"/>
    <text x="28" y="32" font-family="{MONO}" font-size="11.5" fill="#cbd5e1" letter-spacing="2">GITHUB ACTIVITY  •  @{USERNAME.upper()}</text>
    <text x="892" y="32" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="#38bdf8" letter-spacing="1">AUTO-UPDATED DAILY</text>
    <line x1="28" y1="44" x2="892" y2="44" stroke="#1e293b" stroke-width="1"/>
    <g transform="translate(28, 92)"><text class="num">{total_contribs:,}</text><text y="22" class="lbl">CONTRIBUTIONS (1Y)</text></g>
    <line x1="262" y1="60" x2="262" y2="122" stroke="#1e293b" stroke-width="1"/>
    <g transform="translate(290, 92)"><text class="num">{total_repos}</text><text y="22" class="lbl">TOTAL REPOS</text></g>
    <line x1="468" y1="60" x2="468" y2="122" stroke="#1e293b" stroke-width="1"/>
    <g transform="translate(496, 92)"><text class="num">{public_repos}</text><text y="22" class="lbl">PUBLIC REPOS</text></g>
    <line x1="678" y1="60" x2="678" y2="122" stroke="#1e293b" stroke-width="1"/>
    <g transform="translate(706, 92)"><text class="num">{commit_pct}%</text><text y="22" class="lbl">COMMIT RATIO</text></g>
    <polyline points="{spark}" fill="none" stroke="url(#sparkGrad)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1000" stroke-dashoffset="1000">
      <animate attributeName="stroke-dashoffset" from="1000" to="0" dur="2.2s" fill="freeze"/>
    </polyline>
    <rect x="0.75" y="0.75" width="918.5" height="164.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.4"/>
  </g>
</svg>
'''
    with open(os.path.join(OUT, "stats.svg"), "w", encoding="utf-8") as f:
        f.write(stats_svg)

    print(f"Updated stats.svg for @{USERNAME}: {total_contribs} contribs, {total_repos} repos")

if __name__ == "__main__":
    main()
