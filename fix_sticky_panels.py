import os
import re

ROOT = r"C:\clan-site-v3"

css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# ====== 1. ИСТОРИЯ: панель всегда по центру при горизонтальной прокрутке ======
old_history = r'/\* ===== ИСТОРИЯ: STICKY ПАНЕЛЬ \+ ПРОКРУТКА МАТЧЕЙ ===== \*/.*?\.history-card\.loss\s*\{[^}]*border-width:\s*2px;\s*\}'

new_history = """/* ===== ИСТОРИЯ: ПАНЕЛЬ ВСЕГДА ПО ЦЕНТРУ ===== */
#tab-history {
  display: flex;
  flex-direction: column;
  height: calc(100vh - 100px);
  overflow: hidden;
}

#tab-history .stage-header {
  flex-shrink: 0;
}

.history-top-panel {
  flex-shrink: 0;
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  border-radius: var(--radius);
  padding: 20px;
  margin-bottom: 20px;
  position: sticky;
  top: 0;
  z-index: 10;
  width: 100%;
}

.history-stats-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 25px;
}

.history-stat-card {
  border-radius: var(--radius);
  padding: 20px 25px;
  text-align: center;
  border: 2px solid;
}

.history-stat-card.rating {
  background: rgba(255,152,0,0.1);
  border-color: var(--accent-color);
}

.history-stat-card.tier {
  background: rgba(255,255,255,0.05);
  border-color: #555;
}

.history-stat-card.gears {
  background: rgba(156,220,254,0.05);
  border-color: #9cdcfe;
}

.history-winrate-section {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 40px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.horizontal-history {
  flex: 1;
  display: flex;
  flex-direction: row;
  gap: 15px;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 15px 0;
  scroll-behavior: smooth;
  min-height: 0;
}

.horizontal-history::-webkit-scrollbar {
  height: 8px;
}

.horizontal-history::-webkit-scrollbar-track {
  background: var(--bg-color);
  border-radius: 4px;
}

.horizontal-history::-webkit-scrollbar-thumb {
  background: var(--accent-color);
  border-radius: 4px;
}

.history-card {
  min-width: 280px;
  max-width: 280px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  gap: 8px;
  flex-shrink: 0;
}

.history-card.win {
  border-color: var(--success-color);
  border-width: 2px;
}

.history-card.loss {
  border-color: var(--danger-color);
  border-width: 2px;
}"""

css = re.sub(old_history, new_history, css, flags=re.DOTALL)
print("✓ История: панель всегда по центру")

# ====== 2. СОСТАВ: резерв скроллится вместе со страницей ======
old_roster = r'\.free-players-panel\s*\{[^}]*position:\s*sticky;[^}]*top:\s*10px;[^}]*\}'

new_roster = """.free-players-panel {
  width: 300px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  min-height: 200px;
}"""

css = re.sub(old_roster, new_roster, css)
print("✓ Состав: резерв скроллится со страницей")

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: sticky panels behavior'")
print("  git push")