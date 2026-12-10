import re
p = r"C:\clan-site-v3\src\style.css"
new_root = ''':root {
  --bg-color: #0e0b09;
  --bg-gradient: radial-gradient(circle at top left, #1c1410, #0e0b09);
  --text-color: #e0d5c3;
  --panel-bg: rgba(28, 20, 16, 0.88);
  --card-bg: rgba(38, 28, 22, 0.92);
  --border-color: #3d2a1e;
  --accent-color: #d4af37;
  --accent-glow: rgba(212, 175, 55, 0.35);
  --success-color: #6f9c4f;
  --danger-color: #a52a2a;
  --text-muted: #8a7a66;
  --input-bg: #14100c;
  --radius: 4px;
  --sidebar-width: 240px;
  --sidebar-collapsed: 64px;
}'''
with open(p, "r", encoding="utf-8") as f:
    css = f.read()
css = re.sub(r':root\s*\{[^}]*\}', new_root, css, count=1)
with open(p, "w", encoding="utf-8") as f:
    f.write(css)
print("DONE")