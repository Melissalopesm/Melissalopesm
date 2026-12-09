"""Gera assets/atelier.svg: um ateliê de moda num PC gamer, movido pelas suas contribuições."""
import json, os, random, urllib.request
from datetime import date

USER = "Melissalopesm"
QUERY = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{contributionCount date}}}}}}"""

def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "atelier-gen"})
    with urllib.request.urlopen(req, timeout=30) as r:
        cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return cal

cal = fetch()
weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]][-52:]
days = [d["contributionCount"] for w in cal["weeks"] for d in w["contributionDays"]]
total = cal["totalContributions"]
streak = 0
for c in reversed(days[:-1] if days and days[-1] == 0 else days):
    if c > 0: streak += 1
    else: break

LEVELS = [(0, "Costureira Aprendiz", "#FFB6D9"), (50, "Estilista em Ascensão", "#FF8CC6"),
          (200, "Diretora Criativa", "#FF4FA3"), (500, "Haute Couture", "#E91E8C")]
level, color = LEVELS[0][1], LEVELS[0][2]
for lim, name, col in LEVELS:
    if total >= lim: level, color = name, col

rnd = random.Random(total * 31 + len(weeks))
o = []
a = o.append
a('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img" '
  'aria-label="Ateliê de moda em um PC gamer: contribuições do GitHub viram rolos de tecido">')
a('''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0b2e"/><stop offset="1" stop-color="#3b0a45"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB6D9"/><stop offset="1" stop-color="#FF2E93"/></linearGradient>
<linearGradient id="fab" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="#7B2CBF"/></linearGradient>
<filter id="glow" x="-30%%" y="-30%%" width="160%%" height="160%%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<style>
text{font-family:'Segoe UI',Helvetica,Arial,sans-serif}
.mono{font-family:Consolas,'Courier New',monospace}
.rgb{animation:rgb 6s linear infinite}
@keyframes rgb{0%%{stroke:#ff4fa3}33%%{stroke:#a855f7}66%%{stroke:#22d3ee}100%%{stroke:#ff4fa3}}
.tw{animation:tw 3s ease-in-out infinite}
@keyframes tw{0%%,100%%{opacity:.15}50%%{opacity:1}}
.pl{animation:pl 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:bottom}
@keyframes pl{0%%,100%%{transform:scaleY(1)}50%%{transform:scaleY(.93)}}
.spin{animation:sp 3s linear infinite;transform-box:fill-box;transform-origin:center}
@keyframes sp{to{transform:rotate(360deg)}}
.key{animation:ky 4s ease-in-out infinite}
@keyframes ky{0%%,100%%{fill:#ff4fa3}33%%{fill:#a855f7}66%%{fill:#22d3ee}}
.thr{stroke-dasharray:6 8;animation:th 8s linear infinite}
@keyframes th{to{stroke-dashoffset:-140}}
</style></defs>''' % color)
a('<rect width="1000" height="430" rx="24" fill="url(#bg)"/>')
# estrelas / brilhos gerativos
for i in range(46):
    x, y, r = rnd.randint(15, 985), rnd.randint(15, 300), rnd.choice([1.2, 1.8, 2.6])
    if (240 < x < 760 and y > 40) or (230 < x < 770 and y < 50): continue
    a(f'<path class="tw" style="animation-delay:{rnd.random()*3:.1f}s" fill="#FFD1E8" '
      f'd="M{x} {y-r*3}L{x+r} {y-r}L{x+r*3} {y}L{x+r} {y+r}L{x} {y+r*3}L{x-r} {y+r}L{x-r*3} {y}L{x-r} {y-r}Z"/>')
# linha de costura gerativa
pts = [(0, 392)]
for i in range(1, 11):
    pts.append((i * 100, 392 + rnd.randint(-14, 14)))
d = f"M{pts[0][0]} {pts[0][1]}" + "".join(f"L{x} {y}" for x, y in pts[1:])
a(f'<path class="thr" d="{d}" fill="none" stroke="#FF9DCB" stroke-width="2" stroke-linecap="round" opacity=".7"/>')
a('<text x="500" y="34" text-anchor="middle" font-size="15" font-weight="700" letter-spacing="4" fill="#FFB6D9">'
  'ATELIÊ · MELISSA LOPES</text>')
# manequim
a(f'''<g>
<ellipse cx="125" cy="388" rx="48" ry="8" fill="#12081a"/>
<rect x="121" y="300" width="8" height="86" fill="#c9b6d9"/>
<circle cx="125" cy="136" r="7" fill="#c9b6d9"/>
<path d="M108 146Q125 134 142 146L168 170Q176 206 156 236Q146 268 154 302L96 302Q104 268 94 236Q74 206 82 170Z" fill="url(#fab)" stroke="#FFD1E8" stroke-width="1.5"/>
<path d="M88 214Q125 238 162 214" fill="none" stroke="#FFD1E8" stroke-width="3" stroke-dasharray="2 5"/>
<text x="125" y="418" text-anchor="middle" font-size="12" fill="#FFB6D9">{level}</text>
</g>''')
# monitor
a('<rect class="rgb" x="250" y="52" width="500" height="260" rx="18" fill="#12081a" stroke="#ff4fa3" stroke-width="4" filter="url(#glow)"/>')
a('<rect x="266" y="68" width="468" height="228" rx="8" fill="#1b0b2a"/>')
a('<rect x="266" y="68" width="468" height="26" rx="8" fill="#FF69B4"/>')
a('<text x="278" y="86" font-size="13" font-weight="700" fill="#1b0b2a" class="mono">ATELIE.EXE · COLEÇÃO %d</text>' % date.today().year)
a(f'<text x="722" y="86" text-anchor="end" font-size="13" font-weight="700" fill="#1b0b2a" class="mono">FIOS: {total}</text>')
mx = max(max(weeks), 1)
step = 436 / max(len(weeks), 1)
for i, v in enumerate(weeks):
    h = max(4, int((v / mx) ** 0.5 * 130))
    x = 282 + i * step
    a(f'<g><rect class="pl" style="animation-delay:{(i%9)*0.25:.2f}s" x="{x:.1f}" y="{270-h}" width="{step*0.76:.1f}" height="{h}" rx="2" fill="url(#bar)"/>'
      f'<circle cx="{x+step*0.38:.1f}" cy="{270-h-3}" r="2.2" fill="#FFF0F7"/></g>')
a(f'<text x="282" y="118" font-size="12" fill="#FFB6D9" class="mono">&gt; rolos de tecido por semana</text>')
a(f'<text x="282" y="288" font-size="12" fill="#FFD1E8" class="mono">sequência: {streak} dia(s) · nível: {level}</text>')
a('<rect x="482" y="312" width="36" height="30" fill="#2a1540"/><rect x="420" y="340" width="160" height="10" rx="5" fill="#2a1540"/>')
# teclado RGB
a('<rect x="290" y="358" width="420" height="30" rx="7" fill="#12081a" stroke="#4a2a66"/>')
for i in range(26):
    a(f'<rect class="key" style="animation-delay:{i*0.15:.2f}s" x="{300+i*15.5:.1f}" y="365" width="11" height="7" rx="2"/>')
    a(f'<rect class="key" style="animation-delay:{i*0.15+0.5:.2f}s" x="{300+i*15.5:.1f}" y="376" width="11" height="7" rx="2"/>')
# torre com ventoinhas
a('<rect class="rgb" x="810" y="110" width="110" height="250" rx="12" fill="#12081a" stroke="#ff4fa3" stroke-width="3" filter="url(#glow)"/>')
for cy in (170, 250):
    a(f'<circle cx="865" cy="{cy}" r="34" fill="#1b0b2a" stroke="#4a2a66"/>')
    a(f'<g><animateTransform attributeName="transform" type="rotate" from="0 865 {cy}" to="360 865 {cy}" dur="3s" repeatCount="indefinite"/>' +
      "".join(f'<path d="M865 {cy}Q{865+12} {cy-30} {865} {cy-32}Q{865-12} {cy-22} 865 {cy}Z" fill="#FF69B4" opacity=".85" transform="rotate({k*60} 865 {cy})"/>' for k in range(6)) + '</g>')
a('<circle cx="865" cy="322" r="6" fill="#FF69B4"/><rect x="830" y="338" width="70" height="4" rx="2" class="key"/>')
a('</svg>')
os.makedirs("assets", exist_ok=True)
open("assets/atelier.svg", "w", encoding="utf-8", newline="\n").write("\n".join(o))
print("atelier.svg:", total, "contribuições, streak", streak, level)
