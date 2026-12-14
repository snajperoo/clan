import os
import re

ROOT = r"C:\clan-site-v3"

css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Находим и заменяем блок истории
old_history = r'#tab-history\s*\{\s*display:\s*none\s*!important;\s*flex-direction:\s*column;\s*height:\s*calc\(100vh\s*-\s*200px\);\s*overflow:\s*hidden;\s*\}'

new_history = """#tab-history {
  display: none !important;
  flex-direction: column;
  height: calc(100vh - 140px);
  overflow: hidden;
}"""

css = re.sub(old_history, new_history, css)

# Также исправляем horizontal-history — убираем min-height: 0
css = css.replace(
    ".horizontal-history {\n  flex: 1 !important;\n  display: flex !important;\n  flex-direction: row !important;\n  flex-wrap: nowrap !important;\n  gap: 15px;\n  overflow-x: auto !important;\n  overflow-y: hidden !important;\n  padding: 15px 5px;\n  min-height: 0 !important;\n}",
    ".horizontal-history {\n  flex: 1 !important;\n  display: flex !important;\n  flex-direction: row !important;\n  flex-wrap: nowrap !important;\n  gap: 15px;\n  overflow-x: auto !important;\n  overflow-y: hidden !important;\n  padding: 15px 5px;\n  align-items: flex-start;\n}"
)

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("✓ Высота истории увеличена, карточки не обрезаются")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: history height'")
print("  git push")
