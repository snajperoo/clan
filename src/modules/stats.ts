import { supabaseClient } from '../lib/supabase'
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
