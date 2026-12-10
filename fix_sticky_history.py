import os
import re

ROOT = r"C:\clan-site-v3"

css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Удаляем старый блок истории
css = re.sub(r'/\* ===== ИСТОРИЯ:.*?\*/.*?\.history-card\.loss\s*\{[^}]*border-width:\s*2px;\s*\}', '', css, flags=re.DOTALL)

new_history_css = """

/* ===== ИСТОРИЯ: STICKY ПАНЕЛЬ ===== */
#tab-history {
  position: relative;
}

.history-top-panel {
  position: sticky;
  top: 0;
  z-index: 100;
  background: var(--bg-color);
  padding: 15px 0;
  margin-bottom: 15px;
  border-bottom: 2px solid var(--border-color);
}

.history-stats-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 15px;
  margin-bottom: 15px;
}

.history-stat-card {
  border-radius: var(--radius);
  padding: 15px 20px;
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
  gap: 30px;
  margin-bottom: 10px;
  flex-wrap: wrap;
}

.horizontal-history {
  display: flex;
  flex-direction: row;
  flex-wrap: nowrap;
  gap: 15px;
  overflow-x: auto;
  overflow-y: visible;
  padding: 15px 5px;
  scroll-behavior: smooth;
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
  min-width: 260px;
  max-width: 260px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex-shrink: 0;
}

.history-card.win {
  border-color: var(--success-color);
  border-width: 2px;
}

.history-card.loss {
  border-color: var(--danger-color);
  border-width: 2px;
}

@media (max-width: 768px) {
  .history-stats-row {
    grid-template-columns: 1fr;
  }
  .history-winrate-section {
    flex-direction: column;
  }
}
"""

css += new_history_css
with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("✓ CSS истории исправлен: sticky панель")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: history sticky panel'")
print("  git push")