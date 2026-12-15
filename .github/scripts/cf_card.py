import json, urllib.request, urllib.parse

HANDLE = "._sus404_."
url = "https://codeforces.com/api/user.info?handles=" + urllib.parse.quote(HANDLE)
u = json.load(urllib.request.urlopen(url))["result"][0]

rating, peak = u.get("rating", 0), u.get("maxRating", 0)
rank, peak_rank = u.get("rank", "unrated"), u.get("maxRank", "unrated")
colors = {"newbie":"#808080","pupil":"#008000","specialist":"#03a89e",
          "expert":"#4a6cff","candidate master":"#c35fe0",
          "master":"#ff8c00","international master":"#ff8c00",
          "grandmaster":"#ff3030"}
c = colors.get(rank, "#5eead4")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="130" viewBox="0 0 420 130">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0f2027"/><stop offset="1" stop-color="#2c5364"/>
  </linearGradient></defs>
  <rect width="420" height="130" rx="12" fill="url(#g)"/>
  <text x="24" y="34" font-family="monospace" font-size="14" fill="#5eead4">Codeforces</text>
  <text x="24" y="62" font-family="monospace" font-size="16" fill="#ffffff">{HANDLE}</text>
  <text x="24" y="104" font-family="monospace" font-size="36" font-weight="bold" fill="{c}">{rating}</text>
  <text x="150" y="92" font-family="monospace" font-size="14" fill="{c}">{rank.title()}</text>
  <text x="150" y="112" font-family="monospace" font-size="12" fill="#cbd5e1">peak {peak} ({peak_rank})</text>
</svg>'''
open("cf-card.svg", "w").write(svg)
