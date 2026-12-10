import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ОБНОВИТЬ HTML ИСТОРИИ ======
html_path = os.path.join(ROOT, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Находим блок истории и заменяем структуру
old_history_pattern = r'<div id="tab-history" class="tab-content">.*?</div>\s*</div>\s*</main>'

new_history = '''<div id="tab-history" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">История матчей</h2>
          </div>
          <div class="history-top-panel">
            <div class="history-stats-row">
              <div class="history-stat-card rating">
                <div style="color:var(--accent-color); font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Рейтинг</div>
                <div><strong id="hr-rating" style="color:var(--accent-color); font-size:2.2em; font-family:'Courier New', monospace;">1000</strong></div>
              </div>
              <div class="history-stat-card tier">
                <div style="color:var(--text-muted); font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Тир</div>
                <div><strong id="hr-tier" style="color:var(--accent-color); font-size:2.2em; font-family:'Courier New', monospace;">E</strong></div>
              </div>
              <div class="history-stat-card gears">
                <div style="color:#9cdcfe; font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Гильзы</div>
                <div><strong id="hr-gears" style="color:#9cdcfe; font-size:2.2em; font-family:'Courier New', monospace;">0</strong></div>
              </div>
            </div>
            <div class="history-winrate-section">
              <div style="width: 150px; height: 150px;"><canvas id="matchHistoryChart"></canvas></div>
              <div id="history-winrate" style="display:flex; flex-direction:column; gap:8px; font-size:1em; font-family:'Courier New', monospace;">
                <div><span style="color:var(--text-muted);">Победы:</span> <strong id="hr-wins" style="color:var(--success-color);">0</strong> <span id="hr-wins-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Поражения:</span> <strong id="hr-losses" style="color:var(--danger-color);">0</strong> <span id="hr-losses-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Ничьи:</span> <strong id="hr-draws" style="color:var(--accent-color);">0</strong> <span id="hr-draws-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Всего:</span> <strong id="hr-total">0</strong> игр</div>
              </div>
            </div>
            <div style="display:flex; justify-content:center; margin: 20px 0;" class="admin-only">
              <button class="btn" onclick="addMatchHistory()">Добавить матч</button>
            </div>
          </div>
          <div class="horizontal-history" id="history-timeline"></div>
        </div>
      </div>
    </main>
  </div>'''

html = re.sub(old_history_pattern, new_history, html, flags=re.DOTALL)
print("✓ HTML истории обновлён")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

# ====== 2. ОБНОВИТЬ CSS ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

history_css = """

/* ===== ИСТОРИЯ: ФИКСИРОВАННАЯ ПАНЕЛЬ + ПРОКРУТКА ===== */
#tab-history {
  display: flex;
  flex-direction: column;
  height: calc(100vh - 100px);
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

@media (max-width: 768px) {
  .history-stats-row {
    grid-template-columns: 1fr;
  }
  .history-winrate-section {
    flex-direction: column;
  }
}
"""

if 'ИСТОРИЯ: ФИКСИРОВАННАЯ ПАНЕЛЬ' not in css:
    css += history_css
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("✓ CSS истории обновлён")
else:
    print("✓ CSS уже обновлён")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: history sticky panel + horizontal scroll'")
print("  git push")