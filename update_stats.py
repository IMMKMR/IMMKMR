"""Fetch live GitHub GraphQL stats for IMMKMR and regenerate activity-heatmap.svg & stats.svg."""
import json
import os
import subprocess
import urllib.request

HERE = os.path.dirname(__file__)
USERNAME = os.environ.get("GH_USERNAME", "IMMKMR")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER) {
      totalCount
      nodes { isPrivate stargazerCount }
    }
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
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

def main():
    if not TOKEN:
        raise SystemExit("Missing GITHUB_TOKEN / GH_TOKEN environment variable.")
    data = fetch_data()
    with open(os.path.join(HERE, "gh_snapshot.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    subprocess.run(["python", os.path.join(HERE, "build_interactive.py")], check=True)
    print(f"Auto-updated activity-heatmap.svg & stats.svg for @{USERNAME}")

if __name__ == "__main__":
    main()
