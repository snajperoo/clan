import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ОБНОВИТЬ index.html ======
html_path = os.path.join(ROOT, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# --- ЗАМЕНА БЛОКА АНАЛИТИКИ ---
old_analytics = r'''<div id="tab-analytics" class="tab-content">.*?</div>\s*</div>\s*</div>\s*</main>'''

new_analytics = '''<div id="tab-analytics" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">Аналитика</h2>
            <button class="btn admin-only" onclick="sendAnalyticsScreenshot()" style="background:#5865F2; color:white;">Опубликовать</button>
          </div>
          <div class="analytics-grid">
            <div class="analytics-card">
              <h3 style="color:var(--accent-color); text-align:center; margin-bottom:15px; text-transform: uppercase;">ТОП КД</h3>
              <table id="top-kd-table" style="width:100%;"><thead><tr><th>#</th><th>Боец</th><th>КД</th></tr></thead><tbody></tbody></table>
            </div>
            <div class="analytics-card">
              <h3 style="color:var(--success-color); text-align:center; margin-bottom:15px; text-transform: uppercase;">ТОП КДА</h3>
              <table id="top-kda-table" style="width:100%;"><thead><tr><th>#</th><th>Боец</th><th>КДА</th></tr></thead><tbody></tbody></table>
            </div>
            <div class="analytics-card">
              <h3 style="color:var(--accent-color); text-align:center; margin-bottom:15px; text-transform: uppercase;">ТОП ОЧКИ</h3>
              <table id="top-points-table" style="width:100%;"><thead><tr><th>#</th><th>Боец</th><th>Очки</th></tr></thead><tbody></tbody></table>
            </div>
            <div class="analytics-card">
              <h3 style="color:#9cdcfe; text-align:center; margin-bottom:15px; text-transform: uppercase;">СТАТИСТИКА ПО КАРТАМ</h3>
              <table id="map-stats-table" style="width:100%;">
                <thead><tr><th>Карта</th><th>Игр</th><th>Победы</th><th>Винрейт</th></tr></thead>
                <tbody></tbody>
              </table>
            </div>
          </div>
          <div class="stats-summary">
            <div><span style="color:var(--text-muted);">Всего:</span> <strong id="stat-total-players">0</strong></div>
            <div><span style="color:var(--text-muted);">В отрядах:</span> <strong id="stat-in-squads">0</strong></div>
            <div><span style="color:var(--text-muted);">Резерв:</span> <strong id="stat-free">0</strong></div>
          </div>
          <div class="analytics-card" style="margin-top: 25px;">
            <h3 style="color:var(--accent-color); text-align:center; margin-top:0; text-transform: uppercase;">Средние</h3>
            <div class="stats-summary" style="margin-top:15px;">
              <div><span style="color:var(--text-muted); font-size:0.8em;">КД (этап)</span><br><strong id="avg-kd-stage" style="font-size:1.5em; color:var(--accent-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">КДА (этап)</span><br><strong id="avg-kda-stage" style="font-size:1.5em; color:var(--accent-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">Очки (этап)</span><br><strong id="avg-points-stage" style="font-size:1.5em; color:var(--accent-color);">0</strong></div>
            </div>
            <div class="stats-summary" style="margin-top:15px; border-top: 1px solid var(--border-color); padding-top: 15px;">
              <div><span style="color:var(--text-muted); font-size:0.8em;">Общий КД</span><br><strong id="avg-kd-total" style="font-size:1.5em; color: var(--success-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">Общий КДА</span><br><strong id="avg-kda-total" style="font-size:1.5em; color: var(--success-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">Общие очки</span><br><strong id="avg-points-total" style="font-size:1.5em; color: var(--success-color);">0</strong></div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>'''

html = re.sub(old_analytics, new_analytics, html, flags=re.DOTALL)
print("✓ Аналитика обновлена")

# --- ЗАМЕНА БЛОКА ИСТОРИИ ---
old_history = r'''<div id="tab-history" class="tab-content">.*?<div class="horizontal-history" id="history-timeline"></div>\s*</div>'''

new_history = '''<div id="tab-history" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">История матчей</h2>
          </div>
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
          <div style="display:flex; justify-content:center; margin-bottom: 20px;" class="admin-only"><button class="btn" onclick="addMatchHistory()">Добавить матч</button></div>
          <div class="horizontal-history" id="history-timeline"></div>
        </div>'''

html = re.sub(old_history, new_history, html, flags=re.DOTALL)
print("✓ История обновлена")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

# ====== 2. ОБНОВИТЬ CSS ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Добавляем новые стили в конец
new_css = """

/* ===== УЛУЧШЕННАЯ АНАЛИТИКА ===== */
.analytics-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 25px;
}
.analytics-card {
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 20px;
  border: 1px solid var(--border-color);
}
.analytics-card table { border-collapse: collapse; }
.analytics-card th, .analytics-card td {
  padding: 8px; border-bottom: 1px solid var(--border-color); text-align: left;
}
.analytics-card td:first-child { font-weight: bold; color: var(--accent-color); width: 30px; }

.stats-summary {
  display: flex;
  justify-content: space-around;
  text-align: center;
  font-size: 1.1em;
  margin-top: 15px;
  flex-wrap: wrap;
  gap: 15px;
}
.stats-summary div {
  background: var(--card-bg);
  padding: 15px 20px;
  border-radius: var(--radius);
  border: 1px solid var(--border-color);
}

/* ===== УЛУЧШЕННАЯ ИСТОРИЯ ===== */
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
  margin-bottom: 30px;
  flex-wrap: wrap;
}

.horizontal-history {
  display: flex;
  flex-direction: row;
  gap: 15px;
  overflow-x: auto;
  padding: 10px 0;
  scroll-behavior: smooth;
}
.history-card {
  min-width: 260px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.history-card.win { border-color: var(--success-color); }
.history-card.loss { border-color: var(--danger-color); }

/* ===== АДАПТИВ ===== */
@media (max-width: 1200px) {
  .analytics-grid { grid-template-columns: repeat(2, 1fr); }
  .history-stats-row { grid-template-columns: repeat(3, 1fr); }
}
@media (max-width: 768px) {
  .analytics-grid { grid-template-columns: 1fr; }
  .history-stats-row { grid-template-columns: 1fr; }
  .history-winrate-section { flex-direction: column; }
}
"""

if 'УЛУЧШЕННАЯ АНАЛИТИКА' not in css:
    css += new_css
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("✓ CSS обновлён")
else:
    print("✓ CSS уже обновлён")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'improve: analytics and history layouts'")
print("  git push")