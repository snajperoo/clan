import os
import re

ROOT = r"C:\clan-site-v3"

css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Увеличиваем высоту tab-history и уменьшаем верхнюю панель
css = css.replace(
    "#tab-history {\n  height: calc(100vh - 140px) !important;\n}",
    "#tab-history {\n  height: calc(100vh - 100px) !important;\n}"
)

css = css.replace(
    ".history-top-panel {\n  padding: 10px 0 !important;\n}",
    ".history-top-panel {\n  padding: 5px 0 !important;\n}"
)

css = css.replace(
    ".history-stat-card {\n  padding: 10px 15px !important;\n}",
    ".history-stat-card {\n  padding: 8px 12px !important;\n}"
)

css = css.replace(
    ".history-stat-card strong {\n  font-size: 1.8em !important;\n}",
    ".history-stat-card strong {\n  font-size: 1.5em !important;\n}"
)

css = css.replace(
    ".history-winrate-section {\n  margin-bottom: 5px !important;\n  gap: 20px !important;\n}",
    ".history-winrate-section {\n  margin-bottom: 0px !important;\n  gap: 15px !important;\n}"
)

# Увеличиваем минимальную высоту карточек и контейнера
if '.horizontal-history {' in css:
    css = css.replace(
        ".horizontal-history {\n  flex: 1;\n  display: flex;\n  flex-direction: row;\n  flex-wrap: nowrap;\n  gap: 15px;\n  overflow-x: auto;\n  overflow-y: auto;\n  padding: 15px 5px;\n  align-items: flex-start;\n}",
        ".horizontal-history {\n  flex: 1;\n  display: flex;\n  flex-direction: row;\n  flex-wrap: nowrap;\n  gap: 15px;\n  overflow-x: auto;\n  overflow-y: auto;\n  padding: 15px 5px;\n  align-items: flex-start;\n  min-height: 350px;\n}"
    )

if '.history-card {' in css:
    css = css.replace(
        ".history-card {\n  min-width: 240px;\n  max-width: 240px;\n  background: var(--card-bg);\n  border-radius: var(--radius);\n  padding: 15px;\n  border: 1px solid var(--border-color);\n  display: flex;\n  flex-direction: column;\n  gap: 5px;\n  flex-shrink: 0;\n}",
        ".history-card {\n  min-width: 240px;\n  max-width: 240px;\n  min-height: 280px;\n  background: var(--card-bg);\n  border-radius: var(--radius);\n  padding: 15px;\n  border: 1px solid var(--border-color);\n  display: flex;\n  flex-direction: column;\n  gap: 5px;\n  flex-shrink: 0;\n}"
    )

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("✓ Увеличена высота области матчей")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: increase history cards height'")
print("  git push")