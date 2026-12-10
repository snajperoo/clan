css_path = r"C:\clan-site-v3\src\style.css"

with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

print("=== Исправление CSS для tab-profile ===\n")

# Удаляем проблемное правило
css = css.replace('body.is-admin #tab-profile { display: block !important; }', '')
print("✓ Удалено правило: body.is-admin #tab-profile { display: block !important; }")

# Удаляем все дублирующиеся правила для #tab-profile
import re
css = re.sub(r'#tab-profile\s*\{\s*display:\s*none\s*!important;\s*\}', '', css)
css = re.sub(r'#tab-profile\.active\s*\{\s*display:\s*block\s*!important;\s*\}', '', css)

# Добавляем правильные правила в конец
correct_css = """

/* ===== ИСПРАВЛЕНИЕ: tab-profile подчиняется классу .active ===== */
#tab-profile { display: none !important; }
#tab-profile.active { display: block !important; }

#tab-profile .profile-layout { display: flex !important; gap: 20px; height: calc(100vh - 200px); }
#tab-profile .player-list-panel { display: flex !important; flex-direction: column; width: 380px; background: var(--card-bg); border-radius: var(--radius); border: 1px solid var(--border-color); overflow: hidden; }
#tab-profile .profile-form-panel { display: block !important; flex: 1; background: var(--card-bg); border-radius: var(--radius); padding: 20px; border: 1px solid var(--border-color); overflow-y: auto; }
"""

css += correct_css
print("✓ Добавлены правильные правила")

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: profile tab overlay'")
print("  git push")