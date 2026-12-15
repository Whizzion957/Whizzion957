import json, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone

HANDLE = "._sus404_."

def call(method, **params):
    url = "https://codeforces.com/api/" + method + "?" + urllib.parse.urlencode(params)
    try:
        return json.load(urllib.request.urlopen(url, timeout=20))["result"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Codeforces API error {e.code}: {e.read().decode()}")

u = call("user.info", handles=HANDLE)[0]
hist = call("user.rating", handle=HANDLE)

rating, peak = u.get("rating", 0), u.get("maxRating", 0)
rank, peak_rank = u.get("rank", "unrated"), u.get("maxRank", "unrated")
colors = {"newbie": "#808080", "pupil": "#008000", "specialist": "#03a89e",
          "expert": "#4a6cff", "candidate master": "#c35fe0",
          "master": "#ff8c00", "international master": "#ff8c00",
          "grandmaster": "#ff3030"}
c = colors.get(rank, "#5eead4")

W, H = 560, 240
L, R, T, B = 52, 24, 108, 204  # chart box

chart = ""
pts = [(h["ratingUpdateTimeSeconds"], h["newRating"]) for h in hist]
if len(pts) >= 2:
    t0, t1 = pts[0][0], pts[-1][0]
    lo = min(r for _, r in pts) // 100 * 100
    hi = (max(r for _, r in pts) // 100 + 1) * 100
    step = 200 if hi - lo >= 400 else 100
    X = lambda t: L + (t - t0) / (t1 - t0) * (W - L - R)
    Y = lambda r: B - (r - lo) / (hi - lo) * (B - T)

    # gridlines + y labels
    g = -(-lo // step) * step
    while g <= hi:
        chart += (f'<line x1="{L}" y1="{Y(g):.1f}" x2="{W-R}" y2="{Y(g):.1f}" '
                  f'stroke="#ffffff" stroke-opacity="0.12"/>'
                  f'<text x="{L-8}" y="{Y(g)+4:.1f}" text-anchor="end" font-family="monospace" '
                  f'font-size="10" fill="#cbd5e1">{g}</text>')
        g += step

    line = " ".join(f"{X(t):.1f},{Y(r):.1f}" for t, r in pts)
    area = f"{X(t0):.1f},{B} " + line + f" {X(t1):.1f},{B}"
    chart += f'<polygon points="{area}" fill="url(#fill)"/>'
    chart += f'<polyline points="{line}" fill="none" stroke="#5eead4" stroke-width="2" stroke-linejoin="round"/>'
    for t, r in pts[:-1]:
        chart += f'<circle cx="{X(t):.1f}" cy="{Y(r):.1f}" r="2.5" fill="#5eead4"/>'
    lt, lr = pts[-1]
    chart += f'<circle cx="{X(lt):.1f}" cy="{Y(lr):.1f}" r="4.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>'

    fmt = lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%b %Y")
    chart += (f'<text x="{L}" y="{H-12}" font-family="monospace" font-size="10" fill="#cbd5e1">{fmt(t0)}</text>'
              f'<text x="{W-R}" y="{H-12}" text-anchor="end" font-family="monospace" font-size="10" '
              f'fill="#cbd5e1">{fmt(t1)}</text>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0f2027"/><stop offset="1" stop-color="#2c5364"/>
    </linearGradient>
    <linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#5eead4" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#5eead4" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H}" rx="12" fill="url(#g)"/>
  <text x="24" y="32" font-family="monospace" font-size="14" fill="#5eead4">Codeforces</text>
  <text x="24" y="56" font-family="monospace" font-size="16" fill="#ffffff">{HANDLE}</text>
  <text x="24" y="78" font-family="monospace" font-size="12" fill="#cbd5e1">{len(hist)} contests</text>
  <text x="{W-24}" y="56" text-anchor="end" font-family="monospace" font-size="36" font-weight="bold" fill="{c}">{rating}</text>
  <text x="{W-24}" y="76" text-anchor="end" font-family="monospace" font-size="14" fill="{c}">{rank.title()}</text>
  <text x="{W-24}" y="94" text-anchor="end" font-family="monospace" font-size="12" fill="#cbd5e1">peak {peak} ({peak_rank})</text>
  {chart}
</svg>'''
open("cf-card.svg", "w").write(svg)
