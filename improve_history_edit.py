import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ПЕРЕПИСАТЬ history.ts — модальное окно редактирования ======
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

    const editBtn = state.isAdmin ? `<button class="btn" style="padding:5px;font-size:0.75em;margin-top:8px;background:var(--accent-color);color:#000" onclick="window.openMatchEdit(${match.id})">✏️ Редактировать</button>` : ''

    timeline.innerHTML += `
      <div class="history-card ${scoreClass}" onclick="window.openMatchEdit(${match.id})" style="cursor:pointer">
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

  setTimeout(() => { timeline.scrollLeft = timeline.scrollWidth }, 100)
}

export function openMatchEdit(id: number) {
  if (!state.isAdmin) return
  const match = historyCache.find(m => m.id === id)
  if (!match) return

  const modal = document.getElementById('match-edit-modal')
  if (!modal) return

  // Заполняем форму
  document.getElementById('edit-match-id').setAttribute('value', String(match.id))
  document.getElementById('edit-match-date').setAttribute('value', match.match_date || '')
  document.getElementById('edit-match-stage').setAttribute('value', String(match.stage_number ?? ''))
  document.getElementById('edit-match-enemy').setAttribute('value', match.enemy_name || '')
  document.getElementById('edit-match-map').setAttribute('value', match.map_name || '')
  document.getElementById('edit-match-clan-score').setAttribute('value', String(match.clan_score || 0))
  document.getElementById('edit-match-enemy-score').setAttribute('value', String(match.enemy_points || 0))
  document.getElementById('edit-match-gears').setAttribute('value', match.gears_earned !== null ? String(match.gears_earned) : '')

  modal.style.display = 'flex'
}

export function closeMatchEdit() {
  const modal = document.getElementById('match-edit-modal')
  if (modal) modal.style.display = 'none'
}

export async function saveMatchEdit() {
  if (!state.isAdmin) return
  const id = Number(document.getElementById('edit-match-id').getAttribute('value'))
  if (!id) { showToast('ID матча не найден', 'error'); return }

  const date = document.getElementById('edit-match-date').getAttribute('value') || ''
  const stage = document.getElementById('edit-match-stage').getAttribute('value')
  const enemy = document.getElementById('edit-match-enemy').getAttribute('value') || ''
  const map = document.getElementById('edit-match-map').getAttribute('value') || ''
  const clanScore = document.getElementById('edit-match-clan-score').getAttribute('value')
  const enemyScore = document.getElementById('edit-match-enemy-score').getAttribute('value')
  const gears = document.getElementById('edit-match-gears').getAttribute('value')

  const update: any = {
    match_date: date,
    enemy_name: enemy,
    map_name: map,
    clan_score: clanScore === '' ? 0 : Number(clanScore),
    enemy_points: enemyScore === '' ? 0 : Number(enemyScore),
  }

  if (stage !== '') update.stage_number = Number(stage)
  if (gears !== '') update.gears_earned = Number(gears)
  else update.gears_earned = null

  const { error } = await supabaseClient.from('clan_matches').update(update).eq('id', id)
  if (error) { showToast('Ошибка: ' + error.message, 'error'); return }

  showToast('Сохранено', 'success')
  closeMatchEdit()
  loadMatchHistory()
}

export async function deleteMatchFromModal() {
  if (!state.isAdmin) return
  const id = Number(document.getElementById('edit-match-id').getAttribute('value'))
  if (!id) return
  if (!confirm('Удалить этот матч?')) return

  const { error } = await supabaseClient.from('clan_matches').delete().eq('id', id)
  if (error) { showToast('Ошибка: ' + error.message, 'error'); return }

  showToast('Удалено', 'success')
  closeMatchEdit()
  loadMatchHistory()
}

export function setHistoryFilter(filter: string) {
  currentFilter = filter
  document.querySelectorAll('.history-filter-btn').forEach(btn => {
    (btn as HTMLElement).classList.toggle('active', (btn as HTMLElement).dataset.filter === filter)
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
print("✓ history.ts: модальное окно редактирования")

# ====== 2. ОБНОВИТЬ main.ts ======
main_path = os.path.join(ROOT, "src/main.ts")
with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

if 'openMatchEdit' not in main:
    main = main.replace(
        "setHistoryFilter: history.setHistoryFilter, searchHistory: history.searchHistory,",
        "setHistoryFilter: history.setHistoryFilter, searchHistory: history.searchHistory,\n  openMatchEdit: history.openMatchEdit, closeMatchEdit: history.closeMatchEdit,\n  saveMatchEdit: history.saveMatchEdit, deleteMatchFromModal: history.deleteMatchFromModal,"
    )
    with open(main_path, "w", encoding="utf-8") as f:
        f.write(main)
    print("✓ main.ts: экспортированы функции модального окна")

# ====== 3. ДОБАВИТЬ МОДАЛЬНОЕ ОКНО В index.html ======
html_path = os.path.join(ROOT, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

match_edit_modal = '''
  <div id="match-edit-modal" class="modal-overlay" style="display:none">
    <div class="modal-content" style="max-width:500px">
      <h3 style="text-align:center;color:var(--accent-color);margin-top:0;text-transform:uppercase">Редактировать матч</h3>
      <input type="hidden" id="edit-match-id" value="">
      <div class="form-group"><label>Дата</label><input type="date" id="edit-match-date" value=""></div>
      <div class="form-group"><label>Этап</label><input type="number" id="edit-match-stage" value="" min="1" max="12"></div>
      <div class="form-group"><label>Вражеский клан</label><input type="text" id="edit-match-enemy" value="" placeholder="Название врага"></div>
      <div class="form-group"><label>Карта</label><input type="text" id="edit-match-map" value="" placeholder="Название карты"></div>
      <div class="form-grid-2">
        <div class="form-group"><label>Наш счёт</label><input type="number" id="edit-match-clan-score" value="" min="0"></div>
        <div class="form-group"><label>Счёт врага</label><input type="number" id="edit-match-enemy-score" value="" min="0"></div>
      </div>
      <div class="form-group"><label>Гильзы (пусто = авто)</label><input type="number" id="edit-match-gears" value="" min="0" placeholder="Авто"></div>
      <div style="display:flex;gap:10px;margin-top:20px">
        <button class="btn" style="flex:1;background:var(--accent-color);color:#000" onclick="saveMatchEdit()">💾 Сохранить</button>
        <button class="btn btn-danger" style="flex:1" onclick="deleteMatchFromModal()">🗑 Удалить</button>
        <button class="btn" style="flex:1;background:var(--card-bg)" onclick="closeMatchEdit()">Отмена</button>
      </div>
    </div>
  </div>
'''

if 'match-edit-modal' not in html:
    # Вставляем перед закрывающим </body>
    html = html.replace('</body>', match_edit_modal + '\n</body>')
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ index.html: добавлено модальное окно")

# ====== 4. ОБНОВИТЬ CSS ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

if 'match-edit-modal' not in css:
    css += """

/* ===== МОДАЛЬНОЕ ОКНО РЕДАКТИРОВАНИЯ МАТЧА ===== */
#match-edit-modal .modal-content {
  max-width: 500px;
  width: 90%;
  max-height: 90vh;
  overflow-y: auto;
}

#match-edit-modal .form-group {
  margin-bottom: 15px;
}

#match-edit-modal .form-grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
}
"""
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("✓ CSS: стили модального окна")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'feat: history modal edit'")
print("  git push")