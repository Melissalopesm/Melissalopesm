"""Gera assets/stats.svg: cartão de estatísticas em rosa claro (números do GitHub)."""
import json, os, urllib.request

USER = "Melissalopesm"
QUERY = """query($u:String!){user(login:$u){followers{totalCount}
contributionsCollection{contributionCalendar{totalContributions}}
repositories(first:100, isFork:false, privacy:PUBLIC){totalCount nodes{stargazerCount
languages(first:8, orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
    headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "stats-gen"})
with urllib.request.urlopen(req, timeout=30) as r:
    u = json.load(r)["data"]["user"]

repos = u["repositories"]
stars = sum(n["stargazerCount"] for n in repos["nodes"])
langs = {}
for n in repos["nodes"]:
    for e in n["languages"]["edges"]:
        langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
tot = sum(langs.values()) or 1
top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]

tiles = [("✨", u["contributionsCollection"]["contributionCalendar"]["totalContributions"], "contribuições no ano"),
         ("📂", repos["totalCount"], "repositórios públicos"),
         ("⭐", stars, "estrelas recebidas"),
         ("💗", u["followers"]["totalCount"], "seguidores")]
COLORS = ["#FF4FA3", "#FF8CC6", "#FFB3D6", "#E91E8C", "#FFD1E8"]

o = []
a = o.append
a('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="270" viewBox="0 0 1000 270" role="img" aria-label="Estatísticas do GitHub">')
a('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF5FA"/><stop offset="1" stop-color="#FFD9EA"/></linearGradient></defs>')
a('<style>text{font-family:"Segoe UI",Helvetica,Arial,sans-serif}</style>')
a('<rect x="2" y="2" width="996" height="266" rx="22" fill="url(#bg)" stroke="#FF8CC6" stroke-width="2"/>')
for i, (ic, val, lab) in enumerate(tiles):
    x = 28 + i * 241
    a(f'<rect x="{x}" y="26" width="221" height="104" rx="16" fill="#FFFFFF" stroke="#FFB3D6"/>')
    a(f'<text x="{x+20}" y="62" font-size="24">{ic}</text>')
    a(f'<text x="{x+20}" y="104" font-size="38" font-weight="700" fill="#C2185B">{val}</text>')
    a(f'<text x="{x+20}" y="122" font-size="13" fill="#D81B7A">{lab}</text>')
a('<text x="30" y="166" font-size="15" font-weight="700" fill="#C2185B">Linguagens mais usadas</text>')
a('<clipPath id="c"><rect x="30" y="178" width="940" height="16" rx="8"/></clipPath><g clip-path="url(#c)">')
x = 30.0
for i, (name, size) in enumerate(top):
    w = 940 * size / sum(s for _, s in top)
    a(f'<rect x="{x:.1f}" y="178" width="{w:.1f}" height="16" fill="{COLORS[i]}"/>')
    x += w
a('</g>')
lx = 30
for i, (name, size) in enumerate(top):
    pct = 100 * size / tot
    a(f'<circle cx="{lx+6}" cy="226" r="6" fill="{COLORS[i]}"/><text x="{lx+18}" y="231" font-size="14" fill="#8A1250">{name} {pct:.0f}%</text>')
    lx += 28 + len(name) * 8 + 52
a('</svg>')
os.makedirs("assets", exist_ok=True)
open("assets/stats.svg", "w", encoding="utf-8", newline="\n").write("\n".join(o))
print("stats.svg:", [t[1] for t in tiles], [n for n, _ in top])
