import os
import re

ROOT = r"C:\clan-site-v3"

# ====== 1. ПЕРЕПИСАТЬ history.ts — компактные карточки ======
history_path = os.path.join(ROOT, "src/modules/history.ts")

content = r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'
import { getTierData } from '../config/tiers'
import { showToast, escapeHtml } from '../utils/ui'
import { Chart } from 'chart.js'

export async function loadMatchHistory() {
  const timeline = document.getElementById('history-timeline'); if (!timeline) return
  timeline.innerHTML = '<div style="text-align:center;width:100%">Загрузка...</div>'

  let q = supabaseClient.from('clan_matches').select('*').order('stage_number', { ascending: true, nullsFirst: false }).order('match_date', { ascending: true })
  q = filterBySeason(q)
  const { data: matches } = await q

  let wins = 0, losses = 0, draws = 0, totalRating = 1000, totalGears = 0
  if (!matches?.length) {
    timeline.innerHTML = '<div style="text-align:center;width:100%">Нет матчей</div>'
    renderHistoryChart(0, 0, 0); updateHistoryStats(1000, 'E', 0, 0, 0, 0); return
  }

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

  timeline.innerHTML = ''
  const ordered = [...matches].sort((a, b) => {
    const sA = Number.isFinite(Number(a.stage_number)) && a.stage_number !== null ? Number(a.stage_number) : Number.MAX_SAFE_INTEGER
    const sB = Number.isFinite(Number(b.stage_number)) && b.stage_number !== null ? Number(b.stage_number) : Number.MAX_SAFE_INTEGER
    if (sA !== sB) return sA - sB
    return String(a.match_date || '').localeCompare(String(b.match_date || ''))
  })

  ordered.forEach(match => {
    const dateStr = match.match_date ? new Date(match.match_date).toLocaleDateString('ru-RU') : 'Без даты'
    const cScore = match.clan_score || 0, eScore = match.enemy_points || 0
    const opponent = match.enemy_name || 'Неизвестный', mapName = match.map_name || '—'
    let scoreClass = '', winText = '', gearsEarned = 0
    const tierAtMatch = getTierData(totalRating)
    if (cScore > eScore) { scoreClass = 'win'; winText = 'ПОБЕДА'; gearsEarned = tierAtMatch.winGears }
    else if (cScore < eScore) { scoreClass = 'loss'; winText = 'ПОРАЖЕНИЕ'; if (cScore >= eScore * 0.2) gearsEarned = tierAtMatch.lossGears }
    else winText = 'НИЧЬЯ'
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
        <div style="font-size:1.1em;color:var(--accent-color);font-weight:bold">Этап ${match.stage_number ?? '-'}</div>
        <div style="font-size:0.85em;color:#9cdcfe">🗺️ ${escapeHtml(mapName)}</div>
        <div style="font-size:0.8em;color:var(--text-muted)">${dateStr}</div>
        <div style="font-size:0.95em;font-weight:bold;margin-top:5px">vs ${escapeHtml(opponent)}</div>
        <div style="font-size:1.6em;font-weight:bold;font-family:'Courier New',monospace" class="${scoreClass === 'win' ? 'score-win' : scoreClass === 'loss' ? 'score-loss' : ''}">${cScore} : ${eScore}</div>
        <div style="font-size:0.9em;color:${scoreClass === 'win' ? 'var(--success-color)' : scoreClass === 'loss' ? 'var(--danger-color)' : 'var(--text-muted)'};font-weight:bold">${winText}</div>
        ${gearsEarned > 0 ? `<div style="font-size:0.85em;color:#9cdcfe;font-weight:bold">+${gearsEarned} гильз</div>` : ''}
        ${editBtn}
      </div>`
  })
  renderHistoryChart(wins, losses, draws)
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
print("✓ history.ts переписан: компактные карточки")

# ====== 2. ОБНОВИТЬ CSS ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Удаляем старый блок истории
css = re.sub(r'/\* ===== ИСТОРИЯ.*?\*/.*?\.history-card\.loss\s*\{[^}]*border-width:\s*2px;\s*\}', '', css, flags=re.DOTALL)

new_history_css = """

/* ===== ИСТОРИЯ: ФИКСИРОВАННАЯ ПАНЕЛЬ + ПРОКРУТКА ===== */
#tab-history {
  display: none !important;
  flex-direction: column;
  height: calc(100vh - 160px);
  overflow: hidden;
}

#tab-history.active {
  display: flex !important;
}

.history-top-panel {
  flex-shrink: 0;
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
  flex: 1;
  display: flex;
  flex-direction: row;
  flex-wrap: nowrap;
  gap: 15px;
  overflow-x: auto;
  overflow-y: auto;
  padding: 15px 5px;
  align-items: flex-start;
}

.horizontal-history::-webkit-scrollbar {
  height: 8px;
  width: 8px;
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
  min-width: 240px;
  max-width: 240px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  gap: 5px;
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
print("✓ CSS истории обновлён")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: compact history cards with edit toggle'")
print("  git push")