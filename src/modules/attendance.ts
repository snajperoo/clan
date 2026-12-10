import { supabaseClient } from '../lib/supabase'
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
