import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ИСПРАВИТЬ CSS ИСТОРИИ ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Удаляем старый блок истории
css = re.sub(r'/\* ===== ИСТОРИЯ:.*?\*/.*?\.history-card\.loss\s*\{[^}]*border-width:\s*2px;\s*\}', '', css, flags=re.DOTALL)

new_history_css = """

/* ===== ИСТОРИЯ: STICKY ПАНЕЛЬ + ГОРИЗОНТАЛЬНАЯ ПРОКРУТКА ===== */
#tab-history {
  /* обычный flow, без overflow hidden */
}

.history-top-panel {
  position: sticky;
  top: 0;
  z-index: 10;
  background: var(--bg-color);
  padding: 15px 0;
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

/* Контейнер матчей с горизонтальной прокруткой */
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
print("✓ CSS истории исправлен")

# ====== 2. ИСПРАВИТЬ history.ts — нумерация этапов ======
history_path = os.path.join(ROOT, "src/modules/history.ts")
with open(history_path, "r", encoding="utf-8") as f:
    content = f.read()

# Исправляем функцию addMatchHistory — добавляем авто-нумерацию
old_add = """export async function addMatchHistory() {
  const date = prompt('Дата (ГГГГ-ММ-ДД):', new Date().toISOString().split('T')[0]); if (!date) return
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId
  await supabaseClient.from('clan_matches').insert([{ match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый', map_name: 'Низина', season_id: seasonId }])
  showToast('Добавлен', 'success'); loadMatchHistory()
}"""

new_add = """export async function addMatchHistory() {
  const date = prompt('Дата (ГГГГ-ММ-ДД):', new Date().toISOString().split('T')[0]); if (!date) return
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId
  // Получаем последний stage_number и увеличиваем на 1 (макс 12)
  const { data: lastMatch } = await supabaseClient.from('clan_matches').select('stage_number').order('stage_number', { ascending: false }).limit(1).maybeSingle()
  const nextStage = lastMatch?.stage_number ? Math.min(lastMatch.stage_number + 1, 12) : 1
  await supabaseClient.from('clan_matches').insert([{ match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый', map_name: 'Низина', stage_number: nextStage, season_id: seasonId }])
  showToast('Добавлен (Этап ' + nextStage + ')', 'success'); loadMatchHistory()
}"""

if old_add in content:
    content = content.replace(old_add, new_add)
    print("✓ addMatchHistory: добавлена авто-нумерация этапов")
else:
    print("⚠️ addMatchHistory не найден в старом виде, пробуем regex...")
    # Пробуем найти и заменить через regex
    pattern = r"export async function addMatchHistory\(\) \{[^}]*\}"
    if re.search(pattern, content, re.DOTALL):
        content = re.sub(pattern, new_add, content, flags=re.DOTALL)
        print("✓ addMatchHistory заменён через regex")

with open(history_path, "w", encoding="utf-8") as f:
    f.write(content)

# ====== 3. ИСПРАВИТЬ HTML — убрать лишние обёртки ======
html_path = os.path.join(ROOT, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Проверяем что структура правильная
if 'class="horizontal-history"' in html and 'class="history-top-panel"' in html:
    print("✓ HTML структура истории корректна")
else:
    print("⚠️ HTML структура может быть неправильной")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: history sticky panel + stage numbering'")
print("  git push")