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


def cat(cx, cy, scale, sleeping):
    """Gatinha costureira (opção A). Dormindo quando passa uma semana sem contribuir."""
    fur, belly, inner, line = "#FFE4F1", "#FFFFFF", "#FF9DCB", "#3a1030"
    if sleeping:
        eyes = ('<path d="M-34 -36Q-24 -28 -14 -36M14 -36Q24 -28 34 -36" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>' % line)
        zzz = ('<g fill="#FFD1E8" font-weight="700" font-family="Segoe UI,Arial">'
               '<text class="tw" x="52" y="-96" font-size="20">z</text>'
               '<text class="tw" style="animation-delay:.8s" x="68" y="-118" font-size="26">Z</text>'
               '<text class="tw" style="animation-delay:1.6s" x="88" y="-146" font-size="32">Z</text></g>')
    else:
        eyes = ('<ellipse cx="-24" cy="-38" rx="10" ry="12.5" fill="%s"/><ellipse cx="24" cy="-38" rx="10" ry="12.5" fill="%s"/>'
                '<circle cx="-21" cy="-42" r="4" fill="#fff"/><circle cx="27" cy="-42" r="4" fill="#fff"/>'
                '<circle cx="-27" cy="-33" r="2" fill="#fff"/><circle cx="21" cy="-33" r="2" fill="#fff"/>' % (line, line))
        zzz = ""
    return f"""<g transform="translate({cx},{cy}) scale({scale})">
<path d="M44 74Q112 70 96 4" fill="none" stroke="{fur}" stroke-width="17" stroke-linecap="round"/>
<ellipse cx="0" cy="42" rx="50" ry="54" fill="{fur}"/><ellipse cx="0" cy="52" rx="31" ry="37" fill="{belly}"/>
<polygon points="-56,-62 -42,-122 -10,-84" fill="{fur}"/><polygon points="56,-62 42,-122 10,-84" fill="{fur}"/>
<polygon points="-48,-70 -41,-105 -22,-82" fill="{inner}"/><polygon points="48,-70 41,-105 22,-82" fill="{inner}"/>
<ellipse cx="0" cy="-38" rx="62" ry="52" fill="{fur}"/>
{eyes}
<ellipse cx="-42" cy="-22" rx="9" ry="5.5" fill="#FF8CC6" opacity=".55"/><ellipse cx="42" cy="-22" rx="9" ry="5.5" fill="#FF8CC6" opacity=".55"/>
<path d="M-5 -24h10l-5 6z" fill="#FF6FB1"/><path d="M0 -18Q-2 -10 -9 -12M0 -18Q2 -10 9 -12" fill="none" stroke="{line}" stroke-width="2" stroke-linecap="round"/>
<g stroke="{line}" stroke-width="1.5" opacity=".6"><path d="M-48 -24l-30 -6M-48 -18l-30 2M48 -24l30 -6M48 -18l30 2"/></g>
<ellipse cx="-22" cy="92" rx="17" ry="10" fill="{fur}"/><ellipse cx="22" cy="92" rx="17" ry="10" fill="{fur}"/>
<circle cx="-46" cy="76" r="14" fill="#E03A5A"/><circle cx="-56" cy="60" r="2.4" fill="#FFD1E8"/><circle cx="-44" cy="57" r="2.4" fill="#A5F3FC"/><circle cx="-31" cy="64" r="2.4" fill="#FFE066"/>
<g transform="translate(40 -96)"><path d="M0 0L-18 -10L-18 10Z M0 0L18 -10L18 10Z" fill="#FF4FA3" stroke="#C2185B" stroke-width="1.5"/><circle r="4.5" fill="#FF9DCB"/></g>
{zzz}
</g>"""

recent = sum(days[-7:])
sleeping = os.environ.get("CAT_STATE", "auto") == "sleep" or (os.environ.get("CAT_STATE", "auto") == "auto" and recent == 0)
OUT = os.environ.get("OUT", "assets/atelier.svg")


rnd = random.Random(total * 31 + len(weeks))
o = []
a = o.append
W, H = 1000, 480
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ateliê de moda gamer com gatinha costureira">')
a("""<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c0a33"/><stop offset="1" stop-color="#3d0f4a"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1034"/><stop offset="1" stop-color="#5b2a86"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB6D9"/><stop offset="1" stop-color="#FF2E93"/></linearGradient>
<linearGradient id="fab" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="#7B2CBF"/></linearGradient>
<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a3a86"/><stop offset="1" stop-color="#3b1f55"/></linearGradient>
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
.key{animation:ky 4s ease-in-out infinite}
@keyframes ky{0%%,100%%{fill:#ff4fa3}33%%{fill:#a855f7}66%%{fill:#22d3ee}}
.neon{animation:ne 5s infinite}
.sw{transform-box:fill-box;transform-origin:50%% 0;animation:sw 3.2s ease-in-out infinite}
@keyframes sw{0%%,100%%{transform:rotate(-4deg)}50%%{transform:rotate(4deg)}}
.cl{animation:drift 30s linear infinite}
@keyframes drift{from{transform:translateX(-70px)}to{transform:translateX(250px)}}
@keyframes ne{0%%,18%%,22%%,60%%,64%%,100%%{opacity:1}20%%,62%%{opacity:.35}}
</style></defs>""" % color)
a(f'<rect width="{W}" height="{H}" rx="24" fill="url(#wall)"/>')
# papel de parede: losangos suaves
a('<g stroke="#FF69B4" stroke-opacity=".07" fill="none">' + "".join(f'<path d="M{x} 0L{x+60} 60L{x} 120L{x-60} 60Z" transform="translate(0 {y})"/>' for x in range(0, 1100, 120) for y in range(0, 420, 120)) + '</g>')
# janela com céu noturno
a('<rect x="46" y="56" width="168" height="170" rx="10" fill="#2a1245" stroke="#c9a6e8" stroke-width="4"/><rect x="54" y="64" width="152" height="154" rx="6" fill="url(#sky)"/>')
a('<circle cx="170" cy="100" r="17" fill="#FFF3C4"/><circle cx="178" cy="95" r="15" fill="#0b1034"/>')
a('<clipPath id="wclip"><rect x="54" y="64" width="152" height="154" rx="6"/></clipPath><g clip-path="url(#wclip)">'
  + "".join(f'<g transform="translate(0 {cy})"><g class="cl" style="animation-duration:{dur}s;animation-delay:-{dl}s"><ellipse cx="0" cy="0" rx="20" ry="7" fill="#fff" opacity=".95"/><ellipse cx="-10" cy="-5" rx="10" ry="8" fill="#fff" opacity=".95"/><ellipse cx="9" cy="-7" rx="12" ry="9" fill="#fff" opacity=".95"/></g></g>'
            for cy, dur, dl in ((92, 26, 9), (128, 38, 20), (160, 32, 3))) + '</g>')
for i in range(16):
    x, y = rnd.randint(62, 198), rnd.randint(70, 150)
    a(f'<circle class="tw" style="animation-delay:{rnd.random()*3:.1f}s" cx="{x}" cy="{y}" r="2.2" fill="#FF8CC6"/>')
a('<path d="M54 218L54 196L68 196L68 176L84 176L84 192L98 192L98 168L112 168L112 190L128 190L128 180L142 180L142 196L156 196L156 172L170 172L170 194L206 194L206 218Z" fill="#1a0b3a"/>')
a('<path d="M130 64V218M54 141H206" stroke="#c9a6e8" stroke-width="3"/>')
# letreiro neon
NEON = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "letreiro.json"), encoding="utf-8"))
a(f'<g class="neon" filter="url(#glow)"><path transform="translate({500-NEON["m"]["w"]/2:.1f} 84)" d="{NEON["m"]["d"]}" fill="none" stroke="#FF4FA3" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></g>')
a(f'<path transform="translate({500-NEON["a"]["w"]/2:.1f} 114)" d="{NEON["a"]["d"]}" fill="#C2185B"/>')
# cabideiro com vestidos
a('<path d="M58 452V262M206 452V262M52 262H212" stroke="#d9c2ee" stroke-width="5" stroke-linecap="round"/>')
pal = ["#FF69B4", "#C084FC", "#22D3EE", "#FF9DCB", "#A855F7", "#FF4FA3"]
for k in range(6):
    x = 76 + k * 24
    h = 62 + (k * 17) % 38
    a(f'<g class="sw" style="animation-delay:-{k*0.55:.2f}s"><path d="M{x} 256V262" stroke="#d9c2ee" stroke-width="2"/><path d="M{x-5} 266L{x+5} 266L{x+12} {266+h}L{x-12} {266+h}Z" fill="{pal[k]}" opacity=".92"/></g>')
# chão e tapete
a('<rect x="0" y="452" width="1000" height="28" fill="#1a0b2e"/><ellipse cx="500" cy="462" rx="340" ry="12" fill="#FF69B4" opacity=".22"/>')
# mesa
a('<rect x="262" y="344" width="12" height="108" fill="#3b1f55"/><rect x="856" y="344" width="12" height="108" fill="#3b1f55"/>')
a('<rect x="240" y="330" width="650" height="16" rx="6" fill="url(#desk)"/><rect x="240" y="330" width="650" height="4" rx="2" fill="#a56bd1" opacity=".7"/>')
# monitor
a('<rect class="rgb" x="330" y="124" width="340" height="168" rx="14" fill="#12081a" stroke="#ff4fa3" stroke-width="4" filter="url(#glow)"/>')
a('<rect x="342" y="136" width="316" height="144" rx="6" fill="#1b0b2a"/><rect x="342" y="136" width="316" height="22" rx="6" fill="#FF69B4"/>')
a('<text x="352" y="152" font-size="11" font-weight="700" fill="#1b0b2a" class="mono">ATELIE.EXE · COLEÇÃO %d</text>' % date.today().year)
a(f'<text x="648" y="152" text-anchor="end" font-size="11" font-weight="700" fill="#1b0b2a" class="mono">FIOS: {total}</text>')
mx = max(max(weeks), 1)
step = 296 / max(len(weeks), 1)
for i, v in enumerate(weeks):
    h = max(4, int((v / mx) ** 0.5 * 80))
    x = 352 + i * step
    a(f'<g><rect class="pl" style="animation-delay:{(i%9)*0.25:.2f}s" x="{x:.1f}" y="{262-h}" width="{step*0.76:.1f}" height="{h}" rx="2" fill="url(#bar)"/><circle cx="{x+step*0.38:.1f}" cy="{262-h-3}" r="1.8" fill="#FFF0F7"/></g>')
a('<text x="352" y="176" font-size="10" fill="#FFB6D9" class="mono">&gt; rolos de tecido por semana</text>')
a(f'<text x="352" y="274" font-size="10" fill="#FFD1E8" class="mono">sequência: {streak} dia(s) · {level}</text>')
a('<rect x="490" y="292" width="20" height="30" fill="#2a1540"/><rect x="450" y="320" width="100" height="10" rx="5" fill="#2a1540"/>')
# teclado
a('<rect x="380" y="335" width="240" height="9" rx="3" fill="#12081a" stroke="#4a3d66"/>')
for i in range(20):
    a(f'<rect class="key" style="animation-delay:{i*0.18:.2f}s" x="{384+i*11.6:.1f}" y="337.5" width="8" height="4" rx="1.5"/>')
# máquina de costura
a("""<g><rect x="700" y="308" width="96" height="22" rx="6" fill="#FF8CC6"/>
<path d="M708 308V268Q708 250 730 250H780V300H770V268H738Q726 268 726 280V308Z" fill="#FF69B4"/>
<circle cx="748" cy="238" r="7" fill="#E9D5FF"/><rect x="741" y="244" width="14" height="6" fill="#B58BE0"/>
<circle cx="722" cy="318" r="4" fill="#fff" opacity=".8"/>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 9;0 0" dur="0.5s" repeatCount="indefinite"/><rect x="774" y="296" width="2.4" height="16" fill="#e8e8f0"/></g>
</g>""")
# torre sob a mesa
a('<rect class="rgb" x="700" y="356" width="76" height="96" rx="8" fill="#12081a" stroke="#ff4fa3" stroke-width="3"/>')
for cy in (384, 424):
    a(f'<circle cx="738" cy="{cy}" r="16" fill="#1b0b2a" stroke="#4a2a66"/><g><animateTransform attributeName="transform" type="rotate" from="0 738 {cy}" to="360 738 {cy}" dur="3s" repeatCount="indefinite"/>' +
      "".join(f'<path d="M738 {cy}Q{738+6} {cy-14} 738 {cy-15}Q{738-6} {cy-10} 738 {cy}Z" fill="#FF69B4" opacity=".85" transform="rotate({k*60} 738 {cy})"/>' for k in range(6)) + '</g>')
# manequim
a("""<g transform="translate(932 140) scale(.8)"><ellipse cx="0" cy="388" rx="48" ry="8" fill="#12081a"/>
<rect x="-4" y="300" width="8" height="86" fill="#c9b6d9"/><circle cx="0" cy="136" r="7" fill="#c9b6d9"/>
<path d="M-17 146Q0 134 17 146L43 170Q51 206 31 236Q21 268 29 302L-29 302Q-21 268 -31 236Q-51 206 -43 170Z" fill="url(#fab)" stroke="#FFD1E8" stroke-width="1.5"/>
<path d="M-37 214Q0 238 37 214" fill="none" stroke="#FFD1E8" stroke-width="3" stroke-dasharray="2 5"/></g>""")
# gatinha sobre a mesa (sem colar)
a(cat(262, 266, 0.62, sleeping))
# brilhos
for i in range(26):
    x, y = rnd.randint(250, 990), rnd.randint(14, 110)
    if 240 < x < 760 and 40 < y < 125:
        continue
    r = rnd.choice([1.2, 1.8, 2.4])
    a(f'<path class="tw" style="animation-delay:{rnd.random()*3:.1f}s" fill="#FFD1E8" d="M{x} {y-r*3}L{x+r} {y-r}L{x+r*3} {y}L{x+r} {y+r}L{x} {y+r*3}L{x-r} {y+r}L{x-r*3} {y}L{x-r} {y-r}Z"/>')
a('</svg>')
# ---- paleta rosa (aprovada): troca as cores-base do desenho ----
PINK = {
 '#1c0a33':'#FFE9F3','#3d0f4a':'#FFC4DE','stroke-opacity=".07"':'stroke-opacity=".22"',
 '#0b1034':'#BDE7FF','#5b2a86':'#FFE3F1','#2a1245':'#FFFFFF','#c9a6e8':'#FF8CC6','#1a0b3a':'#F6A6C8','#FFF3C4':'#FFE08A',
 '#FFB6D9':'#D81B7A',
 '#d9c2ee':'#D86BA0','#C084FC':'#FFFFFF','#22D3EE':'#FFD166','#A855F7':'#E91E8C',
 '#1a0b2e':'#F59CC4','#6a3a86':'#FFF7FB','#3b1f55':'#E79BC0','#a56bd1':'#FFFFFF',
 '#12081a':'#1d1219','#1b0b2a':'#2a1824','#2a1540':'#4a3340','#4a2a66':'#6a4a5a','#4a3d66':'#6a4a5a',
 '#a855f7;':'#FF9DCB;','#22d3ee':'#FFFFFF',
 '#7B2CBF':'#FF8CC6','#c9b6d9':'#EBCBDC',
 '#FFD1E8':'#FFFFFF',
}
svg = "\n".join(o)
for k, v in PINK.items():
    svg = svg.replace(k, v)
svg = svg.replace("#a855f7", "#FF9DCB")
svg = svg.replace("</defs>", '<filter id="ds" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#C2185B" flood-opacity=".35"/></filter></defs>', 1)
svg = svg.replace('<g transform="translate(262,266) scale(0.62)">', '<g filter="url(#ds)" transform="translate(262,266) scale(0.62)">')
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w", encoding="utf-8", newline="\n").write(svg)
print("atelier:", total, "contribuições, streak", streak, level, "| gata dormindo" if sleeping else "| gata acordada")
