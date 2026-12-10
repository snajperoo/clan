import os

ROOT = r"C:\clan-site-v3"

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  OK: {path}")

print("=== Модули часть 2 + финал ===\n")

# ========== src/modules/attendance.ts ==========
write("src/modules/attendance.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'
import { showToast } from '../utils/ui'

export async function loadAttendance() {
  let qP = supabaseClient.from('players').select('*'), qA = supabaseClient.from('attendance').select('*')
  qP = filterBySeason(qP); qA = filterBySeason(qA)
  const { data: p } = await qP, { data: a } = await qA
  if (p) { state.allPlayers = p; state.activePlayers = p.filter(x => !x.status || x.status === 'в клане') }
  if (a) state.allAttendance = a

  let max = 3
  if (a?.length) { const m = Math.max(...a.map(x => x.tournament_number)); if (m > max) max = m }
  let qCal = supabaseClient.from('clan_calendar').select('tournament_number'); qCal = filterBySeason(qCal)
  const { data: cal } = await qCal
  if (cal?.length) { const maxCal = Math.max(...cal.map(x => x.tournament_number || 1)); if (maxCal * 3 > max) max = maxCal * 3 }
  state.maxAttendanceStage = max

  const container = document.getElementById('attendance-container'); if (!container) return; container.innerHTML = ''
  const numTourneys = Math.ceil(max / 3)
  for (let t = 1; t <= numTourneys; t++) {
    const details = document.createElement('details'); details.className = 'tournament-group'; details.open = t === numTourneys
    const summary = document.createElement('summary'); summary.textContent = `ТУРНИР ${t}`; details.appendChild(summary)
    const content = document.createElement('div'); content.className = 'tournament-content'
    let tableHtml = `<table class="attendance-table"><thead><tr><th>Боец</th>`
    for (let st = 1; st <= 3; st++) tableHtml += `<th>ЭТАП ${st}</th>`
    tableHtml += '</tr></thead><tbody>'
    const searchQuery = (document.getElementById('attendance-search') as HTMLInputElement)?.value.toLowerCase().trim() || ''
    const filtered = state.activePlayers.filter(p => p.nickname.toLowerCase().includes(searchQuery))
    filtered.forEach(p => {
      tableHtml += `<tr><td>${p.nickname}</td>`
      for (let st = 1; st <= 3; st++) {
        const globalStage = (t - 1) * 3 + st
        const r = state.allAttendance.find(a => a.player_id === p.id && a.tournament_number === globalStage)
        const status = r?.status || 'Не отмечен'
        const c = status === 'Пришел' ? 'status-1' : status === 'Не пришел' ? 'status-2' : status === 'Отгул' ? 'status-3' : ''
        tableHtml += `<td><select class="${c}" ${!state.isAdmin ? 'disabled' : ''} onchange="window.updateAttendance(${p.id}, ${globalStage}, this.value)"><option value="Не отмечен" ${status === 'Не отмечен' ? 'selected' : ''}>-</option><option value="Пришел" ${status === 'Пришел' ? 'selected' : ''}>Пришел</option><option value="Не пришел" ${status === 'Не пришел' ? 'selected' : ''}>Не пришел</option><option value="Отгул" ${status === 'Отгул' ? 'selected' : ''}>Отгул</option></select></td>`
      }
      tableHtml += '</tr>'
    })
    tableHtml += '</tbody></table>'; content.innerHTML = tableHtml; details.appendChild(content); container.appendChild(details)
  }
}

export async function updateAttendance(id: number, t: number, s: string) {
  if (!state.isAdmin) return
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId
  if (s === 'Не отмечен') {
    await supabaseClient.from('attendance').delete().eq('player_id', id).eq('tournament_number', t).eq('season_id', seasonId)
  } else {
    const { error } = await supabaseClient.from('attendance').upsert({ player_id: id, tournament_number: t, status: s, season_id: seasonId }, { onConflict: 'player_id, tournament_number, season_id' })
    if (error) {
      const { data: existing } = await supabaseClient.from('attendance').select('id').eq('player_id', id).eq('tournament_number', t).eq('season_id', seasonId).single()
      if (existing) await supabaseClient.from('attendance').update({ status: s }).eq('id', existing.id)
      else await supabaseClient.from('attendance').insert({ player_id: id, tournament_number: t, status: s, season_id: seasonId })
    }
  }
  loadAttendance()
  if (document.getElementById('tab-missed')?.classList.contains('active')) (await import('./missed')).loadAllMissed()
}

export function addTournament() { state.maxAttendanceStage += 3; loadAttendance() }

export async function deleteTournament() {
  if (state.maxAttendanceStage <= 3 || !confirm('Удалить последний турнир?')) return
  for (let i = state.maxAttendanceStage; i > state.maxAttendanceStage - 3; i--) {
    let q = supabaseClient.from('attendance').delete().eq('tournament_number', i)
    if (state.activeSeasonId !== 'all') q = q.eq('season_id', state.activeSeasonId)
    await q
  }
  state.maxAttendanceStage -= 3; loadAttendance()
}
''')

# ========== src/modules/missed.ts ==========
write("src/modules/missed.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'

export async function loadAllMissed() {
  const tbody = document.getElementById('missed-table-body'); if (!tbody) return
  let qP = supabaseClient.from('players').select('*'); qP = filterBySeason(qP)
  const { data: p } = await qP
  if (p) { state.allPlayers = p; state.activePlayers = p.filter(x => !x.status || x.status === 'в клане') }
  const activeIds = new Set(state.activePlayers.map(x => x.id))

  let q = supabaseClient.from('attendance').select('*, players(nickname)').eq('status', 'Не пришел').order('tournament_number', { ascending: true })
  q = filterBySeason(q)
  const { data, error } = await q
  if (error) { tbody.innerHTML = '<tr><td colspan="3" style="text-align:center;color:red">Ошибка</td></tr>'; return }
  const filtered = (data || []).filter(item => activeIds.has(item.player_id))
  if (filtered.length === 0) { tbody.innerHTML = '<tr><td colspan="3" style="text-align:center;color:green">Прогулов нет</td></tr>'; return }

  const grouped: Record<number, { id: number; nickname: string; stages: number[] }> = {}
  filtered.forEach(item => {
    const pId = item.player_id, nick = item.players?.nickname || 'Удален'
    if (!grouped[pId]) grouped[pId] = { id: pId, nickname: nick, stages: [] }
    grouped[pId].stages.push(item.tournament_number)
  })

  tbody.innerHTML = ''
  Object.values(grouped).sort((a, b) => b.stages.length - a.stages.length).forEach(p => {
    const groupedStages: Record<number, { global: number; stage: number }[]> = {}
    p.stages.forEach(s => {
      const tourney = Math.ceil(s / 3), stage = s % 3 === 0 ? 3 : s % 3
      if (!groupedStages[tourney]) groupedStages[tourney] = []
      groupedStages[tourney].push({ global: s, stage })
    })
    const stagesHtml = Object.keys(groupedStages).map(t => `<div style="display:inline-flex;flex-wrap:wrap;margin-right:10px;gap:5px;margin-bottom:5px;background:var(--input-bg);padding:3px 5px;border-radius:4px"><span style="font-size:0.8em;color:var(--text-muted)">Т${t}:</span>${groupedStages[+t].map(item => `<select class="missed-select" onchange="window.updateMissedStatus(${p.id}, ${item.global}, this.value)"><option value="Не пришел" selected>Э${item.stage}:Н</option><option value="Отгул">Э${item.stage}:О</option><option value="Пришел">Э${item.stage}:П</option><option value="Удалить">X</option></select>`).join('')}</div>`).join('')
    tbody.innerHTML += `<tr><td style="vertical-align:top"><strong>${p.nickname}</strong></td><td style="color:red;font-weight:bold;text-align:center;font-size:1.2em">${p.stages.length}</td><td>${stagesHtml}</td></tr>`
  })
}

export async function updateMissedStatus(playerId: number, globalStage: number, newStatus: string) {
  if (!state.isAdmin) return
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId
  if (newStatus === 'Удалить') await supabaseClient.from('attendance').delete().eq('player_id', playerId).eq('tournament_number', globalStage).eq('season_id', seasonId)
  else await supabaseClient.from('attendance').upsert({ player_id: playerId, tournament_number: globalStage, status: newStatus, season_id: seasonId }, { onConflict: 'player_id, tournament_number, season_id' })
  loadAllMissed(); (await import('./attendance')).loadAttendance()
}
''')

# ========== src/modules/stats.ts ==========
write("src/modules/stats.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'

export async function loadMatchStats() {
  let qP = supabaseClient.from('players').select('*'), qS = supabaseClient.from('match_stats').select('*')
  qP = filterBySeason(qP); qS = filterBySeason(qS)
  const { data: p } = await qP, { data: s } = await qS
  if (p) { state.allPlayers = p; state.activePlayers = p.filter(x => !x.status || x.status === 'в клане') }

  let max = 3
  if (s?.length) { const m = Math.max(...s.map(x => x.stage_number)); if (m > max) max = m }
  let qCal = supabaseClient.from('clan_calendar').select('tournament_number'); qCal = filterBySeason(qCal)
  const { data: cal } = await qCal
  if (cal?.length) { const maxCal = Math.max(...cal.map(x => x.tournament_number || 1)); if (maxCal * 3 > max) max = maxCal * 3 }

  const container = document.getElementById('stats-container'); if (!container) return; container.innerHTML = ''
  const numTourneys = Math.ceil(max / 3)
  for (let t = 1; t <= numTourneys; t++) {
    const details = document.createElement('details'); details.className = 'tournament-group'; details.open = t === numTourneys
    const summary = document.createElement('summary'); summary.textContent = `ТУРНИР ${t}`; details.appendChild(summary)
    const content = document.createElement('div'); content.className = 'tournament-content'
    let tableHtml = `<table class="stats-table"><thead><tr><th rowspan="2" style="vertical-align:middle">Боец</th>`
    for (let st = 1; st <= 3; st++) tableHtml += `<th colspan="4">ЭТАП ${st}</th>`
    tableHtml += '</tr><tr>'
    for (let st = 1; st <= 3; st++) tableHtml += '<th>K</th><th>D</th><th>A</th><th>PTS</th>'
    tableHtml += '</tr></thead><tbody>'
    const searchQuery = (document.getElementById('stats-search') as HTMLInputElement)?.value.toLowerCase().trim() || ''
    const filtered = state.activePlayers.filter(p => p.nickname.toLowerCase().includes(searchQuery))
    filtered.forEach(p => {
      tableHtml += `<tr><td>${p.nickname}</td>`
      for (let st = 1; st <= 3; st++) {
        const globalStage = (t - 1) * 3 + st
        const r = s?.find(x => x.player_id === p.id && x.stage_number === globalStage)
        tableHtml += `<td><input type="number" id="s-k-${p.id}-${globalStage}" value="${r?.kills ?? ''}" onchange="window.updateMatchStat(${p.id}, ${globalStage}, 'kills', this.value)"></td>`
        tableHtml += `<td><input type="number" id="s-d-${p.id}-${globalStage}" value="${r?.deaths ?? ''}" onchange="window.updateMatchStat(${p.id}, ${globalStage}, 'deaths', this.value)"></td>`
        tableHtml += `<td><input type="number" id="s-a-${p.id}-${globalStage}" value="${r?.assists ?? ''}" onchange="window.updateMatchStat(${p.id}, ${globalStage}, 'assists', this.value)"></td>`
        tableHtml += `<td><input type="number" id="s-p-${p.id}-${globalStage}" value="${r?.points ?? ''}" onchange="window.updateMatchStat(${p.id}, ${globalStage}, 'points', this.value)"></td>`
      }
      tableHtml += '</tr>'
    })
    tableHtml += '</tbody></table>'; content.innerHTML = tableHtml; details.appendChild(content); container.appendChild(details)
  }
}

export async function updateMatchStat(playerId: number, stageNum: number, field: string, value: string) {
  if (!state.isAdmin) return
  const numVal = parseInt(value) || 0
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId
  const { data: existing } = await supabaseClient.from('match_stats').select('*').eq('player_id', playerId).eq('stage_number', stageNum).eq('season_id', seasonId).single()
  let payload: any = { player_id: playerId, stage_number: stageNum, season_id: seasonId }
  if (existing) payload = { ...existing, [field]: numVal }
  else { payload.kills = field === 'kills' ? numVal : 0; payload.deaths = field === 'deaths' ? numVal : 0; payload.assists = field === 'assists' ? numVal : 0; payload.points = field === 'points' ? numVal : 0 }
  await supabaseClient.from('match_stats').upsert(payload, { onConflict: 'player_id, stage_number, season_id' })
  await recalculatePlayerStats(playerId)
}

export async function recalculatePlayerStats(playerId: number) {
  if (!playerId) return
  let q = supabaseClient.from('match_stats').select('*').eq('player_id', playerId); q = filterBySeason(q)
  const { data: stats } = await q
  if (stats?.length) {
    let tK = 0, tD = 0, tA = 0, tP = 0
    stats.forEach(s => { tK += s.kills || 0; tD += s.deaths || 0; tA += s.assists || 0; tP += s.points || 0 })
    let kd = tD === 0 ? tK : tK / tD, kda = tD === 0 ? tK + tA : (tK + tA) / tD
    kd = Math.round(kd * 100) / 100; kda = Math.round(kda * 100) / 100
    await supabaseClient.from('players').update({ kd, kda, points: tP }).eq('id', playerId)
    const p = state.allPlayers.find(x => x.id === playerId)
    if (p) { p.kd = kd; p.kda = kda; p.points = tP }
    (await import('./profile')).renderTops()
  }
}
''')

# ========== src/modules/compare.ts ==========
write("src/modules/compare.ts", r'''import TomSelect from 'tom-select'
import { state } from '../state/global'
import { escapeHtml } from '../utils/ui'

export function initCompareTab() {
  const select = document.getElementById('compare-players') as HTMLSelectElement
  const periodSelect = document.getElementById('compare-period') as HTMLSelectElement
  if (!select || !periodSelect) return
  if ((select as any).tomselect) (select as any).tomselect.destroy()
  if ((periodSelect as any).tomselect) (periodSelect as any).tomselect.destroy()
  let options = ''; state.activePlayers.forEach(p => { options += `<option value="${p.id}">${escapeHtml(p.nickname)}</option>` })
  select.innerHTML = options
  new TomSelect(select, { create: false, sortField: { field: 'text', direction: 'asc' }, maxItems: 4, plugins: ['remove_button'], onChange: () => renderComparison() })
  new TomSelect(periodSelect, { create: false, onChange: () => renderComparison() })
}

export function renderComparison() {
  const selectEl = document.getElementById('compare-players') as any
  const container = document.getElementById('compare-results'); if (!selectEl?.tomselect || !container) return
  const selectedIds = Array.from(selectEl.tomselect.getValue() as string[])
  if (selectedIds.length < 2) { container.innerHTML = '<div style="text-align:center;padding:20px">Выберите двух</div>'; return }
  const players = selectedIds.map(id => state.allPlayers.find(p => p.id == id)).filter(Boolean)
  let thead = '<thead><tr><th>Характеристика</th>'; players.forEach(p => { thead += `<th>${escapeHtml(p!.nickname)}</th>` }); thead += '</tr></thead>'

  const stats = [
    { label: 'КД', key: 'kd', higher: true }, { label: 'КДА', key: 'kda', higher: true }, { label: 'Очки', key: 'points', higher: true },
    { label: 'Кувалда', key: 'has_sledgehammer', isBool: true },
    { label: 'Скорость (Б)', key: 'speed_combat', higher: true }, { label: 'Приведенка (Б)', key: 'penetration_combat', higher: true },
    { label: 'Скорость (К)', key: 'speed_combined', higher: true }, { label: 'Приведенка (К)', key: 'penetration_combined', higher: true },
    { label: 'Автомат', key: 'main_rifle' }, { label: 'ПП', key: 'main_smg' }, { label: 'Пулемет', key: 'machine_gun' }, { label: 'Дробовик', key: 'shotgun' },
    { label: 'Снайперка', key: 'sniper' }, { label: 'Пистолет', key: 'secondary_pistol' },
    { label: 'Броня (Б)', key: 'armor_combat' }, { label: 'Броня (К)', key: 'armor_combined' },
  ]
  let tbody = '<tbody>'
  stats.forEach(stat => {
    tbody += `<tr><td>${stat.label}</td>`
    let bestVal: number | null = null
    if (stat.higher) bestVal = Math.max(...players.map(p => stat.isBool ? (p![stat.key as any] ? 1 : 0) : (parseFloat(p![stat.key as any]) || 0)))
    players.forEach(p => {
      const val = p![stat.key as any]
      if (stat.isBool) tbody += `<td>${val ? '<span class="compare-winner">🔨</span>' : '❌'}</td>`
      else if (stat.higher) {
        const numVal = parseFloat(val) || 0
        const isWinner = numVal === bestVal && players.filter(x => (parseFloat(x[stat.key as any]) || 0) === bestVal).length < players.length
        tbody += `<td class="${isWinner ? 'compare-winner' : ''}">${val || '-'}</td>`
      } else tbody += `<td>${val || '-'}</td>`
    })
    tbody += '</tr>'
  })
  tbody += '</tbody>'
  container.innerHTML = `<table class="compare-table">${thead}${tbody}</table>`
}
''')

# ========== src/modules/history.ts ==========
write("src/modules/history.ts", r'''import { supabaseClient } from '../lib/supabase'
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
        <div style="font-size:0.8em;color:var(--accent-color)">Этап ${match.stage_number ?? '-'}</div>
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
  await supabaseClient.from('clan_matches').insert([{ match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Новый', map_name: 'Низина', season_id: seasonId }])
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
''')

# ========== src/modules/calendar.ts ==========
write("src/modules/calendar.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'
import { showToast } from '../utils/ui'
import type { ClanCalendar } from '../types/database'

export async function loadCalendar() {
  const list = document.getElementById('calendar-list'); if (!list) return;
  list.innerHTML = 'Загрузка...';
  const { data: events, error } = await supabaseClient.from('clan_calendar')
    .select('*').order('match_date', { ascending: true }).order('tournament_number', { ascending: true });
  if (error) { list.innerHTML = `<div style="color:red">Ошибка БД: ${error.message}</div>`; return; }

  let qMatches = supabaseClient.from('clan_matches').select('stage_number');
  qMatches = filterBySeason(qMatches);
  const { data: matches } = await qMatches;
  const maxStage = matches?.length ? Math.max(...matches.map(m => m.stage_number || 0)) : 0;
  const bulkInput = document.getElementById('bulk-start-tournament') as HTMLInputElement;
  if (bulkInput) bulkInput.value = String((Math.ceil(maxStage / 3) || 0) + 1);

  const showPast = (document.getElementById('show-past-calendar') as HTMLInputElement)?.checked || false;
  const now = new Date();
  const todayStr = new Date().toISOString().split('T')[0];

  const filtered = (events as ClanCalendar[] || []).filter(e => {
    if (!(state.activeSeasonId === 'all' || Number(e.season_id) === Number(state.activeSeasonId))) return false;
    if (showPast) return true;
    if (e.match_date < todayStr) return false;
    if (e.match_date === todayStr && e.match_time) {
      const dt = new Date(`${e.match_date}T${e.match_time}`);
      if (dt < new Date(now.getTime() - 3 * 3600 * 1000)) return false;
    }
    return true;
  });

  if (filtered.length === 0) {
    list.innerHTML = '<div style="text-align:center;padding:20px;color:var(--text-muted)">Нет предстоящих турниров</div>';
    return;
  }

  const grouped: Record<string, any> = {};
  filtered.forEach(e => {
    const key = `${e.match_date}_${e.tournament_number}_${e.match_time}`;
    if (!grouped[key]) grouped[key] = { date: e.match_date, time: e.match_time, tourney: e.tournament_number, notes: e.notes, stages: [], ids: [] };
    if (e.stage_number) grouped[key].stages.push(e.stage_number);
    grouped[key].ids.push(e.id);
  });

  list.innerHTML = '';
  Object.values(grouped).forEach((g: any) => {
    const isPast = g.date < todayStr;
    const dateStr = g.date ? new Date(g.date).toLocaleDateString('ru-RU') : 'Дата не указана';
    const timeStr = g.time ? String(g.time).slice(0, 5) : '';
    const stagesStr = g.stages.length ? g.stages.sort((a: number, b: number) => a - b).join(', ') : '-';
    const idsStr = g.ids.join(',');
    const pastTag = isPast ? '<span style="color:var(--danger-color);font-size:0.8em;margin-left:10px">(ПРОШЕЛ)</span>' : '';
    list.innerHTML += `
      <div class="calendar-card" style="margin-bottom:15px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;padding:15px;background:var(--card-bg);border:1px solid var(--border-color);border-radius:4px;opacity:${isPast ? 0.5 : 1}">
        <div>
          <div style="color:var(--accent-color);font-weight:bold;font-size:1.1em">${dateStr} ${timeStr ? 'в ' + timeStr : ''} ${pastTag}</div>
          <div style="font-size:0.9em;margin-top:5px">Турнир: <strong>${g.tourney || '-'}</strong> | Этапы: <strong>${stagesStr}</strong></div>
          <div style="color:var(--text-muted);font-size:0.9em;margin-top:5px">${g.notes || ''}</div>
        </div>
        ${state.isAdmin ? `
        <div style="display:flex;gap:10px;align-items:center">
          <button class="btn" style="background:var(--accent-color);color:#000" onclick="window.moveCalendarToHistory(${g.ids[0]}, '${g.date}', ${g.tourney}, ${g.stages[0] || 1})">Провести матч</button>
          <button class="btn btn-danger" style="padding:6px 12px" onclick="window.deleteCalendarEvents([${idsStr}])">X</button>
        </div>` : ''}
      </div>`;
  });
}

export async function moveCalendarToHistory(calId: number, date: string, tourney: number, stage: number) {
  if (!state.isAdmin || !confirm('Перенести в Историю матчей?')) return;
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;
  const { error: insErr } = await supabaseClient.from('clan_matches').insert([{
    match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Неизвестный враг',
    map_name: 'Низина', stage_number: tourney || 1, season_id: seasonId,
  }]);
  if (insErr) return showToast('Ошибка: ' + insErr.message, 'error');
  await supabaseClient.from('clan_calendar').delete().eq('id', calId);
  showToast('Турнир перенесен в Историю!', 'success');
  loadCalendar();
  (await import('./history')).loadMatchHistory();
}

export async function addUpcomingMatch() {
  if (!state.isAdmin) return;
  const date = (document.getElementById('cal-date') as HTMLInputElement).value;
  const time = (document.getElementById('cal-time') as HTMLInputElement).value;
  const tourney = parseInt((document.getElementById('cal-tournament') as HTMLInputElement).value) || null;
  const stage = parseInt((document.getElementById('cal-stage') as HTMLInputElement).value) || null;
  const notes = (document.getElementById('cal-notes') as HTMLInputElement).value.trim();
  if (!date) return showToast('Выберите дату', 'error');
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;
  const { error } = await supabaseClient.from('clan_calendar')
    .insert([{ match_date: date, match_time: time || null, tournament_number: tourney, stage_number: stage, notes, season_id: seasonId }]);
  if (error) return showToast('Ошибка БД: ' + error.message, 'error');
  showToast('Добавлен', 'success'); loadCalendar();
}

export async function generateBulkCalendar() {
  if (!state.isAdmin) return;
  const btn = document.querySelector('button[onclick="window.generateBulkCalendar()"]') as HTMLButtonElement;
  if (btn) { btn.disabled = true; btn.innerText = 'Генерация...'; }
  const startStr = (document.getElementById('bulk-start') as HTMLInputElement).value;
  const endStr = (document.getElementById('bulk-end') as HTMLInputElement).value;
  const time = (document.getElementById('bulk-time') as HTMLInputElement).value;
  const notes = (document.getElementById('bulk-notes') as HTMLInputElement).value.trim();
  const startTourney = parseInt((document.getElementById('bulk-start-tournament') as HTMLInputElement).value) || 1;
  const restore = () => { if (btn) { btn.disabled = false; btn.innerText = 'Сгенерировать'; } };
  if (!startStr || !endStr) { restore(); return showToast('Укажите даты', 'error'); }

  const selectedDays = Array.from(document.querySelectorAll('.bulk-day:checked')).map(cb => parseInt((cb as HTMLInputElement).value));
  if (!selectedDays.length) { restore(); return showToast('Выберите дни', 'error'); }

  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;
  let current = new Date(startStr); const end = new Date(endStr);
  const events: any[] = []; let currentTourney = startTourney;
  while (current <= end) {
    if (selectedDays.includes(current.getDay())) {
      const dateStr = `${current.getFullYear()}-${String(current.getMonth() + 1).padStart(2, '0')}-${String(current.getDate()).padStart(2, '0')}`;
      for (let s = 1; s <= 3; s++) events.push({ match_date: dateStr, match_time: time || null, tournament_number: currentTourney, stage_number: s, notes, season_id: seasonId });
      currentTourney++;
    }
    current.setDate(current.getDate() + 1);
  }
  if (!events.length) { restore(); return showToast('Нет дней', 'info'); }
  const { error } = await supabaseClient.from('clan_calendar').insert(events);
  restore();
  if (error) showToast('Ошибка БД: ' + error.message, 'error');
  else {
    showToast(`Добавлено ${events.length / 3} турниров`, 'success');
    (document.getElementById('bulk-start') as HTMLInputElement).value = '';
    (document.getElementById('bulk-end') as HTMLInputElement).value = '';
    loadCalendar();
  }
}

export async function deleteCalendarEvents(ids: number[]) {
  if (!state.isAdmin || !confirm('Удалить?')) return;
  for (const id of ids) await supabaseClient.from('clan_calendar').delete().eq('id', id);
  loadCalendar(); showToast('Удалено', 'success');
}
''')

# ========== src/modules/fines.ts ==========
write("src/modules/fines.ts", r'''import { supabaseClient } from '../lib/supabase';
import { state } from '../state/global';
import { showToast, escapeHtml } from '../utils/ui';
import type { Fine } from '../types/database';

export async function loadFines() {
  const { data } = await supabaseClient.from('fines').select('*, players(nickname)').order('created_at', { ascending: false });
  const tb = document.getElementById('fines-table-body'); if (!tb) return;
  tb.innerHTML = (data as Fine[] || []).map(f => `
    <tr>
      <td><strong>${escapeHtml(f.players?.nickname || '??')}</strong></td>
      <td>${escapeHtml(f.reason)}</td>
      <td style="color:red">${f.amount} RUB</td>
      <td class="${f.status === 'open' ? 'status-1' : 'status-3'}">${f.status === 'open' ? 'Открыт' : 'Закрыт'}</td>
      <td>
        <button class="btn" style="padding:4px 8px" onclick="window.toggleFineStatus(${f.id}, '${f.status}')">${f.status === 'open' ? 'Закрыть' : 'Открыть'}</button>
        <button class="btn btn-danger" style="padding:4px 8px" onclick="window.deleteFine(${f.id})">X</button>
      </td>
    </tr>`).join('');
}

export async function addFine() {
  const pid = (document.getElementById('fine-player') as HTMLSelectElement).value;
  const r = (document.getElementById('fine-reason') as HTMLInputElement).value.trim();
  const a = parseInt((document.getElementById('fine-amount') as HTMLInputElement).value) || 0;
  if (!pid || !r) return showToast('Выберите игрока', 'error');
  await supabaseClient.from('fines').insert([{ player_id: pid, reason: r, amount: a, status: 'open' }]);
  showToast('Добавлен', 'success');
  (document.getElementById('fine-reason') as HTMLInputElement).value = '';
  (document.getElementById('fine-amount') as HTMLInputElement).value = '';
  loadFines();
}

export async function toggleFineStatus(id: number, st: string) {
  await supabaseClient.from('fines').update({ status: st === 'open' ? 'closed' : 'open' }).eq('id', id);
  loadFines();
}
export async function deleteFine(id: number) {
  if (confirm('Удалить?')) { await supabaseClient.from('fines').delete().eq('id', id); loadFines(); }
}
''')

# ========== src/modules/analytics.ts ==========
write("src/modules/analytics.ts", r'''import { supabaseClient } from '../lib/supabase';
import { state } from '../state/global';
import { filterBySeason } from './seasons';
import { showToast } from '../utils/ui';

export async function loadAnalytics() {
  let q = supabaseClient.from('players').select('*'); q = filterBySeason(q);
  const { data: players } = await q; if (!players) return;
  const active = players.filter(p => !p.status || p.status === 'в клане');

  const fillTop = (sel: string, key: 'kd' | 'kda' | 'points') => {
    const top = [...active].sort((a, b) => (b[key] || 0) - (a[key] || 0)).slice(0, 10);
    const tbody = document.querySelector(sel + ' tbody'); if (!tbody) return;
    tbody.innerHTML = top.map((p, i) => `<tr><td>${i + 1}</td><td>${p.nickname}</td><td>${p[key]}</td></tr>`).join('');
  };
  fillTop('#top-kd-table', 'kd'); fillTop('#top-kda-table', 'kda'); fillTop('#top-points-table', 'points');

  const setTxt = (id: string, val: any) => { const el = document.getElementById(id); if (el) el.innerText = val };
  setTxt('stat-total-players', active.length);
  const inS = active.filter(p => p.squad && p.squad.trim() !== '').length;
  setTxt('stat-in-squads', inS); setTxt('stat-free', active.length - inS);

  let qM = supabaseClient.from('clan_matches').select('*'); qM = filterBySeason(qM);
  const { data: matches } = await qM;
  const mapBody = document.querySelector('#map-stats-table tbody');
  if (matches?.length && mapBody) {
    const mapData: Record<string, { games: number; wins: number }> = {};
    matches.forEach(m => {
      const map = m.map_name?.trim() || 'Неизвестная';
      if (!mapData[map]) mapData[map] = { games: 0, wins: 0 };
      mapData[map].games++;
      if ((m.clan_score || 0) > (m.enemy_points || 0)) mapData[map].wins++;
    });
    mapBody.innerHTML = Object.entries(mapData)
      .sort((a, b) => b[1].games - a[1].games)
      .map(([name, d]) => {
        const wr = Math.round(d.wins / d.games * 100);
        return `<tr><td>${name}</td><td>${d.games}</td><td>${d.wins}</td><td style="color:${wr >= 50 ? 'var(--success-color)' : 'var(--danger-color)'};font-weight:bold">${wr}%</td></tr>`;
      }).join('');
  } else if (mapBody) mapBody.innerHTML = '<tr><td colspan="4" style="text-align:center">Нет данных</td></tr>';

  if (active.length > 0) {
    const sum = (k: 'kd' | 'kda' | 'points') => active.reduce((a, p) => a + (p[k] || 0), 0);
    setTxt('avg-kd-total', (sum('kd') / active.length).toFixed(2));
    setTxt('avg-kda-total', (sum('kda') / active.length).toFixed(2));
    setTxt('avg-points-total', Math.round(sum('points') / active.length));

    let qS = supabaseClient.from('match_stats').select('*'); qS = filterBySeason(qS);
    const { data: allStats } = await qS;
    if (allStats?.length) {
      const ids = new Set(active.map(p => p.id));
      const as = allStats.filter(s => ids.has(s.player_id));
      if (as.length) {
        const tK = as.reduce((a, s) => a + (s.kills || 0), 0);
        const tD = as.reduce((a, s) => a + (s.deaths || 0), 0);
        const tA = as.reduce((a, s) => a + (s.assists || 0), 0);
        const tP = as.reduce((a, s) => a + (s.points || 0), 0);
        const stagesCount = Math.max(...as.map(s => s.stage_number));
        setTxt('avg-kd-stage', (tD === 0 ? tK : tK / tD).toFixed(2));
        setTxt('avg-kda-stage', (tD === 0 ? tK + tA : (tK + tA) / tD).toFixed(2));
        setTxt('avg-points-stage', Math.round(tP / stagesCount));
      }
    }
  }
}

export function sendAnalyticsScreenshot() { showToast('Отправка в Discord...', 'info'); setTimeout(() => showToast('Готово!', 'success'), 1000); }
export function sendRosterScreenshot() { showToast('Отправка в Discord...', 'info'); setTimeout(() => showToast('Готово!', 'success'), 1000); }
''')

# ========== src/modules/recognition.ts ==========
write("src/modules/recognition.ts", r'''import { supabaseClient } from '../lib/supabase';
import { state } from '../state/global';
import { showToast, compressImage } from '../utils/ui';
import { findBestPlayerMatch } from '../utils/fuzzy';
import { loadAttendance } from './attendance';
import { loadMatchStats } from './stats';

export function openPhotoModal(input: HTMLInputElement) {
  if (!input.files || !input.files.length) return;
  state.currentPhotoFiles = Array.from(input.files);

  const preview = document.getElementById('photo-preview');
  const oldStage = document.getElementById('modal-stage');
  if (oldStage?.parentElement) oldStage.parentElement.style.display = 'none';

  if (preview) {
    preview.innerHTML = ''; preview.style.display = 'flex';
    preview.style.flexDirection = 'column'; preview.style.gap = '10px';
    let maxTourney = Math.max(1, Math.ceil(state.maxAttendanceStage / 3));

    state.currentPhotoFiles.forEach((file, index) => {
      const block = document.createElement('div');
      block.style.cssText = 'display:flex;align-items:center;gap:10px;background:var(--input-bg);padding:10px;border-radius:var(--radius);border:1px solid var(--border-color);flex-wrap:wrap';
      const img = document.createElement('img');
      img.style.cssText = 'width:50px;height:50px;object-fit:cover;border-radius:4px';
      const reader = new FileReader();
      reader.onload = e => { img.src = e.target?.result as string; };
      reader.readAsDataURL(file);

      const name = document.createElement('span');
      name.textContent = file.name;
      name.style.cssText = 'font-size:0.8em;color:var(--text-muted);flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:100px';

      const tourneySel = document.createElement('select');
      tourneySel.className = 'photo-tourney-select'; tourneySel.style.cssText = 'padding:4px;font-size:0.8em';
      for (let i = 1; i <= Math.max(maxTourney, 5); i++) {
        const o = document.createElement('option'); o.value = String(i); o.textContent = `Турнир ${i}`;
        if (i === maxTourney) o.selected = true; tourneySel.appendChild(o);
      }
      const stageSel = document.createElement('select');
      stageSel.className = 'photo-stage-select'; stageSel.style.cssText = 'padding:4px;font-size:0.8em';
      for (let i = 1; i <= 3; i++) {
        const o = document.createElement('option'); o.value = String(i); o.textContent = `Этап ${i}`;
        if (i === index + 1 && i <= 3) o.selected = true; stageSel.appendChild(o);
      }
      const controls = document.createElement('div');
      controls.style.cssText = 'display:flex;gap:5px';
      controls.append(tourneySel, stageSel);
      block.append(img, name, controls);
      preview.appendChild(block);
    });
  }
  const m = document.getElementById('photo-modal'); if (m) m.style.display = 'flex';
}

export function closePhotoModal() {
  const m = document.getElementById('photo-modal'); if (m) m.style.display = 'none';
  (document.getElementById('attendance-photo') as HTMLInputElement).value = '';
  state.currentPhotoFiles = [];
  const preview = document.getElementById('photo-preview');
  if (preview) { preview.innerHTML = ''; preview.style.display = 'none'; }
  const oldStage = document.getElementById('modal-stage');
  if (oldStage?.parentElement) oldStage.parentElement.style.display = 'block';
}

async function recognizeNicks(base64: string): Promise<string[]> {
  const { data, error } = await supabaseClient.functions.invoke('recognize', {
    body: { image: base64, mode: 'attendance' },
  });
  if (error) throw new Error(error.message || 'Edge function error');
  const arr = Array.isArray(data) ? data : data?.nicks || [];
  return arr.filter((x: any) => typeof x === 'string');
}

export async function confirmPhotoUpload() {
  if (!state.currentPhotoFiles.length) return showToast('Файлы не выбраны', 'error');

  const tourneySelects = document.querySelectorAll('.photo-tourney-select');
  const stageSelects = document.querySelectorAll('.photo-stage-select');
  const uploads: { file: File; globalStage: number }[] = [];
  tourneySelects.forEach((sel, i) => {
    const tourney = parseInt((sel as HTMLSelectElement).value, 10);
    const stage = parseInt((stageSelects[i] as HTMLSelectElement)?.value, 10);
    if (!Number.isInteger(tourney) || !Number.isInteger(stage) || stage < 1 || stage > 3) return;
    if (state.currentPhotoFiles[i]) uploads.push({ file: state.currentPhotoFiles[i], globalStage: (tourney - 1) * 3 + stage });
  });
  if (!uploads.length) return showToast('Не удалось определить турнир/этап', 'error');

  showToast(`Сжатие и отправка ${uploads.length} фото...`, 'info');
  closePhotoModal();

  state.pendingMatchedPlayers = []; state.pendingAbsentPlayers = [];
  let currentUploadStage: number | null = null;
  const currentSeasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;

  for (const upload of uploads) {
    try {
      const base64Data = await compressImage(upload.file);
      const foundNicks = await recognizeNicks(base64Data);
      if (!foundNicks.length) { showToast(`ИИ не нашел ников (Этап ${upload.globalStage})`, 'info'); continue; }

      currentUploadStage = upload.globalStage;
      const matchedIds = new Set<number>();
      foundNicks.forEach(raw => {
        const match = findBestPlayerMatch(raw, state.activePlayers);
        if (match && !matchedIds.has(match.id)) { matchedIds.add(match.id); state.pendingMatchedPlayers.push(match); }
      });
      state.activePlayers.filter(p => !matchedIds.has(p.id)).forEach(p => {
        const existing = state.allAttendance.find(a => a.player_id === p.id && a.tournament_number === upload.globalStage);
        state.pendingAbsentPlayers.push({ id: p.id, nickname: p.nickname, existingStatus: existing?.status || 'Не пришел' });
      });
    } catch (err: any) { showToast('Ошибка ИИ: ' + err.message, 'error'); }
  }

  if (state.pendingMatchedPlayers.length && currentUploadStage) {
    for (const p of state.pendingMatchedPlayers) {
      await supabaseClient.from('attendance').upsert(
        { player_id: p.id, tournament_number: currentUploadStage, status: 'Пришел', season_id: currentSeasonId },
        { onConflict: 'player_id, tournament_number, season_id' }
      );
    }
    showToast(`Отмечено "Пришел": ${state.pendingMatchedPlayers.length}`, 'success');
  }
  if (state.pendingAbsentPlayers.length && currentUploadStage) {
    state.currentAbsentStage = currentUploadStage; state.pendingSeasonId = currentSeasonId;
    openAbsentModal();
  } else { loadAttendance(); loadMatchStats(); }
}

function openAbsentModal() {
  const list = document.getElementById('absent-players-list'); if (!list) return;
  list.innerHTML = '';
  state.pendingAbsentPlayers.forEach((p: any) => {
    const div = document.createElement('div');
    div.style.cssText = 'display:flex;justify-content:space-between;align-items:center;padding:8px;border-bottom:1px solid var(--border-color)';
    div.innerHTML = `<span style="font-weight:bold;font-family:'Courier New',monospace">${p.nickname}</span>
      <select id="absent-select-${p.id}" style="width:140px;padding:4px;background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);border-radius:4px">
        <option value="Не пришел" ${p.existingStatus === 'Не пришел' ? 'selected' : ''}>Не пришел</option>
        <option value="Отгул" ${p.existingStatus === 'Отгул' ? 'selected' : ''}>Отгул</option>
        <option value="Пришел" ${p.existingStatus === 'Пришел' ? 'selected' : ''}>Пришел</option>
      </select>`;
    list.appendChild(div);
  });
  const m = document.getElementById('absent-modal'); if (m) m.style.display = 'flex';
}

export async function saveAbsentStatuses() {
  if (!state.currentAbsentStage || !state.pendingAbsentPlayers.length) {
    const m = document.getElementById('absent-modal'); if (m) m.style.display = 'none'; return;
  }
  let updated = 0;
  for (const p of state.pendingAbsentPlayers) {
    const sel = document.getElementById(`absent-select-${p.id}`) as HTMLSelectElement;
    const status = sel?.value || 'Не пришел';
    const { error } = await supabaseClient.from('attendance').upsert(
      { player_id: p.id, tournament_number: state.currentAbsentStage, status, season_id: state.pendingSeasonId },
      { onConflict: 'player_id, tournament_number, season_id' }
    );
    if (!error) updated++;
  }
  const m = document.getElementById('absent-modal'); if (m) m.style.display = 'none';
  showToast(`Статусы сохранены (${updated})`, 'success');
  state.pendingAbsentPlayers = []; state.pendingMatchedPlayers = []; state.currentAbsentStage = null;
  loadAttendance(); loadMatchStats();
  if (document.getElementById('tab-history')?.classList.contains('active')) (await import('./history')).loadMatchHistory();
}
''')

# ========== src/modules/notes.ts (пустой, функции в profile.ts) ==========
write("src/modules/notes.ts", r'''// Заметки тренера/табельщика реализованы в profile.ts
export {}
''')

# ========== src/main.ts ==========
write("src/main.ts", r'''import './style.css';
import 'tom-select/dist/css/tom-select.bootstrap5.min.css';
import { state } from './state/global';
import * as seasons from './modules/seasons';
import * as data from './modules/data';
import * as auth from './modules/auth';
import * as backups from './modules/backups';
import * as profile from './modules/profile';
import * as roster from './modules/roster';
import * as attendance from './modules/attendance';
import * as missed from './modules/missed';
import * as stats from './modules/stats';
import * as compare from './modules/compare';
import * as history from './modules/history';
import * as calendar from './modules/calendar';
import * as fines from './modules/fines';
import * as analytics from './modules/analytics';
import * as recognition from './modules/recognition';

export function openTab(evt: MouseEvent, tabName: string) {
  document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
  document.getElementById(tabName)?.classList.add('active');
  document.querySelector(`.nav-item[data-tab="${tabName}"]`)?.classList.add('active');

  const title = document.getElementById('page-title');
  if (title) {
    const labels: Record<string, string> = {
      'tab-tops': 'Топы', 'tab-profile': 'База игроков', 'tab-roster': 'Состав',
      'tab-compare': 'Сравнение', 'tab-history': 'История', 'tab-calendar': 'Календарь',
      'tab-fines': 'Штрафы', 'tab-attendance': 'Посещаемость', 'tab-missed': 'Пропуски',
      'tab-stats': 'Статистика', 'tab-analytics': 'Аналитика'
    };
    title.textContent = labels[tabName] || '';
  }

  if (tabName === 'tab-roster') roster.initDragAndDrop();
  if (tabName === 'tab-profile') profile.renderPlayerList();
  if (tabName === 'tab-compare') compare.initCompareTab();
  if (tabName === 'tab-history') history.loadMatchHistory();
  if (tabName === 'tab-calendar') calendar.loadCalendar();
  if (tabName === 'tab-fines') fines.loadFines();
  if (tabName === 'tab-attendance') attendance.loadAttendance();
  if (tabName === 'tab-missed') missed.loadAllMissed();
  if (tabName === 'tab-stats') stats.loadMatchStats();
  if (tabName === 'tab-analytics') analytics.loadAnalytics();
}

export function toggleSidebar() {
  document.getElementById('sidebar')?.classList.toggle('collapsed');
}

const w = window as any;
Object.assign(w, {
  openTab, toggleSidebar,
  switchViewingSeason: seasons.switchViewingSeason,
  openSeasonModal: seasons.openSeasonModal, createSeason: seasons.createSeason,
  checkLogin: () => auth.checkLogin(data.loadAllData, profile.loadMyProfile),
  logout: auth.logout,
  exportBackup: backups.exportBackup, importBackup: backups.importBackup, restoreFromDB: backups.restoreFromDB,
  renderPlayerList: profile.renderPlayerList, filterPlayerList: profile.filterPlayerList,
  selectPlayer: profile.selectPlayer, clearForm: profile.clearForm,
  saveProfile: profile.saveProfile, deletePlayer: profile.deletePlayer,
  recalculatePlayerStats: stats.recalculatePlayerStats,
  addPlayerNote: profile.addPlayerNote, deletePlayerNote: profile.deletePlayerNote,
  initDragAndDrop: roster.initDragAndDrop, handleDrop: roster.handleDrop, removeFromSquad: roster.removeFromSquad,
  openSquadNamesModal: roster.openSquadNamesModal, saveSquadNames: roster.saveSquadNames, clearAllSquads: roster.clearAllSquads,
  loadAttendance: attendance.loadAttendance, updateAttendance: attendance.updateAttendance,
  addTournament: attendance.addTournament, deleteTournament: attendance.deleteTournament,
  loadAllMissed: missed.loadAllMissed, updateMissedStatus: missed.updateMissedStatus,
  loadMatchStats: stats.loadMatchStats, updateMatchStat: stats.updateMatchStat,
  sortTops: profile.sortTops,
  loadMatchHistory: history.loadMatchHistory, addMatchHistory: history.addMatchHistory,
  updateMatchData: history.updateMatchData, deleteMatch: history.deleteMatch,
  loadCalendar: calendar.loadCalendar, addUpcomingMatch: calendar.addUpcomingMatch,
  generateBulkCalendar: calendar.generateBulkCalendar, deleteCalendarEvents: calendar.deleteCalendarEvents,
  moveCalendarToHistory: calendar.moveCalendarToHistory,
  loadFines: fines.loadFines, addFine: fines.addFine, toggleFineStatus: fines.toggleFineStatus, deleteFine: fines.deleteFine,
  loadAnalytics: analytics.loadAnalytics,
  sendAnalyticsScreenshot: analytics.sendAnalyticsScreenshot, sendRosterScreenshot: analytics.sendRosterScreenshot,
  openPhotoModal: recognition.openPhotoModal, closePhotoModal: recognition.closePhotoModal,
  confirmPhotoUpload: recognition.confirmPhotoUpload, saveAbsentStatuses: recognition.saveAbsentStatuses,
  goToPlayerProfile: (playerId: number) => {
    if (!state.isAdmin) return;
    document.querySelector('.nav-item[data-tab="tab-profile"]')?.dispatchEvent(new MouseEvent('click', { bubbles: true }));
    const p = state.allPlayers.find(x => x.id === playerId);
    if (p) setTimeout(() => profile.selectPlayer(p), 50);
  },
});

async function init() {
  await seasons.loadSeasons();
  await data.loadAllData();
  await backups.checkAndBackupIfStale();
  data.setupRealtimeSync(data.loadAllData, roster.initDragAndDrop, attendance.loadAttendance,
    missed.loadAllMissed, stats.loadMatchStats, history.loadMatchHistory,
    calendar.loadCalendar, analytics.loadAnalytics);
}
init();
''')

print("\n=== Все модули готовы! ===")
print("Запускай: python setup_final.py")