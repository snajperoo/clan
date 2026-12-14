import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ИСПРАВИТЬ КОРНЕВЫЕ СТИЛИ LAYOUT ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Удаляем старые правила для main-content и content-area
css = re.sub(r'\.main-content\s*\{[^}]*\}', '', css)
css = re.sub(r'\.content-area\s*\{[^}]*\}', '', css)

# Удаляем все блоки истории
css = re.sub(r'/\* ===== ИСТОРИЯ.*?\*/.*?\.history-card\.loss\s*\{[^}]*border-width:\s*2px;\s*\}', '', css, flags=re.DOTALL)

# Добавляем правильные корневые стили + историю
root_layout = """

/* ===== КОРНЕВОЙ LAYOUT ===== */
html, body {
  height: 100%;
  margin: 0;
  overflow: hidden;
}

.app-layout {
  display: flex;
  height: 100vh;
  overflow: hidden;
}

.main-content {
  flex: 1;
  margin-left: var(--sidebar-width);
  transition: margin-left 0.3s ease;
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
}

.sidebar.collapsed ~ .main-content {
  margin-left: var(--sidebar-collapsed);
}

.top-bar {
  flex-shrink: 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  border-bottom: 1px solid var(--border-color);
  background: var(--panel-bg);
  flex-wrap: wrap;
  gap: 10px;
}

.top-bar h1 {
  color: var(--accent-color);
  font-size: 24px;
  text-transform: uppercase;
  letter-spacing: 2px;
  text-shadow: 0 0 10px var(--accent-glow);
}

.content-area {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
  overflow-x: hidden;
  min-height: 0;
}

.tab-content {
  display: none;
  animation: fadeIn 0.3s ease;
}

.tab-content.active {
  display: block;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(5px); }
  to { opacity: 1; transform: translateY(0); }
}

/* ===== ИСТОРИЯ: ФИКСИРОВАННАЯ ПАНЕЛЬ + ПРОКРУТКА МАТЧЕЙ ===== */
#tab-history {
  display: flex !important;
  flex-direction: column !important;
  height: calc(100vh - 200px) !important;
  overflow: hidden !important;
}

.history-top-panel {
  flex-shrink: 0 !important;
  background: var(--bg-color);
  padding: 15px 0;
  border-bottom: 2px solid var(--border-color);
  margin-bottom: 15px;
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
  flex: 1 !important;
  display: flex !important;
  flex-direction: row !important;
  flex-wrap: nowrap !important;
  gap: 15px;
  overflow-x: auto !important;
  overflow-y: hidden !important;
  padding: 15px 5px;
  min-height: 0 !important;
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

css += root_layout
with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("✓ Корневой layout + история переписаны")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: root layout + history fixed panel'")
print("  git push")