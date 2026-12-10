import os

ROOT = r"C:\clan-site-v3"
html_path = os.path.join(ROOT, "index.html")

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Проверяем, есть ли блок tab-profile с содержимым
if 'id="tab-profile"' in html and 'id="player-list-container"' in html:
    print("HTML structure OK - tab-profile exists with content")
else:
    print("WARNING: tab-profile or player-list-container missing!")
    
# Проверяем CSS правила
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

if '.tab-content.active { display: block !important; }' in css:
    print("CSS rule for active tab exists")
else:
    print("WARNING: CSS rule for active tab missing!")

# Проверяем, что admin-only не ломает табы
if 'body.is-admin .tab-content.admin-only.active { display: block !important; }' in css:
    print("CSS admin tab override exists")
else:
    print("WARNING: admin tab override missing!")