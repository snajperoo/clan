import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ОБНОВИТЬ CSS ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# --- СОСТАВ: 3 столбца × 2 строки ---
old_roster = r'/\* ===== ROSTER GRID LAYOUT ===== \*/.*?\.free-player-item\.dragging\s*\{[^}]*\}'

new_roster = """/* ===== ROSTER GRID LAYOUT ===== */
.roster-layout {
  display: flex;
  gap: 20px;
  align-items: flex-start;
}
.roster-board {
  flex: 1;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: repeat(2, auto);
  gap: 20px;
}
.squad-card {
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
}
.squad-title {
  text-align: center;
  color: var(--accent-color);
  font-weight: bold;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border-color);
  text-transform: uppercase;
  letter-spacing: 1px;
  font-size: 1em;
}
.role-slot {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 12px;
  margin-bottom: 6px;
  border-radius: var(--radius);
  background: var(--input-bg);
  border: 1px solid var(--border-color);
  min-height: 42px;
  transition: 0.2s;
}
.role-slot.drag-over {
  border-color: var(--success-color);
  background: rgba(76, 175, 80, 0.1);
}
.role-slot span {
  font-size: 0.9em;
  font-weight: bold;
  font-family: 'Courier New', monospace;
}
.role-slot .player-name {
  color: var(--accent-color);
  cursor: pointer;
  text-decoration: underline;
}
.role-slot .empty-slot {
  color: var(--text-muted);
}
.free-players-panel {
  width: 300px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  position: sticky;
  top: 10px;
  min-height: 200px;
}
.free-players-panel h3 {
  margin-top: 0;
  color: var(--accent-color);
  text-transform: uppercase;
  font-size: 1em;
  margin-bottom: 10px;
}
.free-player-item {
  background: var(--input-bg);
  padding: 10px 12px;
  border-radius: var(--radius);
  margin-bottom: 6px;
  cursor: grab;
  border: 1px solid var(--border-color);
  font-family: 'Courier New', monospace;
  font-weight: bold;
  font-size: 0.9em;
  transition: 0.2s;
}
.free-player-item:hover {
  border-color: var(--accent-color);
  transform: translateX(3px);
}
.free-player-item.dragging {
  opacity: 0.5;
}"""

css = re.sub(old_roster, new_roster, css, flags=re.DOTALL)
print("✓ Roster: 3 столбца × 2 строки")

# --- ИСТОРИЯ: sticky панель + прокрутка только у матчей ---
old_history_css = r'/\* ===== ИСТОРИЯ: ФИКСИРОВАННАЯ ПАНЕЛЬ \+ ПРОКРУТКА ===== \*/.*?\.history-card\.loss\s*\{[^}]*\}'

new_history_css = """/* ===== ИСТОРИЯ: STICKY ПАНЕЛЬ + ПРОКРУТКА МАТЧЕЙ ===== */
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
}

@media (max-width: 1200px) {
  .roster-board {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .roster-board {
    grid-template-columns: 1fr;
  }
  .history-stats-row {
    grid-template-columns: 1fr;
  }
  .history-winrate-section {
    flex-direction: column;
  }
}"""

css = re.sub(old_history_css, new_history_css, css, flags=re.DOTALL)
print("✓ History: sticky панель + прокрутка матчей")

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: roster 3x2 grid + history sticky panel'")
print("  git push")