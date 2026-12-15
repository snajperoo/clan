import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. УБРАТЬ СОРТИРОВКУ В ТОПОВ (index.html) ======
html_path = os.path.join(ROOT, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Заменяем кликабельные заголовки на обычные
html = re.sub(r'<th onclick="sortTops\([^\)]*\)"[^>]*>', '<th>', html)
print("✓ Сортировка убрана из заголовков топов")

# ====== 2. ПЕРЕИМЕНОВАТЬ ТРЕНЕР -> ДЕУЛЯНТ ======
# index.html
html = html.replace('📝 Заметки тренера', '📝 Заметки деулянта')
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)
print("✓ index.html: 'Заметки тренера' -> 'Заметки деулянта'")

# profile.ts
profile_path = os.path.join(ROOT, "src/modules/profile.ts")
with open(profile_path, "r", encoding="utf-8") as f:
    prof = f.read()

# Меняем только отображаемые строки, ключ 'coach' в БД оставляем
prof = prof.replace('Заметки тренера', 'Заметки деулянта')
prof = prof.replace('тренера', 'деулянта')
prof = prof.replace('Тренера', 'Деулянта')
prof = prof.replace('тренер', 'деулянт')
prof = prof.replace('Тренер', 'Деулянт')
with open(profile_path, "w", encoding="utf-8") as f:
    f.write(prof)
print("✓ profile.ts: 'тренер' -> 'деулянт' (ключ coach не тронут)")

# ====== 3. ТОПЫ ТОЛЬКО ИЗ СКРИНШОТОВ (profile.ts) ======
# Находим функцию renderTops и переписываем источник данных на агрегат из таблицы распознавания
# ВАЖНО: если твоя таблица скриншотов называется иначе — поменяй STATS_TABLE ниже

new_render = '''// ===== ТОПЫ: данные только из загруженных скриншотов =====
const STATS_TABLE = 'player_match_stats'   // <-- таблица куда пишется распознавание
const COL_KILLS = 'kills'
const COL_DEATHS = 'deaths'
const COL_ASSISTS = 'assists'
const COL_POINTS = 'points'

let topsCache: any[] = []

export async function loadTopsFromScreenshots() {
  const { data, error } = await supabaseClient
    .from(STATS_TABLE)
    .select('*')
  if (error) {
    console.error('Tops load error:', error)
    topsCache = []
    return
  }
  // Агрегируем по игроку
  const agg: Record<number, { kills: number; deaths: number; assists: number; points: number }> = {}
  ;(data || []).forEach(row => {
    const pid = row.player_id
    if (pid === null || pid === undefined) return
    if (!agg[pid]) agg[pid] = { kills: 0, deaths: 0, assists: 0, points: 0 }
    agg[pid].kills += Number(row[COL_KILLS] || 0)
    agg[pid].deaths += Number(row[COL_DEATHS] || 0)
    agg[pid].assists += Number(row[COL_ASSISTS] || 0)
    agg[pid].points += Number(row[COL_POINTS] || 0)
  })

  topsCache = Object.keys(agg).map(pid => {
    const a = agg[Number(pid)]
    const player = state.allPlayers.find(p => p.id === Number(pid))
    const kd = a.deaths > 0 ? a.kills / a.deaths : a.kills
    const kda = a.deaths > 0 ? (a.kills + a.assists) / a.deaths : (a.kills + a.assists)
    return {
      id: Number(pid),
      nickname: player?.nickname || ('Игрок #' + pid),
      kd: Math.round(kd * 100) / 100,
      kda: Math.round(kda * 100) / 100,
      points: a.points,
    }
  }).sort((x, y) => y.points - x.points || y.kd - x.kd)
}

export function renderTops() {
  const tbody = document.getElementById('players-table-body')
  const tableWrap = document.getElementById('table-tops')
  const loading = document.getElementById('loading-tops')
  if (!tbody) return

  if (loading) loading.style.display = 'none'
  if (tableWrap) tableWrap.style.display = 'block'

  if (!topsCache.length) {
    tbody.innerHTML = '<tr><td colspan="5" style="text-align:center;color:var(--text-muted);padding:30px">Нет данных из скриншотов</td></tr>'
    return
  }

  tbody.innerHTML = topsCache.map((p, i) => `
    <tr class="top-row" onclick="window.goToPlayerProfile(${p.id})">
      <td class="rank-cell">#${i + 1}</td>
      <td class="nick-cell">${escapeHtml(p.nickname)}</td>
      <td class="${p.kd >= 1 ? 'kd-good' : 'kd-bad'}">${p.kd}</td>
      <td class="${p.kda >= 1 ? 'kd-good' : 'kd-bad'}">${p.kda}</td>
      <td class="points-cell">${p.points}</td>
    </tr>`).join('')
}

export function sortTops(_field: string) { /* сортировка отключена */ }
'''

# Заменяем существующую renderTops и sortTops
# Удаляем старую renderTops
prof2 = prof
prof2 = re.sub(r'export function renderTops\(\)\s*\{.*?\n\}', '', prof2, flags=re.DOTALL)
prof2 = re.sub(r'export function sortTops\([^)]*\)\s*\{.*?\n\}', '', prof2, flags=re.DOTALL)
# Добавляем новую в конец
prof2 += '\n' + new_render

with open(profile_path, "w", encoding="utf-8") as f:
    f.write(prof2)
print("✓ profile.ts: renderTops теперь берёт данные из скриншотов")

# ====== 4. main.ts — загружать топы из скриншотов при открытии ======
main_path = os.path.join(ROOT, "src/main.ts")
with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

# При открытии топа — сначала загрузить агрегат из скриншотов, потом отрисовать
main = main.replace(
    "if (tabName === 'tab-tops') profile.renderTops();",
    "if (tabName === 'tab-tops') { profile.loadTopsFromScreenshots().then(() => profile.renderTops()); }"
)
# Также в loadAllData после загрузки игроков — обновить топы
if 'loadTopsFromScreenshots' not in main:
    main = main.replace(
        ";(await import('./profile')).renderTops()",
        ";(await import('./profile')).loadTopsFromScreenshots().then(() => (await import('./profile')).renderTops())"
    )
with open(main_path, "w", encoding="utf-8") as f:
    f.write(main)
print("✓ main.ts: топы загружаются из скриншотов")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'feat: tops from screenshots, no sort, deulant'")
print("  git push")