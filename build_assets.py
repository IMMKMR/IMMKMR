import os

OUT = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(OUT, exist_ok=True)

MONO = "ui-monospace, SFMono-Regular, 'Fira Code', Menlo, Monaco, Consolas, monospace"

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

def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# ---------------------------------------------------------------------------
# 1. HERO HEADER — Glowing golden ghost (pure white eyes) gliding behind title
# ---------------------------------------------------------------------------
write("header.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 320" width="920" height="320" role="img" aria-label="Immanuel Kumar Banner">
  <defs>
    <radialGradient id="bgGlow" cx="50%" cy="46%" r="60%">
      <stop offset="0%" stop-color="#1c1917"/>
      <stop offset="55%" stop-color="#0d1117"/>
      <stop offset="100%" stop-color="#07090d"/>
    </radialGradient>
    <linearGradient id="ghostBody" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fde047"/>
      <stop offset="55%" stop-color="#fbbf24"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
    <radialGradient id="ghostAura" cx="50%" cy="48%" r="50%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.54"/>
      <stop offset="55%" stop-color="#f59e0b" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>
    </radialGradient>
    <filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="14" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="textGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="1.6" result="tb"/>
      <feMerge><feMergeNode in="tb"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1.3" fill="#fff" opacity="0.03"/>
      <rect y="1.3" width="4" height="2.7" fill="#000" opacity="0.18"/>
    </pattern>
    <clipPath id="clip"><rect width="920" height="320" rx="16"/></clipPath>
  </defs>
  <style>
    .t {{ font-family: {MONO}; font-weight: 800; letter-spacing: 6px; fill: #f8fafc; }}
    .sub {{ font-family: {MONO}; font-size: 12.5px; letter-spacing: 3.2px; fill: #cbd5e1; }}
    .pr {{ font-family: {MONO}; font-size: 12px; letter-spacing: 1.8px; fill: #e2e8f0; }}
    .patrol {{ animation: patrol 10s ease-in-out infinite; }}
    .bob {{ animation: bob 2.6s ease-in-out infinite; }}
    .blink {{ animation: blink 5.2s infinite; transform-origin: 0 -11px; }}
    .caret {{ animation: caret 1.1s steps(1) infinite; }}
    .sp1 {{ animation: drift 4.6s ease-in-out infinite; }}
    .sp2 {{ animation: drift 5.8s ease-in-out infinite reverse; }}
    .sp3 {{ animation: drift 4.1s ease-in-out infinite 0.8s; }}
    @keyframes patrol {{
      0%   {{ transform: translate(238px, 128px); }}
      25%  {{ transform: translate(460px, 108px); }}
      50%  {{ transform: translate(682px, 128px); }}
      75%  {{ transform: translate(460px, 142px); }}
      100% {{ transform: translate(238px, 128px); }}
    }}
    @keyframes bob {{
      0%, 100% {{ transform: translateY(0px) rotate(-2deg); }}
      50%      {{ transform: translateY(-10px) rotate(2deg); }}
    }}
    @keyframes blink {{
      0%, 44%, 48%, 92%, 96%, 100% {{ transform: scaleY(1); }}
      46%, 94% {{ transform: scaleY(0.12); }}
    }}
    @keyframes caret {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes drift {{
      0%, 100% {{ transform: translate(0, 0); opacity: 0.35; }}
      50%      {{ transform: translate(4px, -10px); opacity: 1; }}
    }}
  </style>
  <g clip-path="url(#clip)">
    <rect width="920" height="320" fill="url(#bgGlow)"/>
    <circle class="sp1" cx="110" cy="80" r="2.1" fill="#fde047"/>
    <circle class="sp2" cx="205" cy="252" r="1.6" fill="#fbbf24"/>
    <circle class="sp3" cx="440" cy="58" r="1.8" fill="#fde047"/>
    <circle class="sp1" cx="780" cy="70" r="1.9" fill="#fbbf24"/>
    <circle class="sp2" cx="842" cy="230" r="2.2" fill="#fde047"/>
    <circle class="sp3" cx="628" cy="272" r="1.5" fill="#f59e0b"/>
    <circle class="sp1" cx="74" cy="222" r="1.6" fill="#fbbf24"/>
    <circle class="sp2" cx="322" cy="274" r="1.7" fill="#fde047"/>

    <!-- Pure-white-eye glowing golden ghost -->
    <g class="patrol">
      <ellipse cx="0" cy="0" rx="88" ry="88" fill="url(#ghostAura)"/>
      <g class="bob">
        <path d="{ghost_path(1.05)}" fill="url(#ghostBody)" filter="url(#softGlow)"/>
        <path d="M -28 -16 C -28 -36, 12 -38, 22 -22 C 10 -30, -14 -28, -22 -12 Z" fill="#fef9c3" opacity="0.38"/>
        <g class="blink">{ghost_white_eyes(1.05)}</g>
      </g>
    </g>

    <text x="460" y="132" text-anchor="middle" font-size="54" class="t" filter="url(#textGlow)">IMMANUEL</text>
    <text x="460" y="194" text-anchor="middle" font-size="56" class="t" filter="url(#textGlow)">KUMAR</text>
    <text x="460" y="234" text-anchor="middle" class="sub">CREATIVE TECH STRATEGIST  •  AI  •  WEBAR  •  FULL-STACK</text>

    <g transform="translate(460, 276)">
      <rect x="-144" y="-19" width="288" height="38" rx="19" fill="#0d1117" fill-opacity="0.78" stroke="#334155" stroke-width="1.2"/>
      <text x="-3" y="5" text-anchor="middle" class="pr"><tspan fill="#fbbf24">&gt;</tspan> immkmr@mumbai:~$<tspan class="caret" fill="#fbbf24"> ▊</tspan></text>
    </g>

    <rect width="920" height="320" fill="url(#scan)"/>
    <rect x="0.75" y="0.75" width="918.5" height="318.5" rx="15.5" fill="none" stroke="#1e293b" stroke-width="1.5"/>
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 2. TERMINAL CARD (Andrew6rant style, pure white eyes)
# ---------------------------------------------------------------------------
write("terminal.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 326" width="920" height="326" role="img" aria-label="Terminal Profile Card">
  <defs>
    <linearGradient id="miniGhost" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fde047"/>
      <stop offset="60%" stop-color="#fbbf24"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
    <radialGradient id="miniAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.40"/>
      <stop offset="100%" stop-color="#fbbf24" stop-opacity="0"/>
    </radialGradient>
    <filter id="mglow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="8" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="termClip"><rect width="920" height="326" rx="14"/></clipPath>
  </defs>
  <style>
    .mono {{ font-family: {MONO}; font-size: 13.5px; }}
    .key {{ fill: #fbbf24; font-weight: 700; }}
    .dot {{ fill: #475569; }}
    .val {{ fill: #e2e8f0; }}
    .muted {{ fill: #94a3b8; }}
    .accent {{ fill: #38bdf8; }}
    .bob {{ animation: bob 3.4s ease-in-out infinite; }}
    .blink {{ animation: blink 6s infinite; transform-origin: 0 -11px; }}
    @keyframes bob {{
      0%, 100% {{ transform: translateY(0px); }}
      50%      {{ transform: translateY(-9px); }}
    }}
    @keyframes blink {{
      0%, 46%, 50%, 100% {{ transform: scaleY(1); }}
      48% {{ transform: scaleY(0.12); }}
    }}
  </style>
  <g clip-path="url(#termClip)">
    <rect width="920" height="326" fill="#0d1117"/>
    <rect width="920" height="38" fill="#111827"/>
    <line x1="0" y1="38" x2="920" y2="38" stroke="#1e293b" stroke-width="1"/>
    <circle cx="22" cy="19" r="5.5" fill="#ff5f56"/>
    <circle cx="42" cy="19" r="5.5" fill="#ffbd2e"/>
    <circle cx="62" cy="19" r="5.5" fill="#27c93f"/>
    <text x="460" y="23" text-anchor="middle" class="mono muted" font-size="12">immkmr@mumbai — neofetch</text>

    <g transform="translate(148, 174)">
      <ellipse cx="0" cy="4" rx="82" ry="86" fill="url(#miniAura)"/>
      <g class="bob">
        <path d="{ghost_path(1.02)}" fill="url(#miniGhost)" filter="url(#mglow)"/>
        <g class="blink">{ghost_white_eyes(1.02)}</g>
      </g>
      <text x="0" y="76" text-anchor="middle" class="mono" font-size="11.5" fill="#fbbf24" letter-spacing="2">IMMKMR // IK</text>
      <text x="0" y="95" text-anchor="middle" class="mono muted" font-size="10.5">Mumbai, India (IST)</text>
    </g>

    <line x1="286" y1="62" x2="286" y2="296" stroke="#1e293b" stroke-width="1"/>

    <g transform="translate(316, 76)" class="mono">
      <text y="0" font-size="14.5"><tspan fill="#fbbf24" font-weight="700">immanuel</tspan><tspan class="muted">@</tspan><tspan fill="#38bdf8" font-weight="700">github</tspan></text>
      <text y="18" class="dot">───────────────────────────────────────────</text>
      <text y="44"><tspan class="key">Role</tspan><tspan class="dot"> ............. </tspan><tspan class="val">Creative Tech Strategist @ Covana Media</tspan></text>
      <text y="69"><tspan class="key">Focus</tspan><tspan class="dot"> ............ </tspan><tspan class="val">AI Engineering • 3D WebAR • Full-Stack</tspan></text>
      <text y="94"><tspan class="key">Education</tspan><tspan class="dot"> ........ </tspan><tspan class="val">M.Sc. IT (AI), University of Mumbai</tspan></text>
      <text y="119"><tspan class="key">Languages</tspan><tspan class="dot"> ........ </tspan><tspan class="val">Python, TypeScript, JS, PHP, SQL, Dart</tspan></text>
      <text y="144"><tspan class="key">Web &amp; Backend</tspan><tspan class="dot"> .... </tspan><tspan class="val">React, Next.js 15, Express, PostgreSQL</tspan></text>
      <text y="169"><tspan class="key">WebAR &amp; 3D</tspan><tspan class="dot"> ....... </tspan><tspan class="val">Three.js, MindAR, MediaPipe, Unity, Blender</tspan></text>
      <text y="194"><tspan class="key">AI &amp; Voice</tspan><tspan class="dot"> ....... </tspan><tspan class="val">Gemini, HeyGen LiveAvatar, ElevenLabs, Ollama</tspan></text>
      <text y="219"><tspan class="key">Live Plugin</tspan><tspan class="dot"> ...... </tspan><tspan class="accent">FIG2HTML – Email Edition (Figma Community)</tspan></text>
    </g>

    <rect x="0.75" y="0.75" width="918.5" height="324.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.5"/>
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 3. UNIQUE DIVIDER A — Ghost pellet trail (pure white eyes, NO black pupils!)
# ---------------------------------------------------------------------------
dots = []
for i in range(18):
    cx = 50 + i * 48
    delay = (i / 18) * 7.5
    dots.append(
        f'<circle cx="{cx}" cy="28" r="2.8" fill="#fde047">'
        f'<animate attributeName="opacity" values="0.75;0.75;0;0;0.75" keyTimes="0;0.1;0.11;0.9;1" dur="7.5s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
        f'</circle>'
    )

write("divider-arcade.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 56" width="920" height="56" role="img" aria-label="Arcade Pellet Trail">
  <defs>
    <linearGradient id="gRun" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fde047"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
    <filter id="glowRun" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="rc"><rect width="920" height="56" rx="12"/></clipPath>
  </defs>
  <style>
    .run {{ animation: run 7.5s linear infinite; }}
    .hop {{ animation: hop 0.65s ease-in-out infinite; }}
    @keyframes run {{
      0%   {{ transform: translate(-40px, 28px); }}
      100% {{ transform: translate(960px, 28px); }}
    }}
    @keyframes hop {{
      0%, 100% {{ transform: translateY(0px); }}
      50%      {{ transform: translateY(-4px); }}
    }}
  </style>
  <g clip-path="url(#rc)">
    <rect width="920" height="56" fill="#0d1117"/>
    <line x1="20" y1="28" x2="900" y2="28" stroke="#1e293b" stroke-width="1" stroke-dasharray="3 9"/>
    {"".join(dots)}
    <g class="run">
      <g class="hop">
        <path d="{ghost_path(0.42)}" fill="url(#gRun)" filter="url(#glowRun)"/>
        {ghost_white_eyes(0.42)}
      </g>
    </g>
    <rect x="0.75" y="0.75" width="918.5" height="54.5" rx="11.5" fill="none" stroke="#1e293b" stroke-width="1.2"/>
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 4. UNIQUE DIVIDER B — Warp Portal Scene (ghost phases through glowing portals!)
# ---------------------------------------------------------------------------
write("divider-portal.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 68" width="920" height="68" role="img" aria-label="Ghost Warp Portal">
  <defs>
    <linearGradient id="pg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fde047"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
    <radialGradient id="portalGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
    <filter id="gwp" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="pclip"><rect x="44" y="0" width="832" height="68"/></clipPath>
    <clipPath id="outerp"><rect width="920" height="68" rx="12"/></clipPath>
  </defs>
  <style>
    .warp {{ animation: warp 4.8s ease-in-out infinite; }}
    .ring {{ animation: ring 2.2s ease-in-out infinite; transform-origin: center; }}
    @keyframes warp {{
      0%   {{ transform: translate(26px, 34px) scale(0.8); opacity: 0; }}
      14%  {{ opacity: 1; transform: translate(110px, 34px) scale(1); }}
      50%  {{ transform: translate(460px, 30px) scale(1); opacity: 1; }}
      86%  {{ opacity: 1; transform: translate(810px, 34px) scale(1); }}
      100% {{ transform: translate(894px, 34px) scale(0.8); opacity: 0; }}
    }}
    @keyframes ring {{
      0%, 100% {{ opacity: 0.65; }}
      50%      {{ opacity: 1; }}
    }}
  </style>
  <g clip-path="url(#outerp)">
    <rect width="920" height="68" fill="#0d1117"/>
    <!-- Left & Right Portals -->
    <ellipse cx="44" cy="34" rx="22" ry="26" fill="url(#portalGlow)"/>
    <ellipse class="ring" cx="44" cy="34" rx="8" ry="22" fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5 3"/>
    <ellipse cx="876" cy="34" rx="22" ry="26" fill="url(#portalGlow)"/>
    <ellipse class="ring" cx="876" cy="34" rx="8" ry="22" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="5 3"/>

    <!-- Subtle star path between portals -->
    <text x="460" y="38" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#334155" letter-spacing="8">• • • • • • • • • • • • • •</text>

    <!-- Phasing ghost (pure white eyes) -->
    <g clip-path="url(#pclip)">
      <g class="warp">
        <path d="{ghost_path(0.42)}" fill="url(#pg)" filter="url(#gwp)"/>
        {ghost_white_eyes(0.42)}
      </g>
    </g>

    <rect x="0.75" y="0.75" width="918.5" height="66.5" rx="11.5" fill="none" stroke="#1e293b" stroke-width="1.2"/>
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 5. UNIQUE PROJECT CARDS — Each with its own bespoke animated micro-graphic!
# ---------------------------------------------------------------------------
def project_card(filename, title, badge, desc1, desc2, stack_list, graphic_svg):
    chips = []
    x = 24
    for s in stack_list:
        w = len(s) * 7.2 + 20
        chips.append(
            f'<rect x="{x}" y="114" width="{w:.0f}" height="22" rx="6" fill="#111827" stroke="#263042" stroke-width="1"/>'
            f'<text x="{x + w/2:.0f}" y="129" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="#cbd5e1">{s}</text>'
        )
        x += w + 8

    write(filename, f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 156" width="450" height="156" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fbbf24"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <clipPath id="pc"><rect width="450" height="156" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#pc)">
    <rect width="450" height="156" fill="#0d1117"/>
    <rect width="450" height="2.5" fill="url(#accent)" opacity="0.8"/>

    <!-- Title & Category -->
    <text x="24" y="38" font-family="{MONO}" font-size="16" font-weight="700" fill="#f8fafc">{title}</text>
    <text x="24" y="56" font-family="{MONO}" font-size="10" fill="#fbbf24" letter-spacing="1.6">{badge}</text>

    <!-- Bespoke animated micro-graphic -->
    <g transform="translate(382, 56)">
      {graphic_svg}
    </g>

    <!-- Description -->
    <text x="24" y="80" font-family="{MONO}" font-size="11.2" fill="#94a3b8">{desc1}</text>
    <text x="24" y="98" font-family="{MONO}" font-size="11.2" fill="#94a3b8">{desc2}</text>

    <!-- Stack chips -->
    {"".join(chips)}

    <rect x="0.75" y="0.75" width="448.5" height="154.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.4"/>
  </g>
</svg>
''')

# SafeEcho — pulsing radar shield
project_card("proj-safeecho.svg", "SafeEcho", "AI SECURITY • PROTOTYPE",
             "Real-time scam call &amp; deepfake detection",
             "for seniors using adaptive agentic AI.",
             ["Python", "Firebase", "Firestore", "AI"],
             '''
             <circle cx="0" cy="0" r="10" fill="none" stroke="#fbbf24" stroke-width="1.5">
               <animate attributeName="r" values="8;30" dur="2.2s" repeatCount="indefinite"/>
               <animate attributeName="opacity" values="0.9;0" dur="2.2s" repeatCount="indefinite"/>
             </circle>
             <circle cx="0" cy="0" r="10" fill="none" stroke="#38bdf8" stroke-width="1.2">
               <animate attributeName="r" values="8;30" dur="2.2s" begin="1.1s" repeatCount="indefinite"/>
               <animate attributeName="opacity" values="0.8;0" dur="2.2s" begin="1.1s" repeatCount="indefinite"/>
             </circle>
             <path d="M0 -13 L11 -7 V2 C11 9 6 14 0 16 C-6 14 -11 9 -11 2 V-7 Z" fill="#111827" stroke="#fbbf24" stroke-width="1.6"/>
             <circle cx="0" cy="1" r="3" fill="#fbbf24"/>
             ''')

# FIG2HTML — Figma frame morphing into </>
project_card("proj-fig2html.svg", "FIG2HTML", "FIGMA PLUGIN • LIVE",
             "Open-source plugin converting Figma designs",
             "into responsive HTML &amp; table-based emails.",
             ["TypeScript", "JavaScript", "Figma API"],
             '''
             <rect x="-26" y="-18" width="22" height="22" rx="4" fill="none" stroke="#fbbf24" stroke-width="1.5">
               <animate attributeName="opacity" values="1;0.35;1" dur="2.8s" repeatCount="indefinite"/>
             </rect>
             <path d="M-1 -7 L7 -7" stroke="#38bdf8" stroke-width="1.5"/>
             <path d="M4 -10 L7 -7 L4 -4" fill="none" stroke="#38bdf8" stroke-width="1.5"/>
             <text x="12" y="0" font-family="ui-monospace,monospace" font-size="13" font-weight="700" fill="#e2e8f0">&lt;/&gt;</text>
             <rect x="-26" y="10" width="52" height="5" rx="2.5" fill="#1e293b"/>
             <rect x="-26" y="10" width="24" height="5" rx="2.5" fill="#fbbf24">
               <animate attributeName="width" values="10;52;10" dur="2.8s" repeatCount="indefinite"/>
             </rect>
             ''')

# Data Visualizer — animated equalizer bars
project_card("proj-dataviz.svg", "Data Visualizer", "GEO BI • WEB APP",
             "Self-service analytics with heatmaps, charts,",
             "and instant CSV/Excel uploads up to 50MB.",
             ["React", "Leaflet.js", "Python", "Flask"],
             '''
             <rect x="-22" y="-4" width="7" height="20" rx="2" fill="#38bdf8">
               <animate attributeName="height" values="10;26;12;20;10" dur="2.2s" repeatCount="indefinite"/>
               <animate attributeName="y" values="6;-10;4;-4;6" dur="2.2s" repeatCount="indefinite"/>
             </rect>
             <rect x="-10" y="-12" width="7" height="28" rx="2" fill="#fbbf24">
               <animate attributeName="height" values="28;14;26;18;28" dur="2.2s" repeatCount="indefinite"/>
               <animate attributeName="y" values="-12;2;-10;-2;-12" dur="2.2s" repeatCount="indefinite"/>
             </rect>
             <rect x="2" y="0" width="7" height="16" rx="2" fill="#fde047">
               <animate attributeName="height" values="14;24;10;22;14" dur="2.2s" repeatCount="indefinite"/>
               <animate attributeName="y" values="2;-8;6;-6;2" dur="2.2s" repeatCount="indefinite"/>
             </rect>
             <rect x="14" y="-8" width="7" height="24" rx="2" fill="#34d399">
               <animate attributeName="height" values="20;10;28;14;20" dur="2.2s" repeatCount="indefinite"/>
               <animate attributeName="y" values="-4;6;-12;2;-4" dur="2.2s" repeatCount="indefinite"/>
             </rect>
             ''')

# WebAR Face Roulette — orbiting 3D ring
project_card("proj-webar.svg", "WebAR Roulette", "3D / WEBAR • FILTER",
             "Browser AR face filter with spinning 3D ring,",
             "easing physics, and confetti particles.",
             ["Three.js", "MediaPipe", "JavaScript"],
             '''
             <ellipse cx="0" cy="0" rx="26" ry="9" fill="none" stroke="#fbbf24" stroke-width="1.6" stroke-dasharray="6 4">
               <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="6s" repeatCount="indefinite"/>
             </ellipse>
             <ellipse cx="0" cy="0" rx="18" ry="18" fill="none" stroke="#38bdf8" stroke-width="1" opacity="0.5"/>
             <circle cx="0" cy="0" r="6" fill="#fde047"/>
             <circle cx="26" cy="0" r="3" fill="#38bdf8">
               <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="3.5s" repeatCount="indefinite"/>
             </circle>
             ''')

# Protect Your Mind — glowing core with orbiting shield
project_card("proj-pym.svg", "Protect Your Mind", "SURVIVAL • GAME",
             "Endless survival game — deflect Stress &amp;",
             "Burnout to protect your rising core.",
             ["JavaScript", "HTML5 Canvas"],
             '''
             <circle cx="0" cy="0" r="10" fill="#fbbf24" opacity="0.9">
               <animate attributeName="r" values="8;11;8" dur="2.0s" repeatCount="indefinite"/>
             </circle>
             <circle cx="0" cy="0" r="19" fill="none" stroke="#fde047" stroke-width="2" stroke-dasharray="26 90" stroke-linecap="round">
               <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="2.6s" repeatCount="indefinite"/>
             </circle>
             <circle cx="0" cy="0" r="25" fill="none" stroke="#38bdf8" stroke-width="1.2" stroke-dasharray="14 140" opacity="0.7">
               <animateTransform attributeName="transform" type="rotate" from="360 0 0" to="0 0 0" dur="4s" repeatCount="indefinite"/>
             </circle>
             ''')

# Live Playables — tiny runner game lane
project_card("proj-playables.svg", "Live Playables", "CAMPAIGNS • 4 GAMES",
             "Crop/seed matcher, head-tilt lane runner,",
             "maze game &amp; interactive farm playable.",
             ["HTML5", "TypeScript", "MediaPipe"],
             '''
             <rect x="-26" y="-14" width="52" height="28" rx="6" fill="#111827" stroke="#263042" stroke-width="1.2"/>
             <line x1="-22" y1="0" x2="22" y2="0" stroke="#334155" stroke-width="1" stroke-dasharray="4 4"/>
             <circle cx="-12" cy="-7" r="3.5" fill="#fbbf24">
               <animate attributeName="cy" values="-7;7;-7" dur="2.2s" repeatCount="indefinite"/>
             </circle>
             <rect x="20" y="-10" width="4" height="8" rx="1" fill="#38bdf8">
               <animate attributeName="x" values="20;-24" dur="1.8s" repeatCount="indefinite"/>
             </rect>
             <rect x="20" y="3" width="4" height="8" rx="1" fill="#f59e0b">
               <animate attributeName="x" values="20;-24" dur="1.8s" begin="0.9s" repeatCount="indefinite"/>
             </rect>
             ''')

# ---------------------------------------------------------------------------
# 6. STATS CARD with animated golden pulse sparkline (no repetitive ghost!)
# ---------------------------------------------------------------------------
write("stats.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 166" width="920" height="166" role="img" aria-label="GitHub Stats">
  <defs>
    <linearGradient id="sparkGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.1"/>
      <stop offset="50%" stop-color="#fbbf24" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.4"/>
    </linearGradient>
    <clipPath id="sc"><rect width="920" height="166" rx="14"/></clipPath>
  </defs>
  <style>
    .num {{ font-family: {MONO}; font-size: 32px; font-weight: 800; fill: #fbbf24; }}
    .lbl {{ font-family: {MONO}; font-size: 10.5px; fill: #94a3b8; letter-spacing: 1.5px; }}
  </style>
  <g clip-path="url(#sc)">
    <rect width="920" height="166" fill="#0d1117"/>

    <text x="28" y="32" font-family="{MONO}" font-size="11.5" fill="#cbd5e1" letter-spacing="2">GITHUB ACTIVITY  •  @IMMKMR</text>
    <text x="892" y="32" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="#38bdf8" letter-spacing="1">LIVE GRAPHQL DATA</text>
    <line x1="28" y1="44" x2="892" y2="44" stroke="#1e293b" stroke-width="1"/>

    <g transform="translate(28, 92)">
      <text class="num">1,211</text>
      <text y="22" class="lbl">CONTRIBUTIONS (1Y)</text>
    </g>
    <line x1="262" y1="60" x2="262" y2="122" stroke="#1e293b" stroke-width="1"/>

    <g transform="translate(290, 92)">
      <text class="num">56</text>
      <text y="22" class="lbl">TOTAL REPOS</text>
    </g>
    <line x1="468" y1="60" x2="468" y2="122" stroke="#1e293b" stroke-width="1"/>

    <g transform="translate(496, 92)">
      <text class="num">26</text>
      <text y="22" class="lbl">PUBLIC REPOS</text>
    </g>
    <line x1="678" y1="60" x2="678" y2="122" stroke="#1e293b" stroke-width="1"/>

    <g transform="translate(706, 92)">
      <text class="num">98%</text>
      <text y="22" class="lbl">COMMIT RATIO</text>
    </g>

    <!-- Animated activity sparkline across the bottom -->
    <polyline points="28,148 90,144 150,149 210,138 270,145 330,134 390,146 450,132 510,140 570,128 630,142 690,130 750,139 810,126 892,136"
              fill="none" stroke="url(#sparkGrad)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
              stroke-dasharray="900" stroke-dashoffset="900">
      <animate attributeName="stroke-dashoffset" from="900" to="0" dur="2.4s" fill="freeze"/>
    </polyline>

    <rect x="0.75" y="0.75" width="918.5" height="164.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.4"/>
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 7. TECH USED & FOCUS AREAS — Bento Domain Matrix (no fake bars, every tool shown!)
# ---------------------------------------------------------------------------
def bento_card(x, y, w, h, title, accent, items, per_row=3, delay="0s"):
    pills = []
    px, py = x + 18, y + 48
    max_x = x + w - 16
    for label in items:
        pw = max(58, len(label) * 7.0 + 20)
        if px + pw > max_x:
            px = x + 18
            py += 29
        pills.append(
            f'<rect x="{px:.0f}" y="{py:.0f}" width="{pw:.0f}" height="22" rx="6" fill="#111827" stroke="#263042" stroke-width="1"/>'
            f'<text x="{px + pw/2:.1f}" y="{py + 14.5:.1f}" text-anchor="middle" font-family="{MONO}" font-size="10.2" fill="#e2e8f0">{label}</text>'
        )
        px += pw + 8
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#0d1117" stroke="#1e293b" stroke-width="1.3"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="2.5" rx="1.2" fill="{accent}" opacity="0.85"/>'
        f'<circle cx="{x+20}" cy="{y+26}" r="3.8" fill="{accent}">'
        f'  <animate attributeName="opacity" values="1;0.35;1" dur="2.8s" begin="{delay}" repeatCount="indefinite"/>'
        f'</circle>'
        f'<text x="{x+32}" y="{y+30}" font-family="{MONO}" font-size="12" font-weight="700" fill="#f8fafc" letter-spacing="1.2">{title}</text>'
        + "".join(pills)
    )

bento = (
    # Top row: Featured AI & Agents (wide) + Full-Stack Web
    bento_card(0,   0, 452, 134, "AI &amp; AGENTIC SYSTEMS", "#fbbf24",
               ["Python", "Gemini API", "HeyGen LiveAvatar", "ElevenLabs", "Vapi AI", "Ollama", "Groq", "LLaMA", "LM Studio", "n8n"], delay="0s") +
    bento_card(468, 0, 452, 134, "FULL-STACK WEB", "#38bdf8",
               ["React", "Next.js 15", "TypeScript", "JavaScript", "Vite", "Express.js", "Tailwind CSS", "PHP", "REST APIs"], delay="0.5s") +
    # Bottom row: 3 equal cards
    bento_card(0,   148, 296, 134, "3D &amp; WEBAR", "#f59e0b",
               ["Three.js", "MindAR", "MediaPipe", "model-viewer", "GLB", "Unity", "Blender"], delay="1.0s") +
    bento_card(312, 148, 296, 134, "DATA &amp; CLOUD", "#a78bfa",
               ["PostgreSQL", "Supabase", "Firebase", "MySQL", "AWS S3", "Cloudinary", "Vercel"], delay="1.5s") +
    bento_card(624, 148, 296, 134, "CREATIVE &amp; TOOLS", "#34d399",
               ["Figma API", "Canvas 2D", "Playables", "Flutter", "FFmpeg", "Puppeteer", "Git"], delay="2.0s")
)

write("langs.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 282" width="920" height="282" role="img" aria-label="Tech Used Bento">
  <g>
    {bento}
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 8. STACK TILE GRID
# ---------------------------------------------------------------------------
stack_items = [
    "Python", "TypeScript", "JavaScript", "PHP", "SQL", "HTML5", "CSS3", "React",
    "Next.js", "Vite", "Express", "Tailwind", "PostgreSQL", "Supabase", "Firebase", "MySQL",
    "Three.js", "MindAR", "MediaPipe", "Unity", "Blender", "Figma API", "Gemini", "HeyGen",
    "ElevenLabs", "Ollama", "Groq", "AWS S3", "Vercel", "Cloudinary", "Git", "n8n",
]
tiles = []
cols = 8
tile_w, tile_h, gap_x, gap_y = 99, 34, 10, 10
start_x, start_y = 28, 56
for idx, label in enumerate(stack_items):
    r, c = divmod(idx, cols)
    tx = start_x + c * (tile_w + gap_x)
    ty = start_y + r * (tile_h + gap_y)
    tiles.append(
        f'<rect x="{tx}" y="{ty}" width="{tile_w}" height="{tile_h}" rx="8" fill="#111827" stroke="#263042" stroke-width="1"/>'
        f'<text x="{tx + tile_w/2:.1f}" y="{ty + 21.5}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#e2e8f0">{label}</text>'
    )

write("stack-grid.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 246" width="920" height="246" role="img" aria-label="Tech Stack">
  <defs><clipPath id="stc"><rect width="920" height="246" rx="14"/></clipPath></defs>
  <g clip-path="url(#stc)">
    <rect width="920" height="246" fill="#0d1117"/>
    <text x="28" y="34" font-family="{MONO}" font-size="11.5" fill="#cbd5e1" letter-spacing="2">STACK &amp; TOOLS</text>
    <text x="892" y="34" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="#fbbf24">AI • WEBAR • FULL-STACK</text>
    {"".join(tiles)}
    <rect x="0.75" y="0.75" width="918.5" height="244.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.4"/>
  </g>
</svg>
''')

# ---------------------------------------------------------------------------
# 9. UNIQUE OUTRO FOOTER — Peaceful glowing golden ghost ascending
# ---------------------------------------------------------------------------
write("footer-outro.svg", f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 112" width="920" height="112" role="img" aria-label="Footer Outro">
  <defs>
    <linearGradient id="fg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fde047"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
    <radialGradient id="fa" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#fbbf24" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="fc"><rect width="920" height="112" rx="14"/></clipPath>
  </defs>
  <style>
    .rise {{ animation: rise 3.8s ease-in-out infinite; }}
    @keyframes rise {{
      0%, 100% {{ transform: translateY(4px); }}
      50%      {{ transform: translateY(-7px); }}
    }}
  </style>
  <g clip-path="url(#fc)">
    <rect width="920" height="112" fill="#0d1117"/>
    <g transform="translate(88, 56)">
      <ellipse cx="0" cy="0" rx="44" ry="44" fill="url(#fa)"/>
      <g class="rise">
        <path d="{ghost_path(0.56)}" fill="url(#fg)"/>
        {ghost_white_eyes(0.56)}
      </g>
    </g>
    <text x="158" y="51" font-family="{MONO}" font-size="14" font-weight="700" fill="#f8fafc">thanks for stopping by.</text>
    <text x="158" y="73" font-family="{MONO}" font-size="11.5" fill="#94a3b8">open to collaborations in AI, creative tech, 3D WebAR &amp; full-stack engineering.</text>
    <text x="892" y="61" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="#fbbf24" letter-spacing="1.5">IMMKMR // EOF</text>
    <rect x="0.75" y="0.75" width="918.5" height="110.5" rx="13.5" fill="none" stroke="#1e293b" stroke-width="1.4"/>
  </g>
</svg>
''')

print("Rebuilt all cohesive animated SVGs cleanly in", OUT)
