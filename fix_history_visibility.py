import os
import re

ROOT = r"C:\clan-site-v3"

css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Находим блок истории и исправляем #tab-history
old = "#tab-history {\n  display: flex !important;\n  flex-direction: column !important;\n  height: calc(100vh - 200px) !important;\n  overflow: hidden !important;\n}"

new = """#tab-history {
  display: none !important;
  flex-direction: column;
  height: calc(100vh - 200px);
  overflow: hidden;
}

#tab-history.active {
  display: flex !important;
}"""

if old in css:
    css = css.replace(old, new)
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("✓ Исправлено: история скрыта когда не активна")
else:
    print("⚠️ Паттерн не найден, пробуем regex...")
    css = re.sub(
        r'#tab-history\s*\{\s*display:\s*flex\s*!important;',
        '#tab-history {\n  display: none !important;',
        css
    )
    # Добавляем правило для активной вкладки
    if '#tab-history.active' not in css:
        css += "\n\n#tab-history.active {\n  display: flex !important;\n}"
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("✓ Исправлено через regex")

print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: history visibility'")
print("  git push")