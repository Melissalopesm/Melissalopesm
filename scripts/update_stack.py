"""Atualiza a seção de stack do README com as linguagens dos repositórios próprios."""
import json, os, re, urllib.request

USER = "Melissalopesm"
ICONS = {
    "HTML": "html", "CSS": "css", "SCSS": "sass", "JavaScript": "js", "TypeScript": "ts",
    "Ruby": "ruby", "Python": "python", "Jupyter Notebook": "python", "Java": "java", "C": "c",
    "C++": "cpp", "C#": "cs", "PHP": "php", "Go": "go", "Rust": "rust", "Kotlin": "kotlin",
    "Swift": "swift", "Dart": "dart", "Shell": "bash", "Processing": "processing",
    "Solidity": "solidity", "Vue": "vue", "Dockerfile": "docker", "PLpgSQL": "postgres",
}

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "stack-updater", "Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

cfg = json.load(open("stack.json", encoding="utf-8"))
detected = {}
for repo in get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner"):
    if repo["fork"] or repo["archived"]:
        continue
    for lang, size in get(repo["languages_url"]).items():
        detected[lang] = detected.get(lang, 0) + size

icons = list(cfg["fixos"])
for lang, _ in sorted(detected.items(), key=lambda kv: -kv[1]):
    icon = ICONS.get(lang)
    if icon and icon not in icons:
        icons.append(icon)

block = ('<!--STACK:START-->\n<img src="https://skillicons.dev/icons?i=%s&theme=light&perline=6" alt="Skills"/>\n<!--STACK:END-->'
         % ",".join(icons))
text = open("README.md", encoding="utf-8").read()
new = re.sub(r"<!--STACK:START-->.*?<!--STACK:END-->", block, text, flags=re.S)
if new != text:
    open("README.md", "w", encoding="utf-8", newline="\n").write(new)
    print("README atualizado:", ",".join(icons))
else:
    print("Sem mudanças")
