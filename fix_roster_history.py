import os

ROOT = r"C:\clan-site-v3"

# ====== 1. ИСПРАВИТЬ history.ts — нумерация этапов ======
history_path = os.path.join(ROOT, "src/modules/history.ts")
with open(history_path, "r", encoding="utf-8") as f:
    content = f.read()

# Заменяем "Этап ${match.stage_number ?? '-'}" на нормальное отображение
content = content.replace(
    '<div style="font-size:0.8em;color:var(--accent-color)">Этап ${match.stage_number ?? \'-\'}</div>',
    '<div style="font-size:0.9em;color:var(--accent-color);font-weight:bold">Этап ${match.stage_number ?? \'-\'}</div>'
)

# Также в функции addMatchHistory — добавляем stage_number
content = content.replace(
    "await supabaseClient.from('clan_matches').insert([{ match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый', map_name: 'Низина', season_id: seasonId }])",
    "const { data: lastMatch } = await supabaseClient.from('clan_matches').select('stage_number').order('stage_number', { ascending: false }).limit(1).single();\n  const nextStage = lastMatch?.stage_number ? Math.min(lastMatch.stage_number + 1, 12) : 1;\n  await supabaseClient.from('clan_matches').insert([{ match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый', map_name: 'Низина', stage_number: nextStage, season_id: seasonId }])"
)

with open(history_path, "w", encoding="utf-8") as f:
    f.write(content)
print("✓ history.ts: добавлена нумерация этапов")

# ====== 2. ИСПРАВИТЬ roster.ts — убедиться что initDragAndDrop работает ======
roster_path = os.path.join(ROOT, "src/modules/roster.ts")
with open(roster_path, "r", encoding="utf-8") as f:
    content = f.read()

# Добавляем отладку
if "console.log('initDragAndDrop'" not in content:
    content = content.replace(
        "export function initDragAndDrop(filterText = '') {",
        "export function initDragAndDrop(filterText = '') {\n  console.log('initDragAndDrop called, players:', state.activePlayers.length, 'squads:', state.SQUADS_CONFIG.length);"
    )
    with open(roster_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("✓ roster.ts: добавлена отладка")

# ====== 3. ОБНОВИТЬ CSS для roster ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

roster_css = """

/* ===== ROSTER GRID LAYOUT ===== */
.roster-layout {
  display: flex;
  gap: 20px;
  align-items: flex-start;
}
.roster-board {
  flex: 1;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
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
}
"""

if 'ROSTER GRID LAYOUT' not in css:
    css += roster_css
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("✓ CSS: добавлены стили для roster")

# ====== 4. ПРОВЕРИТЬ main.ts ======
main_path = os.path.join(ROOT, "src/main.ts")
with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

if "if (tabName === 'tab-roster') roster.initDragAndDrop();" in main:
    print("✓ main.ts: вызов initDragAndDrop есть")
else:
    print("⚠️ main.ts: вызов initDragAndDrop ОТСУТСТВУЕТ!")
    # Добавляем
    main = main.replace(
        "if (tabName === 'tab-profile') {",
        "if (tabName === 'tab-roster') roster.initDragAndDrop();\n  if (tabName === 'tab-profile') {"
    )
    with open(main_path, "w", encoding="utf-8") as f:
        f.write(main)
    print("✓ main.ts: вызов добавлен")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: roster layout + history stage numbers'")
print("  git push")