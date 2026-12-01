#!/usr/bin/env python3
"""Tech-animated SVG panels for the GitHub profile README (no JS: CSS keyframes + SMIL only)."""
import os, random, math, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)
random.seed(26)
e = lambda s: html.escape(s, quote=False)

SANS = "'Inter','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code','SFMono-Regular',Menlo,Consolas,monospace"
BG, BG2 = "#060912", "#0b1222"
CY, VI, PK, GR, AM, BL, TX, MU = "#22d3ee", "#a855f7", "#ec4899", "#22c55e", "#f59e0b", "#3b82f6", "#e6edf7", "#7c8aa5"
W = 900


def svg(h, body, css="", defs=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">
  <defs>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/>
    </linearGradient>
    <radialGradient id="bgglow" cx="75%" cy="45%" r="70%">
      <stop offset="0" stop-color="#1b1446"/><stop offset=".55" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/>
    </radialGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#22305a"/></pattern>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="bigglow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="14"/></filter>
    {defs}
  </defs>
  <style>
    text{{font-family:{SANS};fill:{TX}}} .mono{{font-family:{MONO}}} .mu{{fill:{MU}}}
    .pulse{{animation:pulse 2.4s ease-in-out infinite}} @keyframes pulse{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
    .blink{{animation:blink 1.1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
    {css}
  </style>
  <rect width="{W}" height="{h}" rx="16" fill="url(#bgglow)"/>
  <rect width="{W}" height="{h}" rx="16" fill="url(#dots)" opacity=".55"/>
  {body}
  <rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="16" fill="none" stroke="url(#brand)" stroke-opacity=".55"/>
</svg>"""


def polylen(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def trace(pts, color, dur, delay, width=1.6, base_op=.22):
    """PCB trace with a light pulse running along it."""
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    L = polylen(pts)
    seg = 46
    k = f"t{abs(hash((d, color))) % 10**8}"
    css = (f".{k}{{stroke-dasharray:{seg} {L+seg:.0f};stroke-dashoffset:{L+seg:.0f};animation:{k} {dur:.1f}s linear {delay:.1f}s infinite}}"
           f"@keyframes {k}{{to{{stroke-dashoffset:0}}}}")
    x2, y2 = pts[-1]
    el = (f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{base_op}" stroke-width="{width}"/>'
          f'<path class="{k}" d="{d}" fill="none" stroke="{color}" stroke-width="{width+1}" stroke-linecap="round" filter="url(#glow)"/>'
          f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="3.2" fill="{BG}" stroke="{color}" stroke-opacity=".7" stroke-width="1.4"/>')
    return el, css


# ───────────────────────────────────────────────────────────── HERO
def hero():
    H = 340
    cx, cy, cs = 715, 170, 104  # chip center & size
    els, css = [], []
    cols = [CY, VI, PK, CY, BL, VI]
    # traces leaving chip pins
    half = cs / 2
    pins = 6
    for side in range(4):
        for p in range(pins):
            off = -half + 14 + p * (cs - 28) / (pins - 1)
            col = cols[(side * pins + p) % len(cols)]
            if side == 0:  # right
                s = (cx + half, cy + off); bend = random.randint(14, 40)
                pts = [s, (s[0] + bend, s[1]), (s[0] + bend + 30, s[1] + off * .9), (W - 12, s[1] + off * .9)]
            elif side == 2:  # left -> towards text area, shorter
                s = (cx - half, cy + off); bend = random.randint(14, 34)
                pts = [s, (s[0] - bend, s[1]), (s[0] - bend - 26, s[1] + off * 1.1), (s[0] - bend - 26 - random.randint(30, 70), s[1] + off * 1.1)]
            elif side == 1:  # bottom
                s = (cx + off, cy + half); bend = random.randint(12, 30)
                pts = [s, (s[0], s[1] + bend), (s[0] + off * .9, s[1] + bend + 30), (s[0] + off * .9, H - 10)]
            else:  # top
                s = (cx + off, cy - half); bend = random.randint(12, 30)
                pts = [s, (s[0], s[1] - bend), (s[0] + off * .9, s[1] - bend - 30), (s[0] + off * .9, 10)]
            el, c = trace(pts, col, random.uniform(2.2, 4.2), -random.uniform(0, 4))
            els.append(el); css.append(c)
    # faint background traces on the left
    for i in range(9):
        y = random.choice([24, 46, 300, 318, 280]) + random.randint(-6, 6)
        x0 = random.randint(10, 300); L1 = random.randint(60, 180); dy = random.choice([-20, 20])
        pts = [(x0, y), (x0 + L1, y), (x0 + L1 + 20, y + dy), (x0 + L1 + 20 + random.randint(40, 120), y + dy)]
        el, c = trace(pts, random.choice([CY, VI]), random.uniform(3, 6), -random.uniform(0, 5), 1.2, .14)
        els.append(el); css.append(c)
    # chip
    pin_marks = []
    for side in range(4):
        for p in range(pins):
            off = -half + 14 + p * (cs - 28) / (pins - 1)
            if side == 0: pin_marks.append(f'<rect x="{cx+half-1}" y="{cy+off-2.5}" width="8" height="5" fill="#94a3b8"/>')
            if side == 2: pin_marks.append(f'<rect x="{cx-half-7}" y="{cy+off-2.5}" width="8" height="5" fill="#94a3b8"/>')
            if side == 1: pin_marks.append(f'<rect x="{cx+off-2.5}" y="{cy+half-1}" width="5" height="8" fill="#94a3b8"/>')
            if side == 3: pin_marks.append(f'<rect x="{cx+off-2.5}" y="{cy-half-7}" width="5" height="8" fill="#94a3b8"/>')
    chip = f"""
  <circle cx="{cx}" cy="{cy}" r="95" fill="{VI}" opacity=".22" filter="url(#bigglow)" class="pulse"/>
  <g>
    <circle cx="{cx}" cy="{cy}" r="112" fill="none" stroke="{CY}" stroke-opacity=".35" stroke-dasharray="2 10"/>
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="30s" repeatCount="indefinite"/>
  </g>
  <g>
    <circle cx="{cx}" cy="{cy}" r="128" fill="none" stroke="url(#brand)" stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="60 30 8 30"/>
    <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="18s" repeatCount="indefinite"/>
  </g>
  {''.join(pin_marks)}
  <rect x="{cx-half}" y="{cy-half}" width="{cs}" height="{cs}" rx="12" fill="#0d1530" stroke="url(#brand)" stroke-width="2"/>
  <rect x="{cx-half+10}" y="{cy-half+10}" width="{cs-20}" height="{cs-20}" rx="8" fill="none" stroke="#2a3a6b"/>
  <circle cx="{cx-half+18}" cy="{cy-half+18}" r="3" fill="{CY}"/>
  <text x="{cx}" y="{cy+6}" text-anchor="middle" style="font-size:30px;font-weight:800" fill="url(#brand)">NKS</text>
  <text x="{cx}" y="{cy+26}" text-anchor="middle" class="mono mu" style="font-size:9px;letter-spacing:2px">SoC · v26.12</text>
  <rect x="{cx-half+10}" y="{cy-half+10}" width="{cs-20}" height="3" fill="{CY}" opacity=".7" class="scanchip"/>"""
    css.append(f".scanchip{{animation:scanchip 2.6s ease-in-out infinite}}@keyframes scanchip{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY({cs-23}px)}}}}")
    # rotating roles
    roles = ["agentic voice AI that books a ride in 1 call", "real-time systems in Go for 65K+ users",
             "event-driven SaaS that loads in 1.3 ms", "CI/CD pipelines that ship themselves",
             "contact intelligence over 250M+ records"]
    n, period = len(roles), len(roles) * 3.2
    rl = []
    for i, r in enumerate(roles):
        a, b = i / n * 100, (i + 1) / n * 100
        css.append(f".ro{i}{{opacity:0;animation:ro{i} {period:.1f}s infinite}}@keyframes ro{i}{{0%,{a:.1f}%{{opacity:0;transform:translateY(8px)}}"
                   f"{a+2:.1f}%,{b-2:.1f}%{{opacity:1;transform:translateY(0)}}{b:.1f}%,100%{{opacity:0;transform:translateY(-8px)}}}}")
        rl.append(f'<text x="44" y="222" class="ro{i} mono" style="font-size:15px" fill="{CY}">{e(r)}<tspan class="blink" fill="{PK}">▍</tspan></text>')
    css.append(".shine{animation:shine 6s linear infinite}@keyframes shine{from{transform:translateX(-600px)}to{transform:translateX(600px)}}")
    text = f"""
  <rect x="24" y="64" width="560" height="236" rx="14" fill="{BG}" opacity=".55"/>
  <g transform="translate(44,92)">
    <rect width="222" height="28" rx="14" fill="{GR}" fill-opacity=".12" stroke="{GR}" stroke-opacity=".6"/>
    <circle cx="18" cy="14" r="4" fill="{GR}" class="pulse"/>
    <text x="121" y="18.5" text-anchor="middle" textLength="178" lengthAdjust="spacingAndGlyphs" class="mono" style="font-size:12px" fill="{GR}">open to SDE roles · 2026</text>
  </g>
  <text x="44" y="167" style="font-size:50px;font-weight:800;letter-spacing:-1px" fill="url(#brand)">Navjot Kumar Singh</text>
  <text x="44" y="194" style="font-size:16px;font-weight:500" class="mu">Software Engineer · Founding Engineer @ <tspan fill="{TX}" font-weight="700">OLTA Cabs</tspan> · SDE @ <tspan fill="{TX}" font-weight="700">Vocallabs AI</tspan></text>
  <text x="44" y="222" class="mono mu" style="font-size:15px">&gt; </text>
  <g transform="translate(18,0)">{''.join(rl)}</g>"""
    chips = []
    x = 44
    for lab, col in [("Go", CY), ("Python", AM), ("TypeScript", BL), ("AI Agents", PK), ("AWS · K8s", VI)]:
        w = len(lab) * 7.6 + 24
        chips.append(f'<rect x="{x}" y="250" width="{w:.0f}" height="28" rx="8" fill="{col}" fill-opacity=".1" stroke="{col}" stroke-opacity=".55"/>'
                     f'<text x="{x+w/2:.0f}" y="268.5" text-anchor="middle" class="mono" style="font-size:12px" fill="{col}">{lab}</text>')
        x += w + 10
    body = "".join(els) + chip + text + "".join(chips)
    return svg(H, body, "\n    ".join(css))


# ───────────────────────────────────────────────────────────── GALAXY (orbiting stack)
def galaxy():
    H = 470
    cx, cy = 450, 238
    rings = [
        (150, 62, 26, ["Go", "Python", "TypeScript", "JavaScript", "Java", "C++", "SQL"], CY, "LANGUAGES"),
        (285, 118, 40, ["React", "Next.js", "Node.js", "FastAPI", "Express", "React Native", "Tailwind", "GraphQL", "Flask"], VI, "FRAMEWORKS"),
        (405, 175, 60, ["AWS", "GCP", "Docker", "Kubernetes", "PostgreSQL", "Redis", "NATS", "MongoDB", "GitHub Actions", "LLM Agents", "Voice AI", "WebSockets"], PK, "CLOUD · DATA · AI"),
    ]
    els = []
    for rx, ry, dur, items, col, lab in rings:
        path = f"M{cx-rx},{cy} a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 {-2*rx},0"
        els.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-opacity=".28" stroke-dasharray="3 6"/>')
        n = len(items)
        for i, it in enumerate(items):
            w = len(it) * 7.3 + 26
            node = (f'<g><rect x="{-w/2:.1f}" y="-13" width="{w:.1f}" height="26" rx="13" fill="#0c1428" stroke="{col}" stroke-opacity=".8"/>'
                    f'<circle cx="{-w/2+12:.1f}" cy="0" r="3.5" fill="{col}"/>'
                    f'<text x="{6:.1f}" y="4.5" text-anchor="middle" class="mono" style="font-size:12px">{e(it)}</text>'
                    f'<animateMotion dur="{dur}s" repeatCount="indefinite" begin="-{i/n*dur:.2f}s" path="{path}"/></g>')
            els.append(node)
    core = f"""
  <circle cx="{cx}" cy="{cy}" r="70" fill="{VI}" opacity=".45" filter="url(#bigglow)" class="pulse"/>
  <circle cx="{cx}" cy="{cy}" r="44" fill="#0d1530" stroke="url(#brand)" stroke-width="2"/>
  <g><circle cx="{cx}" cy="{cy}" r="54" fill="none" stroke="{CY}" stroke-opacity=".6" stroke-dasharray="4 8"/>
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="12s" repeatCount="indefinite"/></g>
  <text x="{cx}" y="{cy-2}" text-anchor="middle" style="font-size:15px;font-weight:800" fill="url(#brand)">NAVJOT</text>
  <text x="{cx}" y="{cy+14}" text-anchor="middle" class="mono mu" style="font-size:9px;letter-spacing:1.5px">CORE STACK</text>"""
    title = f"""
  <text x="28" y="40" style="font-size:18px;font-weight:800" fill="url(#brand)">Tech Galaxy</text>
  <text x="28" y="60" class="mono mu" style="font-size:11px">everything orbiting my daily work</text>"""
    legend = []
    x = W - 28
    for _, _, _, _, col, lab in reversed(rings):
        w = len(lab) * 7 + 26
        x -= w
        legend.append(f'<circle cx="{x+8}" cy="36" r="4" fill="{col}"/><text x="{x+18}" y="40" class="mono" style="font-size:11px" fill="{col}">{lab}</text>')
        x -= 8
    return svg(H, title + "".join(legend) + core + "".join(els))


# ───────────────────────────────────────────────────────────── OLTA ARCHITECTURE
def arch():
    H = 430
    nodes = {
        "rider": (110, 140, "Rider App", "React Native", CY),
        "driver": (110, 230, "Driver App", "React Native", CY),
        "voice": (110, 320, "Voice AI Agent", "book in 1 call", PK),
        "gw": (340, 230, "API Gateway", "Go · GraphQL", VI),
        "match": (575, 140, "Matching", "real-time", GR),
        "track": (575, 230, "Live Tracking", "WebSockets", GR),
        "pay": (575, 320, "Payments", "Go service", GR),
        "db": (790, 190, "PostgreSQL", "source of truth", AM),
        "admin": (790, 300, "Admin Panel", "6 modules", BL),
    }
    edges = [("rider", "gw"), ("driver", "gw"), ("voice", "gw"), ("gw", "match"), ("gw", "track"), ("gw", "pay"),
             ("match", "db"), ("track", "db"), ("pay", "db"), ("db", "admin")]
    els = []
    NW, NH = 150, 52
    for a, b in edges:
        x1, y1 = nodes[a][0] + NW / 2, nodes[a][1]
        x2, y2 = nodes[b][0] - NW / 2, nodes[b][1]
        if a == "db":
            x1, y1, x2, y2 = nodes[a][0], nodes[a][1] + NH / 2, nodes[b][0], nodes[b][1] - NH / 2
            d = f"M{x1},{y1} L{x2},{y2}"
        else:
            mx = (x1 + x2) / 2
            d = f"M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}"
        col = nodes[b][4]
        els.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity=".35" stroke-width="1.6"/>')
        dur = random.uniform(1.6, 2.6)
        for k in range(3):
            c = random.choice([CY, VI, PK, col])
            els.append(f'<circle r="3.4" fill="{c}" filter="url(#glow)"><animateMotion dur="{dur:.2f}s" begin="-{k*dur/3:.2f}s" repeatCount="indefinite" path="{d}"/></circle>')
    for key, (x, y, t, s, col) in nodes.items():
        els.append(f'<g><rect x="{x-NW/2}" y="{y-NH/2}" width="{NW}" height="{NH}" rx="12" fill="#0c1428" stroke="{col}" stroke-opacity=".85"/>'
                   f'<rect x="{x-NW/2}" y="{y-NH/2}" width="4" height="{NH}" rx="2" fill="{col}"/>'
                   f'<text x="{x+2}" y="{y-2}" text-anchor="middle" style="font-size:14px;font-weight:700">{e(t)}</text>'
                   f'<text x="{x+2}" y="{y+15}" text-anchor="middle" class="mono" style="font-size:10.5px" fill="{col}">{e(s)}</text></g>')
    gw = nodes["gw"]
    els.insert(0, f'<circle cx="{gw[0]}" cy="{gw[1]}" r="70" fill="{VI}" opacity=".3" filter="url(#bigglow)" class="pulse"/>')
    head = f"""
  <text x="28" y="42" style="font-size:20px;font-weight:800" fill="url(#brand)">OLTA Cabs — live system map</text>
  <text x="28" y="63" class="mono mu" style="font-size:11.5px">built from scratch as Founding Engineer · every dot is a request in flight</text>
  <g transform="translate(612,26)"><rect width="260" height="28" rx="14" fill="{GR}" fill-opacity=".1" stroke="{GR}" stroke-opacity=".5"/>
  <circle cx="16" cy="14" r="4.5" fill="{GR}" class="pulse"/><text x="30" y="18.5" class="mono" style="font-size:11.5px" fill="{GR}">PRODUCTION · 22+ CITIES · 4.3★</text></g>"""
    stats = []
    sx = 28
    for v, l, c in [("65,000+", "riders", CY), ("5,000+", "drivers", VI), ("22+", "cities", PK), ("2,000+", "Play Store installs", AM), ("1 call", "to book a ride", GR)]:
        stats.append(f'<text x="{sx}" y="398" style="font-size:20px;font-weight:800" fill="{c}">{v}</text><text x="{sx}" y="416" class="mono mu" style="font-size:10.5px">{l}</text>')
        sx += 172
    return svg(H, head + "".join(els) + "".join(stats))


# ───────────────────────────────────────────────────────────── PROJECTS (3 animated rows)
def projects():
    H = 660
    els, css = [], []
    rowH, top = 200, 20

    def card(i, title, tag, col, desc, metrics, stack):
        y = top + i * (rowH + 14)
        out = [f'<rect x="20" y="{y}" width="{W-40}" height="{rowH}" rx="14" fill="#0b1224" fill-opacity=".85" stroke="{col}" stroke-opacity=".45"/>',
               f'<rect x="20" y="{y}" width="{W-40}" height="3" rx="1.5" fill="{col}" opacity=".9"/>',
               f'<text x="44" y="{y+40}" style="font-size:22px;font-weight:800" fill="{col}">{e(title)}</text>',
               f'<text x="44" y="{y+62}" class="mono mu" style="font-size:11.5px">{e(tag)}</text>',
               f'<text x="44" y="{y+88}" style="font-size:13.5px">{e(desc)}</text>']
        mx = 44
        for v, l in metrics:
            w = max(len(v) * 9.6, len(l) * 6.4) + 22
            out.append(f'<rect x="{mx}" y="{y+104}" width="{w:.0f}" height="48" rx="10" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-opacity=".35"/>'
                       f'<text x="{mx+11}" y="{y+127}" style="font-size:16px;font-weight:800">{e(v)}</text>'
                       f'<text x="{mx+11}" y="{y+143}" class="mono mu" style="font-size:10px">{e(l)}</text>')
            mx += w + 10
        out.append(f'<text x="44" y="{y+180}" class="mono" style="font-size:11px" fill="{col}">{e(stack)}</text>')
        return y, "".join(out)

    # 1) EmailHorizon: Next.js -> Go API -> NATS -> services fan-out, latency bar shrinking
    y, c = card(0, "EmailHorizon", "full-stack cold-email platform · Oct 2026",
                CY, "Campaigns, mailbox warmup, shared inbox & lead verification.",
                [("180/180", "API operations"), ("1.3 ms", "analytics (was 5.2 s)"), ("2–36 ms", "search · 500K leads"), ("63", "e2e tests")],
                "Go · Next.js · TypeScript · PostgreSQL · NATS · Redis · Docker")
    els.append(c)
    ax = 625
    pts = [("Next.js", ax, y + 60), ("Go API", ax + 100, y + 60), ("NATS", ax + 200, y + 60)]
    for k, (n, x, yy) in enumerate(pts):
        els.append(f'<rect x="{x-38}" y="{yy-15}" width="76" height="30" rx="8" fill="#0c1428" stroke="{CY}"/><text x="{x}" y="{yy+4.5}" text-anchor="middle" class="mono" style="font-size:11px">{n}</text>')
        if k < 2:
            d = f"M{x+38},{yy} L{x+62},{yy}"
            els.append(f'<path d="{d}" stroke="{CY}" stroke-opacity=".4"/>')
            els.append(f'<circle r="3" fill="{CY}" filter="url(#glow)"><animateMotion dur=".9s" repeatCount="indefinite" path="{d}"/></circle>')
    for s in range(9):  # 9 services fan out
        sx = ax - 20 + s * 30
        d = f"M{ax+200},{y+75} C{ax+200},{y+100} {sx},{y+95} {sx},{y+118}"
        els.append(f'<path d="{d}" fill="none" stroke="{VI}" stroke-opacity=".3"/>'
                   f'<circle r="2.4" fill="{VI}"><animateMotion dur="1.4s" begin="-{s*0.15:.2f}s" repeatCount="indefinite" path="{d}"/></circle>'
                   f'<rect x="{sx-11}" y="{y+118}" width="22" height="18" rx="4" fill="#0c1428" stroke="{VI}" class="svc{s}"/>')
        css.append(f".svc{s}{{animation:svc 1.4s ease-in-out {-s*0.15:.2f}s infinite}}")
    css.append(f"@keyframes svc{{0%,70%,100%{{fill:#0c1428}}85%{{fill:{VI}}}}}")
    els.append(f'<text x="{ax+110}" y="{y+152}" text-anchor="middle" class="mono mu" style="font-size:10px">9 event-driven services · exactly-once counters</text>')
    # latency bar
    els.append(f'<text x="{ax-30}" y="{y+176}" class="mono mu" style="font-size:10px">latency</text>'
               f'<rect x="{ax+22}" y="{y+168}" width="150" height="10" rx="5" fill="#1a2440"/>'
               f'<rect class="lat" x="{ax+22}" y="{y+168}" width="150" height="10" rx="5" fill="url(#brand)"/>'
               f'<text x="{ax+180}" y="{y+177}" class="mono" style="font-size:10px" fill="{GR}">5.2s→1.3ms</text>')
    css.append(".lat{transform-box:fill-box;transform-origin:left;animation:lat 4s cubic-bezier(.2,.8,.2,1) infinite}"
               "@keyframes lat{0%,15%{transform:scaleX(1)}60%,100%{transform:scaleX(.02)}}")

    # 2) HealthBridge: patient <-> socket <-> doctor chat bubbles
    y, c = card(1, "HealthBridge", "telemedicine platform · live at telemedihub.com · Jun 2026",
                PK, "Appointments, digital prescriptions & real-time doctor chat.",
                [("3", "role-based portals"), ("4", "auth flows"), ("WS", "real-time chat"), ("10 min", "auto-cancel cron")],
                "React · Node.js · Express · MongoDB · Socket.IO · Razorpay")
    els.append(c)
    px, dx, my = 610, 830, y + 80
    for x, lab, ic in [(px, "Patient", "♥"), (dx, "Doctor", "✚")]:
        els.append(f'<circle cx="{x}" cy="{my}" r="28" fill="#0c1428" stroke="{PK}" stroke-width="1.6"/>'
                   f'<text x="{x}" y="{my+8}" text-anchor="middle" style="font-size:22px" fill="{PK}">{ic}</text>'
                   f'<text x="{x}" y="{my+48}" text-anchor="middle" class="mono mu" style="font-size:10.5px">{lab}</text>')
    mid = (px + dx) / 2
    els.append(f'<rect x="{mid-42}" y="{my-16}" width="84" height="32" rx="16" fill="#0c1428" stroke="{VI}"/><text x="{mid}" y="{my+4.5}" text-anchor="middle" class="mono" style="font-size:10.5px" fill="{VI}">Socket.IO</text>')
    els.append(f'<path d="M{px+28},{my} L{mid-42},{my} M{mid+42},{my} L{dx-28},{my}" stroke="{PK}" stroke-opacity=".4" stroke-dasharray="4 4"/>')
    d1 = f"M{px+30},{my-6} L{dx-30},{my-6}"
    d2 = f"M{dx-30},{my+6} L{px+30},{my+6}"
    els.append(f'<g><rect x="-14" y="-9" width="28" height="14" rx="5" fill="{PK}"/><text x="0" y="2" text-anchor="middle" style="font-size:9px;font-weight:700" fill="#fff">msg</text><animateMotion dur="3s" repeatCount="indefinite" path="{d1}"/></g>')
    els.append(f'<g><rect x="-14" y="-5" width="28" height="14" rx="5" fill="{CY}"/><text x="0" y="6" text-anchor="middle" style="font-size:9px;font-weight:700" fill="{BG}">Rx</text><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="{d2}"/></g>')
    for k, (t, col) in enumerate([("JWT", CY), ("OAuth 2.0", VI), ("OTP", PK), ("Razorpay", AM)]):
        x = 590 + k * 72
        els.append(f'<rect x="{x}" y="{y+150}" width="64" height="22" rx="11" fill="none" stroke="{col}" class="auth{k}"/><text x="{x+32}" y="{y+165}" text-anchor="middle" class="mono" style="font-size:10px" fill="{col}">{t}</text>')
        css.append(f".auth{k}{{animation:auth 3.2s {k*0.8:.1f}s infinite}}")
    css.append(f"@keyframes auth{{0%,20%,100%{{fill:transparent}}8%{{fill:rgba(236,72,153,.25)}}}}")

    # 3) ShipStack: git push -> build -> test -> deploy -> EC2
    y, c = card(2, "ShipStack", "zero-touch CI/CD on AWS · Feb 2026",
                AM, "One git push builds, tests & deploys to EC2. No humans needed.",
                [("1", "git push to release"), ("0", "manual steps"), ("3", "pipeline stages"), ("3", "identical envs")],
                "Docker · GitHub Actions · AWS EC2 · Linux · Bash")
    els.append(c)
    stages = ["push", "build", "test", "deploy", "EC2"]
    sy = y + 80
    T = 5.0
    for k, s in enumerate(stages):
        x = 580 + k * 66
        if k < len(stages) - 1:
            els.append(f'<line x1="{x+20}" y1="{sy}" x2="{x+46}" y2="{sy}" stroke="{AM}" stroke-opacity=".4" stroke-width="2"/>')
        els.append(f'<circle cx="{x}" cy="{sy}" r="20" fill="#0c1428" stroke="{AM}" stroke-width="1.6" class="st{k}"/>'
                   f'<text x="{x}" y="{sy+4}" text-anchor="middle" class="mono" style="font-size:9.5px">{s}</text>')
        a = k * 14 + 5
        css.append(f".st{k}{{animation:st{k} {T}s infinite}}@keyframes st{k}{{0%,{a}%{{fill:#0c1428}}{a+4}%,88%{{fill:rgba(245,158,11,.35)}}92%,100%{{fill:#0c1428}}}}")
    els.append(f'<rect x="560" y="{sy+36}" width="304" height="6" rx="3" fill="#1a2440"/><rect class="prog" x="560" y="{sy+36}" width="304" height="6" rx="3" fill="{AM}"/>')
    css.append(f".prog{{transform-box:fill-box;transform-origin:left;animation:prog {T}s linear infinite}}@keyframes prog{{0%{{transform:scaleX(0)}}70%,90%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}")
    els.append(f'<text x="712" y="{sy+66}" text-anchor="middle" class="mono" style="font-size:11px" fill="{GR}" >✓ deployed to production</text>')
    css.append(f".done{{animation:done {T}s infinite}}")
    return svg(H, "".join(els), "\n    ".join(css))


# ───────────────────────────────────────────────────────────── IMPACT (rolling odometers)
def impact():
    H = 270
    items = [("65,000+", "riders on OLTA", CY), ("5,000+", "drivers onboarded", VI), ("250M+", "contacts enriched", PK),
             ("500+", "DSA problems solved", GR), ("1630", "LeetCode peak rating", AM), ("22+", "cities live", BL)]
    els, css = [], []
    fs, lh = 40, 46
    T = 9
    els.append(f'<text x="28" y="40" style="font-size:18px;font-weight:800" fill="url(#brand)">Impact, in numbers</text>')
    for i, (val, lab, col) in enumerate(items):
        gx = 28 + (i % 3) * 290
        gy = 66 + (i // 3) * 98
        els.append(f'<rect x="{gx}" y="{gy}" width="270" height="86" rx="12" fill="#0b1224" stroke="{col}" stroke-opacity=".4"/>'
                   f'<rect x="{gx}" y="{gy+83}" width="270" height="3" rx="1.5" fill="{col}" opacity=".8"/>')
        x = gx + 18
        base = gy + 50
        cid = f"cl{i}"
        els.append(f'<clipPath id="{cid}"><rect x="{gx}" y="{base-fs+2}" width="270" height="{lh-2}"/></clipPath><g clip-path="url(#{cid})">')
        dk = 0
        for ch in val:
            if ch.isdigit():
                d = int(ch)
                k = f"o{i}_{dk}"
                reel = "".join(f'<tspan x="{x:.1f}" dy="{0 if j==0 else lh}">{j%10}</tspan>' for j in range(20))
                els.append(f'<text class="{k}" y="{base}" style="font-size:{fs}px;font-weight:800;font-variant-numeric:tabular-nums" fill="{col}">{reel}</text>')
                st = 3 + i * 3 + dk * 4
                en = st + 32
                css.append(f".{k}{{animation:{k} {T}s cubic-bezier(.15,.85,.25,1) infinite}}@keyframes {k}{{0%,{st}%{{transform:translateY(0)}}{en}%,94%{{transform:translateY(-{(10+d)*lh}px);opacity:1}}99%{{opacity:0;transform:translateY(-{(10+d)*lh}px)}}100%{{opacity:0;transform:translateY(0)}}}}")
                dk += 1
                x += fs * 0.6
            else:
                els.append(f'<text x="{x:.1f}" y="{base}" style="font-size:{fs}px;font-weight:800" fill="{col}">{e(ch)}</text>')
                x += fs * {",": .3, "M": .86, "+": .62}.get(ch, .62)
        els.append("</g>")
        els.append(f'<text x="{gx+18}" y="{gy+72}" class="mono mu" style="font-size:11.5px">{e(lab)}</text>')
    return svg(H, "".join(els), "\n    ".join(css))


# ───────────────────────────────────────────────────────────── TIMELINE
def timeline():
    H = 300
    ev = [("2023", "B.Tech CSE begins", "Lovely Professional University", BL),
          ("FEB 26", "ShipStack", "zero-touch CI/CD on AWS", AM),
          ("2026", "GSSoC + Big Code", "OSS contributor · top 1,500", GR),
          ("JUN 26", "HealthBridge", "live telemedicine platform", PK),
          ("JUL 26", "OLTA + Vocallabs", "Founding Eng · SDE", VI),
          ("OCT 26", "EmailHorizon", "180 APIs · 1.3 ms analytics", CY),
          ("NOW", "Shipping →", "agentic AI at scale", "#ffffff")]
    els, css = [], []
    y0 = 160
    x0, x1 = 105, W - 105
    els.append(f'<text x="28" y="40" style="font-size:18px;font-weight:800" fill="url(#brand)">The journey so far</text>')
    els.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#24345f" stroke-width="3" stroke-linecap="round"/>')
    els.append(f'<line class="prog" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="url(#tl)" stroke-width="3" stroke-linecap="round"/>')
    els.insert(0, f'<linearGradient id="tl" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" x2="{x1}" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/></linearGradient>')
    T = 8
    L = x1 - x0
    css.append(f".prog{{stroke-dasharray:{L} {L};stroke-dashoffset:{L};animation:prog {T}s ease-in-out infinite}}@keyframes prog{{0%{{stroke-dashoffset:{L}}}70%,92%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}")
    els.append(f'<circle r="7" fill="#fff" filter="url(#glow)" class="comet"/>')
    css.append(f".comet{{animation:comet {T}s ease-in-out infinite}}@keyframes comet{{0%{{transform:translate({x0}px,{y0}px)}}70%,92%{{transform:translate({x1}px,{y0}px);opacity:1}}100%{{transform:translate({x1}px,{y0}px);opacity:0}}}}")
    n = len(ev)
    for i, (d, t, s, col) in enumerate(ev):
        x = x0 + i * L / (n - 1)
        up = i % 2 == 0
        p = (i / (n - 1)) * 70
        k = f"ev{i}"
        css.append(f".{k}{{opacity:.25;animation:{k} {T}s infinite}}@keyframes {k}{{0%,{max(p-1,0):.1f}%{{opacity:.25}}{p+2:.1f}%,95%{{opacity:1}}100%{{opacity:.25}}}}")
        ty = y0 - 34 if up else y0 + 46
        els.append(f'<g class="{k}"><circle cx="{x:.0f}" cy="{y0}" r="9" fill="{BG}" stroke="{col}" stroke-width="3"/><circle cx="{x:.0f}" cy="{y0}" r="3.5" fill="{col}"/>'
                   f'<line x1="{x:.0f}" y1="{y0 + (-10 if up else 10)}" x2="{x:.0f}" y2="{y0 + (-22 if up else 22)}" stroke="{col}" stroke-opacity=".6"/>'
                   f'<text x="{x:.0f}" y="{ty - (40 if up else 0)}" text-anchor="middle" class="mono" style="font-size:10.5px;letter-spacing:1px" fill="{col}">{e(d)}</text>'
                   f'<text x="{x:.0f}" y="{ty - (20 if up else -20)}" text-anchor="middle" style="font-size:13.5px;font-weight:700">{e(t)}</text>'
                   f'<text x="{x:.0f}" y="{ty - (4 if up else -36)}" text-anchor="middle" class="mono mu" style="font-size:9.5px">{e(s)}</text></g>')
    return svg(H, "".join(els), "\n    ".join(css))


# ───────────────────────────────────────────────────────────── FOOTER
def footer():
    H = 190
    els, css = [], []
    for k, (col, amp, dur, op) in enumerate([(CY, 14, 7, .35), (VI, 20, 10, .3), (PK, 10, 5, .3)]):
        pts = []
        for x in range(0, 2 * W + 1, 20):
            pts.append(f"{x},{H-50 + amp*math.sin(x/W*4*math.pi + k):.1f}")
        d = "M" + " L".join(pts) + f" L{2*W},{H} L0,{H} Z"
        els.append(f'<path class="wv{k}" d="{d}" fill="{col}" fill-opacity="{op*0.35:.2f}" stroke="{col}" stroke-opacity="{op}"/>')
        css.append(f".wv{k}{{animation:wv {dur}s linear infinite}}")
    css.append(f"@keyframes wv{{from{{transform:translateX(0)}}to{{transform:translateX(-{W}px)}}}}")
    els.append(f'<text x="{W/2}" y="62" text-anchor="middle" style="font-size:26px;font-weight:800" fill="url(#brand)">Let’s build something that doesn’t exist yet.</text>')
    els.append(f'<text x="{W/2}" y="92" text-anchor="middle" class="mono mu" style="font-size:13px">navjotkumarsingh14@gmail.com  ·  linkedin.com/in/contactnavjot  ·  Bengaluru, IN</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><clipPath id="r"><rect width="{W}" height="{H}" rx="16"/></clipPath>' + \
        svg(H, f'<g clip-path="url(#r)">{"".join(els)}</g>', "\n    ".join(css)).split("<defs>", 1)[1]


for name, fn in [("hero-v2", hero), ("galaxy", galaxy), ("arch", arch), ("projects", projects),
                 ("impact", impact), ("timeline", timeline), ("footer", footer)]:
    with open(os.path.join(OUT, f"{name}.svg"), "w", encoding="utf-8") as f:
        f.write(fn())
    print("wrote", name)
