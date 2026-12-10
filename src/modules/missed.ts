import { supabaseClient } from '../lib/supabase'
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
