import { supabaseClient } from '../lib/supabase'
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
  let currentCalcRating = 1000

  ordered.forEach(match => {
    const dateStr = match.match_date ? new Date(match.match_date).toLocaleDateString('ru-RU') : 'Дата не указана'
    const cScore = match.clan_score || 0, eScore = match.enemy_points || 0
    const opponent = match.enemy_name || 'Неизвестный враг', mapName = match.map_name || 'Не указана'
    let scoreClass = '', winText = '', gearsEarned = 0
    const tierAtMatch = getTierData(currentCalcRating)
    if (cScore > eScore) { scoreClass = 'win'; winText = 'ПОБЕДА'; gearsEarned = tierAtMatch.winGears; currentCalcRating += 50 }
    else if (cScore < eScore) { scoreClass = 'loss'; winText = 'ПОРАЖЕНИЕ'; if (cScore >= eScore * 0.2) gearsEarned = tierAtMatch.lossGears; currentCalcRating -= 50 }
    else winText = 'НИЧЬЯ'
    if (match.gears_earned !== null && match.gears_earned !== undefined) gearsEarned = match.gears_earned

    const adminEdit = state.isAdmin ? `
      <div style="margin-top:10px;padding-top:10px;border-top:1px dashed var(--border-color);display:flex;flex-direction:column;gap:7px">
        <label style="font-size:0.72em;color:var(--text-muted);font-weight:bold">ДАТА МАТЧА</label>
        <input type="date" value="${match.match_date || ''}" onchange="window.updateMatchData(${match.id}, 'match_date', this.value)" style="background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:6px;border-radius:4px;font-size:0.85em">
        <label style="font-size:0.72em;color:var(--text-muted);font-weight:bold">НАЗВАНИЕ ВРАЖЕСКОГО КЛАНА</label>
        <input type="text" value="${escapeHtml(match.enemy_name || '')}" onchange="window.updateMatchData(${match.id}, 'enemy_name', this.value)" placeholder="Например: Enemy Clan" style="background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:7px;border-radius:4px;font-size:0.85em">
        <label style="font-size:0.72em;color:var(--text-muted);font-weight:bold">КАРТА</label>
        <input type="text" value="${escapeHtml(match.map_name || '')}" onchange="window.updateMatchData(${match.id}, 'map_name', this.value)" placeholder="Введите название карты" style="background:var(--input-bg);color:#ff9800;border:1px solid var(--border-color);padding:7px;border-radius:4px;font-size:0.85em;font-weight:bold">
        <label style="font-size:0.72em;color:var(--text-muted);font-weight:bold">СЧЁТ МАТЧА</label>
        <div style="display:flex;gap:5px">
          <input type="number" min="0" step="1" value="${cScore}" onchange="window.updateMatchData(${match.id}, 'clan_score', this.value)" placeholder="STALZONE" style="min-width:0;flex:1;background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:6px;border-radius:4px;font-size:0.85em">
          <input type="number" min="0" step="1" value="${eScore}" onchange="window.updateMatchData(${match.id}, 'enemy_points', this.value)" placeholder="Враг" style="min-width:0;flex:1;background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);padding:6px;border-radius:4px;font-size:0.85em">
        </div>
        <label style="font-size:0.72em;color:var(--text-muted);font-weight:bold">ГИЛЬЗЫ (ПУСТО = АВТО)</label>
        <input type="number" value="${match.gears_earned !== null ? match.gears_earned : ''}" onchange="window.updateMatchData(${match.id}, 'gears_earned', this.value)" placeholder="Авто: ${gearsEarned}" style="background:var(--input-bg);color:#9cdcfe;border:1px solid var(--border-color);padding:7px;border-radius:4px;font-size:0.85em;font-weight:bold">
        <button class="btn btn-danger" style="padding:5px;font-size:0.75em" onclick="window.deleteMatch(${match.id})">Удалить матч</button>
      </div>` : ''

    timeline.innerHTML += `
      <div class="history-card ${scoreClass}">
        <div style="font-size:0.9em;color:var(--accent-color);font-weight:bold">Этап ${match.stage_number ?? '-'}</div>
        <div style="font-size:0.85em;color:#9cdcfe">🗺️ ${escapeHtml(mapName)}</div>
        <div style="font-size:0.8em;color:var(--text-muted)">${dateStr}</div>
        <div style="font-size:0.95em;font-weight:bold;margin-top:5px">vs ${escapeHtml(opponent)}</div>
        <div style="font-size:1.4em;font-weight:bold;font-family:'Courier New',monospace" class="${scoreClass === 'win' ? 'score-win' : scoreClass === 'loss' ? 'score-loss' : ''}">${cScore} : ${eScore}</div>
        <div style="font-size:0.85em;color:var(--text-muted)">${winText}</div>
        ${gearsEarned > 0 ? `<div style="font-size:0.85em;color:#9cdcfe;font-weight:bold">+${gearsEarned} гильз</div>` : ''}
        ${adminEdit}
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
  const date = prompt('Дата (ГГГГ-ММ-ДД):', new Date().toISOString().split('T')[0]); if (!date) return
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId
  // Получаем последний stage_number и увеличиваем на 1 (макс 12)
  const { data: lastMatch } = await supabaseClient.from('clan_matches').select('stage_number').order('stage_number', { ascending: false }).limit(1).maybeSingle()
  const nextStage = lastMatch?.stage_number ? Math.min(lastMatch.stage_number + 1, 12) : 1
  await supabaseClient.from('clan_matches').insert([{ match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый', map_name: 'Низина', stage_number: nextStage, season_id: seasonId }])
  showToast('Добавлен (Этап ' + nextStage + ')', 'success'); loadMatchHistory()
} = await supabaseClient.from('clan_matches').select('stage_number').order('stage_number', { ascending: false }).limit(1).single();
  const nextStage = lastMatch?.stage_number ? Math.min(lastMatch.stage_number + 1, 12) : 1;
  await supabaseClient.from('clan_matches').insert([{ match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый', map_name: 'Низина', stage_number: nextStage, season_id: seasonId }])
  showToast('Добавлен', 'success'); loadMatchHistory()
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
  showToast('Изменения сохранены', 'success'); await loadMatchHistory()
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
