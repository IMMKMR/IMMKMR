import json
import os

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

MONO = "ui-monospace, SFMono-Regular, 'Fira Code', Menlo, Monaco, Consolas, monospace"

with open(os.path.join(HERE, "gh_snapshot.json"), encoding="utf-8") as f:
    GH = json.load(f)

def ghost_path(scale=1.0):
    return (
        f"M {-36*scale:.1f} {-12*scale:.1f} "
        f"C {-36*scale:.1f} {-44*scale:.1f}, {36*scale:.1f} {-44*scale:.1f}, {36*scale:.1f} {-12*scale:.1f} "
        f"L {36*scale:.1f} {30*scale:.1f} "
        f"C {30*scale:.1f} {22*scale:.1f}, {23*scale:.1f} {22*scale:.1f}, {18*scale:.1f} {30*scale:.1f} "
        f"C {12*scale:.1f} {38*scale:.1f}, {5*scale:.1f} {38*scale:.1f}, {0*scale:.1f} {30*scale:.1f} "
        f"C {-5*scale:.1f} {22*scale:.1f}, {-12*scale:.1f} {22*scale:.1f}, {-18*scale:.1f} {30*scale:.1f} "
        f"C {-23*scale:.1f} {38*scale:.1f}, {-30*scale:.1f} {38*scale:.1f}, {-36*scale:.1f} {30*scale:.1f} Z"
    )

def ghost_white_eyes(scale=1.0):
    ex = 12.5 * scale
    ey = -11.5 * scale
    rx = 6.0 * scale
    ry = 7.2 * scale
    return (
        f'<ellipse cx="{-ex:.1f}" cy="{ey:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#fffbeb"/>'
        f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#fffbeb"/>'
    )

def mini_ghost(scale=0.34):
    return (
        f'<path d="{ghost_path(scale)}" fill="#fbbf24"/>'
        + ghost_white_eyes(scale)
    )

def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# Compute real stats from snapshot
cc = GH["contributionsCollection"]
cal = cc["contributionCalendar"]
weeks = cal["weeks"]
total_contribs = cal["totalContributions"]
total_repos = GH["repositories"]["totalCount"]
public_repos = sum(1 for r in GH["repositories"]["nodes"] if not r["isPrivate"])
stars = sum(r["stargazerCount"] for r in GH["repositories"]["nodes"])
commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
prs = cc["totalPullRequestContributions"]
issues = cc["totalIssueContributions"]
reviews = cc["totalPullRequestReviewContributions"]

# Longest streak
longest, cur = 0, 0
for w in weeks:
    for d in w["contributionDays"]:
        if d["contributionCount"] > 0:
            cur += 1
            if cur > longest:
                longest = cur
        else:
            cur = 0

# Monthly totals (last 12 months)
months_map = {}
for w in weeks:
    for d in w["contributionDays"]:
        m = d["date"][:7]
        months_map[m] = months_map.get(m, 0) + d["contributionCount"]
monthly = sorted(months_map.items())[-12:]
month_names = ["j", "f", "m", "a", "m", "j", "j", "a", "s", "o", "n", "d"]

# ---------------------------------------------------------------------------
# 1. PROJECT CARDS — Each with a DIFFERENT physical ghost interaction!
# ---------------------------------------------------------------------------
def base_card(filename, title, desc1, desc2, pills, interaction_svg):
    pill_svg = []
    px = 24
    for label in pills:
        pw = max(48, len(label) * 7.0 + 18)
        pill_svg.append(
            f'<rect x="{px:.0f}" y="114" width="{pw:.0f}" height="22" rx="11" fill="#111827" stroke="#263042" stroke-width="1"/>'
            f'<text x="{px + pw/2:.1f}" y="129" text-anchor="middle" font-family="{MONO}" font-size="10.2" fill="#94a3b8">{label}</text>'
        )
        px += pw + 8

    write(filename, f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 156" width="450" height="156" role="img" aria-label="{title}">
  <defs>
    <filter id="gg" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="pc"><rect width="450" height="156" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#pc)">
    <rect width="450" height="156" fill="#0d1117"/>
    <text x="24" y="38" font-family="{MONO}" font-size="16" font-weight="700" fill="#f8fafc">{title}</text>
    <text x="424" y="38" text-anchor="end" font-family="{MONO}" font-size="16" fill="#64748b">→</text>
    <text x="24" y="66" font-family="{MONO}" font-size="11.2" fill="#94a3b8">{desc1}</text>
    <text x="24" y="84" font-family="{MONO}" font-size="11.2" fill="#94a3b8">{desc2}</text>
    {"".join(pill_svg)}
    {interaction_svg}
    <rect x="0.75" y="0.75" width="448.5" height="154.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.3"/>
  </g>
</svg>
''')

# TIGE — featured full-width card with animated 3-frame temporal inheritance filmstrip
def featured_card(filename, title, badge, desc1, desc2, pills, interaction_svg):
    pill_svg = []
    px = 24
    for label in pills:
        pw = max(48, len(label) * 7.0 + 18)
        pill_svg.append(
            f'<rect x="{px:.0f}" y="114" width="{pw:.0f}" height="22" rx="11" fill="#111827" stroke="#263042" stroke-width="1"/>'
            f'<text x="{px + pw/2:.1f}" y="129" text-anchor="middle" font-family="{MONO}" font-size="10.2" fill="#94a3b8">{label}</text>'
        )
        px += pw + 8

    write(filename, f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 156" width="920" height="156" role="img" aria-label="{title}">
  <defs>
    <filter id="gg" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="pc"><rect width="920" height="156" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#pc)">
    <rect width="920" height="156" fill="#0d1117"/>
    <text x="24" y="38" font-family="{MONO}" font-size="16" font-weight="700" fill="#f8fafc">{title}</text>
    <rect x="86" y="22" width="108" height="20" rx="10" fill="#1c1917" stroke="#fbbf24" stroke-opacity="0.45" stroke-width="1"/>
    <text x="140" y="35.5" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#fbbf24">{badge}</text>
    <text x="894" y="38" text-anchor="end" font-family="{MONO}" font-size="16" fill="#64748b">→</text>
    <text x="24" y="66" font-family="{MONO}" font-size="11.5" fill="#94a3b8">{desc1}</text>
    <text x="24" y="85" font-family="{MONO}" font-size="11.5" fill="#94a3b8">{desc2}</text>
    {"".join(pill_svg)}
    {interaction_svg}
    <rect x="0.75" y="0.75" width="918.5" height="154.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.3"/>
  </g>
</svg>
''')

featured_card("proj-tige.svg", "tige", "open source",
              "local-first ai video &amp; frame-sequence engine built on temporal pixel inheritance.",
              "my take on the nano banana 3 concept before launch — grounding dino + sam + sd inpaint.",
              ["python", "pytorch", "ai-video", "sam", "diffusers", "react"],
              f'''
              <g transform="translate(658, 44)">
                <rect x="0" y="0" width="66" height="58" rx="8" fill="#111827" stroke="#334155" stroke-width="1.2"/>
                <rect x="78" y="0" width="66" height="58" rx="8" fill="#111827" stroke="#334155" stroke-width="1.2"/>
                <rect x="156" y="0" width="66" height="58" rx="8" fill="#111827" stroke="#fbbf24" stroke-opacity="0.55" stroke-width="1.2"/>
                <text x="33" y="74" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#64748b">f01</text>
                <text x="111" y="74" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#64748b">f02</text>
                <text x="189" y="74" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#fbbf24">f03</text>
                <g filter="url(#gg)">
                  <g>
                    <animateTransform attributeName="transform" type="translate" values="33 30;111 30;189 30;111 30;33 30" keyTimes="0;0.25;0.5;0.75;1" dur="4.2s" repeatCount="indefinite"/>
                    {mini_ghost(0.32)}
                  </g>
                </g>
              </g>
              ''')

# SafeEcho — ghost peeking out from the right edge behind a pulsing radar dot
base_card("proj-safeecho.svg", "safeecho",
          "ai-powered scam call &amp; deepfake guard",
          "for seniors with real-time alerts.",
          ["python", "firebase", "ai"],
          f'''
          <circle cx="386" cy="118" r="8" fill="none" stroke="#fbbf24" stroke-width="1.2">
            <animate attributeName="r" values="6;22" dur="2.2s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values="0.8;0" dur="2.2s" repeatCount="indefinite"/>
          </circle>
          <g filter="url(#gg)">
            <g>
              <animateTransform attributeName="transform" type="translate" values="458 118;418 118;418 118;458 118" keyTimes="0;0.3;0.7;1" dur="4.6s" repeatCount="indefinite"/>
              {mini_ghost(0.42)}
            </g>
          </g>
          ''')

# FIG2HTML — ghost hopping smoothly across the bottom stack pills!
base_card("proj-fig2html.svg", "fig2html",
          "open-source figma plugin turning designs",
          "into responsive html &amp; table emails.",
          ["typescript", "figma api", "html"],
          f'''
          <g filter="url(#gg)">
            <g>
              <animateTransform attributeName="transform" type="translate" values="54 102;118 82;176 102;240 82;176 102;118 82;54 102" dur="5.2s" repeatCount="indefinite"/>
              {mini_ghost(0.32)}
            </g>
          </g>
          ''')

# Data Visualizer — ghost riding the top of animated equalizer bars!
base_card("proj-dataviz.svg", "data-visualizer",
          "self-service bi &amp; geo-analytics app",
          "with heatmaps and instant csv uploads.",
          ["react", "leaflet", "flask"],
          f'''
          <rect x="336" y="102" width="10" height="34" rx="2" fill="#1e293b"/>
          <rect x="352" y="88" width="10" height="48" rx="2" fill="#334155"/>
          <rect x="368" y="96" width="10" height="40" rx="2" fill="#475569"/>
          <rect x="384" y="78" width="10" height="58" rx="2" fill="#fbbf24" opacity="0.85"/>
          <rect x="400" y="92" width="10" height="44" rx="2" fill="#38bdf8" opacity="0.8"/>
          <g filter="url(#gg)">
            <g>
              <animateTransform attributeName="transform" type="translate" values="341 90;357 76;373 84;389 66;405 80;389 66;341 90" dur="5.5s" repeatCount="indefinite"/>
              {mini_ghost(0.28)}
            </g>
          </g>
          ''')

# WebAR Roulette — ghost orbiting a tilted 3D ellipse ring!
base_card("proj-webar.svg", "webar-roulette",
          "browser ar face filter with a spinning",
          "3d roulette ring &amp; confetti physics.",
          ["three.js", "mediapipe"],
          f'''
          <ellipse cx="378" cy="112" rx="44" ry="13" fill="none" stroke="#334155" stroke-width="1.3" stroke-dasharray="5 4"/>
          <ellipse cx="378" cy="112" rx="16" ry="16" fill="none" stroke="#1e293b" stroke-width="1.2"/>
          <g filter="url(#gg)">
            <g>
              <animateTransform attributeName="transform" type="translate" values="334 112;378 99;422 112;378 125;334 112" dur="4.2s" repeatCount="indefinite"/>
              {mini_ghost(0.30)}
            </g>
          </g>
          ''')

# Protect Your Mind — ghost floating inside a rotating protective arc!
base_card("proj-pym.svg", "protect-your-mind",
          "endless survival game deflecting stress",
          "and burnout around your rising core.",
          ["javascript", "canvas"],
          f'''
          <g transform="translate(384, 112)">
            <circle r="24" fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="32 120" stroke-linecap="round">
              <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="3.4s" repeatCount="indefinite"/>
            </circle>
            <g filter="url(#gg)">
              <g>
                <animateTransform attributeName="transform" type="translate" values="0 3;0 -4;0 3" dur="2.6s" repeatCount="indefinite"/>
                {mini_ghost(0.34)}
              </g>
            </g>
          </g>
          ''')

# Live Playables — ghost jumping over a sliding obstacle on the bottom track!
base_card("proj-playables.svg", "live-playables",
          "seed matcher, head-tilt lane runner,",
          "maze game &amp; interactive farm game.",
          ["html5", "mediapipe", "ts"],
          f'''
          <line x1="292" y1="138" x2="430" y2="138" stroke="#334155" stroke-width="1.2"/>
          <rect x="420" y="128" width="8" height="10" rx="2" fill="#38bdf8">
            <animate attributeName="x" values="428;284" dur="2.6s" repeatCount="indefinite"/>
          </rect>
          <g filter="url(#gg)">
            <g>
              <animateTransform attributeName="transform" type="translate" values="332 124;332 124;332 96;332 124;332 124" keyTimes="0;0.42;0.56;0.72;1" dur="2.6s" repeatCount="indefinite"/>
              {mini_ghost(0.30)}
            </g>
          </g>
          ''')

# ---------------------------------------------------------------------------
# 2. REAL ACTIVITY HEATMAP CARD (animated shimmer + 2 interacting golden ghosts!)
# ---------------------------------------------------------------------------
level_colors = {
    "NONE": "#161b22",
    "FIRST_QUARTILE": "#451a03",
    "SECOND_QUARTILE": "#92400e",
    "THIRD_QUARTILE": "#d97706",
    "FOURTH_QUARTILE": "#fde047",
}
squares = []
cell, gap = 12, 4
start_x = 34
start_y = 94
for wi, w in enumerate(weeks[-53:]):
    x = start_x + wi * (cell + gap)
    for di, d in enumerate(w["contributionDays"]):
        y = start_y + di * (cell + gap)
        lvl = d["contributionLevel"]
        col = level_colors.get(lvl, "#161b22")
        if lvl in ("THIRD_QUARTILE", "FOURTH_QUARTILE"):
            delay = (wi * 0.08 + di * 0.05) % 4.0
            squares.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{col}">'
                f'<animate attributeName="opacity" values="0.72;1;0.72" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
                f'</rect>'
            )
        else:
            squares.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{col}"/>')

legend = []
for li, lc in enumerate(["#161b22", "#451a03", "#92400e", "#d97706", "#fde047"]):
    legend.append(f'<rect x="{786 + li*15}" y="218" width="11" height="11" rx="2.5" fill="{lc}"/>')

write("activity-heatmap.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 248" width="920" height="248" role="img" aria-label="GitHub Contribution Heatmap">
  <defs>
    <filter id="hg" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="ah"><rect width="920" height="248" rx="14"/></clipPath>
  </defs>
  <style>
    .n {{ font-family: {MONO}; font-size: 26px; font-weight: 800; fill: #f8fafc; }}
    .l {{ font-family: {MONO}; font-size: 10.5px; fill: #64748b; }}
  </style>
  <g clip-path="url(#ah)">
    <rect width="920" height="248" fill="#0d1117"/>

    <g transform="translate(34, 46)"><text class="n">{total_contribs:,}</text><text y="18" class="l">contributions</text></g>
    <g transform="translate(216, 46)"><text class="n">{public_repos}</text><text y="18" class="l">public repos</text></g>
    <g transform="translate(362, 46)"><text class="n">{total_repos}</text><text y="18" class="l">total repos</text></g>

    <!-- Pair of glowing golden ghosts chatting/bouncing between stats columns -->
    <g filter="url(#hg)">
      <g>
        <animateTransform attributeName="transform" type="translate" values="468 48;476 38;468 48" dur="2.6s" repeatCount="indefinite"/>
        {mini_ghost(0.46)}
      </g>
      <g>
        <animateTransform attributeName="transform" type="translate" values="516 40;508 50;516 40" dur="2.6s" repeatCount="indefinite"/>
        {mini_ghost(0.40)}
      </g>
    </g>

    <g transform="translate(566, 46)"><text class="n">{stars}</text><text y="18" class="l">stars</text></g>
    <g transform="translate(712, 46)"><text class="n">{longest}d</text><text y="18" class="l">longest streak</text></g>

    <line x1="34" y1="78" x2="886" y2="78" stroke="#1e293b" stroke-width="1"/>

    {"".join(squares)}

    <text x="34" y="228" font-family="{MONO}" font-size="10.2" fill="#64748b">last 12 months  •  @immkmr</text>
    <text x="752" y="228" font-family="{MONO}" font-size="10.2" fill="#64748b">less</text>
    {"".join(legend)}
    <text x="864" y="228" font-family="{MONO}" font-size="10.2" fill="#64748b">more</text>

    <rect x="0.75" y="0.75" width="918.5" height="246.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.4"/>
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 3. 3-PANEL STATS CARD (github stats | rank ring | monthly bar chart + hopping ghost!)
# ---------------------------------------------------------------------------
max_m = max(v for _, v in monthly) or 1
bars_m = []
bar_tops = []
for i, (ym, val) in enumerate(monthly):
    bh = max(4, (val / max_m) * 112)
    bx = 516 + i * 31
    by = 168 - bh
    col = "#fbbf24" if val == max_m else "#334155" if val < 70 else "#92400e" if val < 140 else "#d97706"
    bars_m.append(f'<rect x="{bx}" y="{by:.1f}" width="20" height="{bh:.1f}" rx="4" fill="{col}"/>')
    bars_m.append(f'<text x="{bx+10}" y="184" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#64748b">{month_names[i]}</text>')
    if val == max_m:
        bars_m.append(f'<text x="{bx+10}" y="{by-6:.1f}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#fde047">{val}</text>')
    bar_tops.append(f"{bx+10} {by-18:.1f}")

# Loop ghost smoothly across the monthly bar tops!
hop_vals = ";".join(bar_tops + [bar_tops[0]])

write("stats.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 206" width="920" height="206" role="img" aria-label="GitHub Stats 3-Panel">
  <defs>
    <filter id="sg" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="sc"><rect width="920" height="206" rx="14"/></clipPath>
  </defs>
  <style>
    .lbl {{ font-family: {MONO}; font-size: 11.5px; fill: #94a3b8; }}
    .val {{ font-family: {MONO}; font-size: 12.5px; font-weight: 700; fill: #f8fafc; }}
  </style>
  <g clip-path="url(#sc)">
    <rect width="920" height="206" fill="#0d1117"/>

    <!-- Left panel: stats list -->
    <text x="28" y="34" font-family="{MONO}" font-size="12" font-weight="700" fill="#f8fafc">github stats</text>
    <text x="268" y="34" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="#64748b">past year</text>

    <text x="28" y="66" class="lbl">commits</text>       <text x="268" y="66" text-anchor="end" class="val">{commits:,}</text>
    <text x="28" y="92" class="lbl">pull requests</text> <text x="268" y="92" text-anchor="end" class="val">{prs}</text>
    <text x="28" y="118" class="lbl">issues</text>       <text x="268" y="118" text-anchor="end" class="val">{issues}</text>
    <text x="28" y="144" class="lbl">code reviews</text> <text x="268" y="144" text-anchor="end" class="val">{reviews}</text>
    <text x="28" y="170" class="lbl">total repos</text>  <text x="268" y="170" text-anchor="end" class="val">{total_repos}</text>

    <line x1="296" y1="24" x2="296" y2="182" stroke="#1e293b" stroke-width="1"/>

    <!-- Center panel: animated rank ring -->
    <text x="394" y="34" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="#f8fafc">rank</text>
    <circle cx="394" cy="112" r="46" fill="none" stroke="#1e293b" stroke-width="7"/>
    <circle cx="394" cy="112" r="46" fill="none" stroke="#fbbf24" stroke-width="7" stroke-linecap="round"
            stroke-dasharray="289" stroke-dashoffset="72" transform="rotate(-90 394 112)">
      <animate attributeName="stroke-dashoffset" from="289" to="72" dur="1.4s" fill="freeze"/>
    </circle>
    <text x="394" y="122" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" fill="#f8fafc">A-</text>

    <line x1="490" y1="24" x2="490" y2="182" stroke="#1e293b" stroke-width="1"/>

    <!-- Ghost buddy inspecting the rank ring -->
    <g filter="url(#sg)">
      <g>
        <animateTransform attributeName="transform" type="translate" values="468 156;468 138;468 156" dur="3.0s" repeatCount="indefinite"/>
        {mini_ghost(0.32)}
      </g>
    </g>

    <!-- Right panel: real 12-month bar chart + hopping golden ghost! -->
    <text x="516" y="34" font-family="{MONO}" font-size="12" font-weight="700" fill="#f8fafc">contributions by month</text>
    {"".join(bars_m)}

    <g filter="url(#sg)">
      <g>
        <animateTransform attributeName="transform" type="translate" values="{hop_vals}" dur="9s" repeatCount="indefinite"/>
        {mini_ghost(0.28)}
      </g>
    </g>

    <rect x="0.75" y="0.75" width="918.5" height="204.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.4"/>
  </g>
</svg>
''')

print("Generated interactive ghost-on-UI project cards, activity heatmap, and 3-panel stats!")
