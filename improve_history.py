import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ОБНОВИТЬ history.ts — фильтры, поиск, иконки ======
history_path = os.path.join(ROOT, "src/modules/history.ts")

content = r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'
import { getTierData } from '../config/tiers'
import { showToast, escapeHtml } from '../utils/ui'
import { Chart } from 'chart.js'

let historyCache: any[] = []
let currentFilter = 'all'
let searchQuery = ''

export async function loadMatchHistory() {
  const timeline = document.getElementById('history-timeline'); if (!timeline) return
  timeline.innerHTML = '<div style="text-align:center;width:100%">Загрузка...</div>'

  let q = supabaseClient.from('clan_matches').select('*').order('stage_number', { ascending: true, nullsFirst: false }).order('match_date', { ascending: true })
  q = filterBySeason(q)
  const { data: matches } = await q

  historyCache = matches || []
  renderHistoryStats()
  renderHistoryCards()
}

function renderHistoryStats() {
  const matches = historyCache
  let wins = 0, losses = 0, draws = 0, totalRating = 1000, totalGears = 0

  matches.forEach(match => {
    const cScore = match.clan_score || 0, eScore = match.enemy_points || 0
    const currentTier = getTierData(totalRating)
    if (match.gears_earned !== null && match.gears_earned !== undefined) totalGears += match.gears_earned
    else {
      if (cScore > eScore) totalGears += currentTier.winGears
      else if (cScore < eScore && cScore >= eScore * 0.2) totalGears += currentTier.lossGears
    }
    if (cScore > eScore) { totalRating += 50; wins++ }
    else if (cScore < eScore) { totalRating -= 50; losses++ }
    else draws++
  })

  const finalTier = getTierData(totalRating)
  updateHistoryStats(totalRating, finalTier.name, totalGears, wins, losses, draws)
  renderHistoryChart(wins, losses, draws)
}

function renderHistoryCards() {
  const timeline = document.getElementById('history-timeline'); if (!timeline) return

  let matches = [...historyCache]
  if (currentFilter !== 'all') {
    matches = matches.filter(m => {
      const c = m.clan_score || 0, e = m.enemy_points || 0
      if (currentFilter === 'win') return c > e
      if (currentFilter === 'loss') return c < e
      if (currentFilter === 'draw') return c === e
      return true
    })
  }
  if (searchQuery) {
    const q = searchQuery.toLowerCase()
    matches = matches.filter(m =>
      (m.enemy_name || '').toLowerCase().includes(q) ||
      (m.map_name || '').toLowerCase().includes(q) ||
      String(m.stage_number || '').includes(q)
    )
  }

  const total = historyCache.length
  const shown = matches.length
  const counter = document.getElementById('history-counter')
  if (counter) counter.textContent = `Показано ${shown} из ${total}`

  if (!matches.length) {
    timeline.innerHTML = '<div style="text-align:center;width:100%;padding:40px;color:var(--text-muted)">Нет матчей по фильтру</div>'
    return
  }

  timeline.innerHTML = ''
  matches.forEach(match => {
    const dateStr = match.match_date ? new Date(match.match_date).toLocaleDateString('ru-RU') : 'Без даты'
    const cScore = match.clan_score || 0, eScore = match.enemy_points || 0
    const opponent = match.enemy_name || 'Неизвестный', mapName = match.map_name || '—'
    let scoreClass = '', winText = '', winIcon = '', gearsEarned = 0
    const tierAtMatch = getTierData(1000)
    if (cScore > eScore) { scoreClass = 'win'; winText = 'ПОБЕДА'; winIcon = '✅'; gearsEarned = tierAtMatch.winGears }
    else if (cScore < eScore) { scoreClass = 'loss'; winText = 'ПОРАЖЕНИЕ'; winIcon = '❌'; if (cScore >= eScore * 0.2) gearsEarned = tierAtMatch.lossGears }
    else { winText = 'НИЧЬЯ'; winIcon = '➖' }
    if (match.gears_earned !== null && match.gears_earned !== undefined) gearsEarned = match.gears_earned

    const editForm = `
      <div class="history-edit-form" style="display:none;margin-top:8px;padding-top:8px;border-top:1px dashed var(--border-color);flex-direction:column;gap:5px">
        <label style="font-size:0.7em;color:var(--text-muted);font-weight:bold">ДАТА</label>
        <input type="date" value="${match.match_date || ''}" onchange="window.updateMatchData(${match.id}, 'match_date', this.value)" style="background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:5px;border-radius:4px;font-size:0.8em">
        <label style="font-size:0.7em;color:var(--text-muted);font-weight:bold">ВРАГ</label>
        <input type="text" value="${escapeHtml(match.enemy_name || '')}" onchange="window.updateMatchData(${match.id}, 'enemy_name', this.value)" style="background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:5px;border-radius:4px;font-size:0.8em">
        <label style="font-size:0.7em;color:var(--text-muted);font-weight:bold">КАРТА</label>
        <input type="text" value="${escapeHtml(match.map_name || '')}" onchange="window.updateMatchData(${match.id}, 'map_name', this.value)" style="background:var(--input-bg);color:#ff9800;border:1px solid var(--border-color);padding:5px;border-radius:4px;font-size:0.8em;font-weight:bold">
        <label style="font-size:0.7em;color:var(--text-muted);font-weight:bold">СЧЁТ (МЫ : ВРАГ)</label>
        <div style="display:flex;gap:5px">
          <input type="number" min="0" value="${cScore}" onchange="window.updateMatchData(${match.id}, 'clan_score', this.value)" style="flex:1;background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:5px;border-radius:4px;font-size:0.8em">
          <input type="number" min="0" value="${eScore}" onchange="window.updateMatchData(${match.id}, 'enemy_points', this.value)" style="flex:1;background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:5px;border-radius:4px;font-size:0.8em">
        </div>
        <label style="font-size:0.7em;color:var(--text-muted);font-weight:bold">ГИЛЬЗЫ (ПУСТО=АВТО)</label>
        <input type="number" value="${match.gears_earned !== null ? match.gears_earned : ''}" onchange="window.updateMatchData(${match.id}, 'gears_earned', this.value)" placeholder="${gearsEarned}" style="background:var(--input-bg);color:#9cdcfe;border:1px solid var(--border-color);padding:5px;border-radius:4px;font-size:0.8em;font-weight:bold">
        <button class="btn btn-danger" style="padding:5px;font-size:0.75em;margin-top:5px" onclick="window.deleteMatch(${match.id})">🗑 Удалить</button>
      </div>`

    const editBtn = state.isAdmin ? `<button class="btn" style="padding:5px;font-size:0.75em;margin-top:8px;background:var(--accent-color);color:#000" onclick="this.nextElementSibling.style.display=this.nextElementSibling.style.display==='none'?'flex':'none'">✏️ Редактировать</button>${editForm}` : ''

    timeline.innerHTML += `
      <div class="history-card ${scoreClass}">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <div style="font-size:1.1em;color:var(--accent-color);font-weight:bold">Этап ${match.stage_number ?? '-'}</div>
          <div style="font-size:1.3em">${winIcon}</div>
        </div>
        <div style="font-size:0.85em;color:#9cdcfe">🗺️ ${escapeHtml(mapName)}</div>
        <div style="font-size:0.8em;color:var(--text-muted)">${dateStr}</div>
        <div style="font-size:0.95em;font-weight:bold;margin-top:5px">vs ${escapeHtml(opponent)}</div>
        <div style="font-size:1.6em;font-weight:bold;font-family:'Courier New',monospace" class="${scoreClass === 'win' ? 'score-win' : scoreClass === 'loss' ? 'score-loss' : ''}">${cScore} : ${eScore}</div>
        <div style="font-size:0.9em;color:${scoreClass === 'win' ? 'var(--success-color)' : scoreClass === 'loss' ? 'var(--danger-color)' : 'var(--text-muted)'};font-weight:bold">${winText}</div>
        ${gearsEarned > 0 ? `<div style="font-size:0.85em;color:#9cdcfe;font-weight:bold">+${gearsEarned} гильз</div>` : ''}
        ${editBtn}
      </div>`
  })

  // Автопрокрутка к концу
  setTimeout(() => { timeline.scrollLeft = timeline.scrollWidth }, 100)
}

export function setHistoryFilter(filter: string) {
  currentFilter = filter
  document.querySelectorAll('.history-filter-btn').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.filter === filter)
  })
  renderHistoryCards()
}

export function searchHistory(query: string) {
  searchQuery = query
  renderHistoryCards()
}

export function scrollToLastMatch() {
  const timeline = document.getElementById('history-timeline')
  if (timeline) timeline.scrollLeft = timeline.scrollWidth
}

export function scrollToFirstMatch() {
  const timeline = document.getElementById('history-timeline')
  if (timeline) timeline.scrollLeft = 0
}

function updateHistoryStats(rating: number, tierName: string, gears: number, wins: number, losses: number, draws: number) {
  const setTxt = (id: string, val: any) => { const el = document.getElementById(id); if (el) el.innerText = val }
  setTxt('hr-rating', rating); setTxt('hr-tier', tierName); setTxt('hr-gears', gears)
  const total = wins + losses + draws
  setTxt('hr-wins', wins); setTxt('hr-losses', losses); setTxt('hr-draws', draws); setTxt('hr-total', total)
  setTxt('hr-wins-pct', `(${total > 0 ? Math.round(wins / total * 100) : 0}%)`)
  setTxt('hr-losses-pct', `(${total > 0 ? Math.round(losses / total * 100) : 0}%)`)
  setTxt('hr-draws-pct', `(${total > 0 ? Math.round(draws / total * 100) : 0}%)`)
}

export async function addMatchHistory() {
  const date = prompt('Дата (ГГГГ-ММ-ДД):', new Date().toISOString().split('T')[0])
  if (!date) return
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId
  const { data: lastMatch } = await supabaseClient.from('clan_matches').select('stage_number').order('stage_number', { ascending: false }).limit(1).maybeSingle()
  const nextStage = lastMatch?.stage_number ? Math.min(lastMatch.stage_number + 1, 12) : 1
  const { error } = await supabaseClient.from('clan_matches').insert([{
    match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый',
    map_name: 'Низина', stage_number: nextStage, season_id: seasonId
  }])
  if (error) { showToast('Ошибка: ' + error.message, 'error'); return }
  showToast('Добавлен (Этап ' + nextStage + ')', 'success')
  loadMatchHistory()
}

export async function updateMatchData(id: number, field: string, value: string) {
  if (!state.isAdmin) return
  const allowed = ['match_date', 'enemy_name', 'map_name', 'clan_score', 'enemy_points', 'gears_earned']
  if (!allowed.includes(field)) { showToast('Это поле нельзя редактировать', 'error'); return }
  let val: any = value
  if (['clan_score', 'enemy_points', 'gears_earned'].includes(field)) {
    val = value === '' ? null : Number(value)
    if (field !== 'gears_earned' && (!Number.isInteger(val) || val < 0)) { showToast('Счёт должен быть целым числом >= 0', 'error'); loadMatchHistory(); return }
    if (field === 'gears_earned' && val !== null && (!Number.isInteger(val) || val < 0)) { showToast('Гильзы должны быть целым числом >= 0', 'error'); loadMatchHistory(); return }
  } else if (field === 'enemy_name' || field === 'map_name') val = String(value || '').trim()
  const { error } = await supabaseClient.from('clan_matches').update({ [field]: val }).eq('id', id)
  if (error) { showToast('Не удалось сохранить: ' + error.message, 'error'); return }
  showToast('Сохранено', 'success'); await loadMatchHistory()
}

export async function deleteMatch(id: number) {
  if (!state.isAdmin || !confirm('Удалить?')) return
  await supabaseClient.from('clan_matches').delete().eq('id', id); loadMatchHistory()
}

function renderHistoryChart(wins: number, losses: number, draws = 0) {
  const canvas = document.getElementById('matchHistoryChart') as HTMLCanvasElement; if (!canvas) return
  if (state.myChart) state.myChart.destroy()
  const hasData = wins > 0 || losses > 0 || draws > 0
  state.myChart = new Chart(canvas, {
    type: 'doughnut',
    data: {
      labels: ['Поб', 'Пор', 'Нич'],
      datasets: [{
        data: hasData ? [wins, losses, draws] : [1, 0, 0],
        backgroundColor: hasData ? ['#4caf50', '#e53935', '#ff9800'] : ['#2a3a2a', '#2a3a2a', '#2a3a2a'],
        borderColor: '#0d0f0d', borderWidth: 2,
      }],
    },
    options: {
      responsive: true, maintainAspectRatio: false, cutout: '70%',
      plugins: { legend: { display: false }, tooltip: { enabled: hasData } },
    },
  })
}
'''

with open(history_path, "w", encoding="utf-8") as f:
    f.write(content)
print("✓ history.ts обновлён: фильтры, поиск, иконки")

# ====== 2. ОБНОВИТЬ main.ts — экспортировать новые функции ======
main_path = os.path.join(ROOT, "src/main.ts")
with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

if 'setHistoryFilter' not in main:
    main = main.replace(
        "loadMatchHistory: history.loadMatchHistory, addMatchHistory: history.addMatchHistory,",
        "loadMatchHistory: history.loadMatchHistory, addMatchHistory: history.addMatchHistory,\n  setHistoryFilter: history.setHistoryFilter, searchHistory: history.searchHistory,\n  scrollToLastMatch: history.scrollToLastMatch, scrollToFirstMatch: history.scrollToFirstMatch,"
    )
    with open(main_path, "w", encoding="utf-8") as f:
        f.write(main)
    print("✓ main.ts: экспортированы функции фильтров")

# ====== 3. ОБНОВИТЬ HTML — добавить панель фильтров ======
html_path = os.path.join(ROOT, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

filter_panel = '''<div class="history-controls">
            <div class="history-filters">
              <button class="history-filter-btn active" data-filter="all" onclick="setHistoryFilter('all')">Все</button>
              <button class="history-filter-btn" data-filter="win" onclick="setHistoryFilter('win')">✅ Победы</button>
              <button class="history-filter-btn" data-filter="loss" onclick="setHistoryFilter('loss')">❌ Поражения</button>
              <button class="history-filter-btn" data-filter="draw" onclick="setHistoryFilter('draw')">➖ Ничьи</button>
            </div>
            <input type="text" id="history-search" placeholder="🔍 Поиск по врагу/карте..." oninput="searchHistory(this.value)" class="search-input" style="flex:1;max-width:300px;margin:0">
            <div style="display:flex;gap:5px;align-items:center">
              <span id="history-counter" style="color:var(--text-muted);font-size:0.85em;white-space:nowrap">Показано 0 из 0</span>
              <button class="btn btn-sm" onclick="scrollToFirstMatch()" title="К началу">⏮</button>
              <button class="btn btn-sm" onclick="scrollToLastMatch()" title="К последнему">⏭</button>
            </div>
          </div>'''

# Вставляем перед horizontal-history
if 'class="history-controls"' not in html:
    html = html.replace(
        '<div class="horizontal-history" id="history-timeline"></div>',
        filter_panel + '\n          <div class="horizontal-history" id="history-timeline"></div>'
    )
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ HTML: добавлена панель фильтров")

# ====== 4. ОБНОВИТЬ CSS ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

new_css = """

/* ===== ИСТОРИЯ: ПАНЕЛЬ УПРАВЛЕНИЯ ===== */
.history-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  flex-wrap: wrap;
  padding: 12px 15px;
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  border-radius: var(--radius);
  margin-bottom: 15px;
  flex-shrink: 0;
}

.history-filters {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.history-filter-btn {
  padding: 6px 14px;
  background: var(--input-bg);
  color: var(--text-color);
  border: 1px solid var(--border-color);
  border-radius: 20px;
  cursor: pointer;
  font-size: 0.85em;
  font-weight: bold;
  transition: 0.2s;
  font-family: 'Courier New', monospace;
}

.history-filter-btn:hover {
  border-color: var(--accent-color);
  color: var(--accent-color);
}

.history-filter-btn.active {
  background: var(--accent-color);
  color: #000;
  border-color: var(--accent-color);
}

.history-filter-btn[data-filter="win"].active {
  background: var(--success-color);
  border-color: var(--success-color);
}

.history-filter-btn[data-filter="loss"].active {
  background: var(--danger-color);
  border-color: var(--danger-color);
  color: #fff;
}

.history-filter-btn[data-filter="draw"].active {
  background: var(--accent-color);
  border-color: var(--accent-color);
}

.btn-sm {
  padding: 6px 10px;
  font-size: 0.85em;
  background: var(--card-bg);
  color: var(--text-color);
  border: 1px solid var(--border-color);
  border-radius: var(--radius);
  cursor: pointer;
  transition: 0.2s;
}

.btn-sm:hover {
  border-color: var(--accent-color);
  color: var(--accent-color);
}

/* Уменьшаем высоту панели чтобы матчи влезли */
.history-top-panel {
  padding: 10px 0 !important;
}

.history-stats-row {
  margin-bottom: 10px !important;
}

.history-stat-card {
  padding: 10px 15px !important;
}

.history-stat-card strong {
  font-size: 1.8em !important;
}

.history-winrate-section {
  margin-bottom: 5px !important;
  gap: 20px !important;
}

#tab-history {
  height: calc(100vh - 140px) !important;
}
"""

css += new_css
with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)
print("✓ CSS: стили фильтров и компактная панель")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'feat: history filters, search, icons'")
print("  git push")