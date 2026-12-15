import { supabaseClient } from '../lib/supabase'
import { state, STATUS_PRIORITY } from '../state/global'
import { filterBySeason } from './seasons'
import { showToast, initSearchableSelect, escapeHtml } from '../utils/ui'
import { getTierData } from '../config/tiers'
import type { Player } from '../types/database'





export function fillPlayerSelects() {
  const select = document.getElementById('fine-player') as HTMLSelectElement; if (!select) return
  select.innerHTML = '<option value="">-- Выберите игрока --</option>'
  state.activePlayers.forEach(p => { const o = document.createElement('option'); o.value = String(p.id); o.textContent = p.nickname; select.appendChild(o) })
  initSearchableSelect('fine-player', 'up')
}

export function renderPlayerList(filterText = '') {
  const container = document.getElementById('player-list-container'); if (!container) return
  container.innerHTML = ''
  const searchLower = filterText.toLowerCase().trim()
  const filtered = state.allPlayers.filter(p => p.nickname?.toLowerCase().includes(searchLower))
    .sort((a, b) => {
      const sA = a.status?.toLowerCase() || 'в клане', sB = b.status?.toLowerCase() || 'в клане'
      const pA = STATUS_PRIORITY[sA] || 1, pB = STATUS_PRIORITY[sB] || 1
      if (pA !== pB) return pA - pB
      return a.nickname.localeCompare(b.nickname)
    })

  let currentStatusGroup = ''
  filtered.forEach(p => {
    const pStatus = p.status?.toLowerCase() || 'в клане'
    if (pStatus !== currentStatusGroup) {
      currentStatusGroup = pStatus
      const h = document.createElement('div')
      h.style.cssText = 'margin:15px 5px 8px 5px; color:var(--text-muted); font-size:0.75em; font-weight:bold; text-transform:uppercase; letter-spacing:1px; border-bottom:1px dashed var(--border-color); padding-bottom:4px'
      const labels: Record<string, string> = { 'в клане': '🟢 В КЛАНЕ', 'в обработке': '🟡 В ОБРАБОТКЕ', 'кикнут': '🔴 КИКНУТЫЕ' }
      h.textContent = labels[pStatus] || pStatus
      container.appendChild(h)
    }
    const div = document.createElement('div')
    div.className = `player-item ${state.currentEditId === p.id ? 'active' : ''}`
    const sColor = pStatus === 'в обработке' ? 'var(--accent-color)' : pStatus === 'кикнут' ? 'var(--danger-color)' : 'var(--success-color)'
    const coachCount = state.allNotes.filter(n => n.player_id === p.id && n.note_type === 'coach').length
    const tkCount = state.allNotes.filter(n => n.player_id === p.id && n.note_type === 'timekeeper').length
    let badges = ''
    if (coachCount > 0) badges += `<span class="badge-coach">📝 ${coachCount}</span>`
    if (tkCount > 0) badges += `<span class="badge-tk">📋 ${tkCount}</span>`
    const opacity = pStatus === 'кикнут' ? '0.6' : '1'
    div.innerHTML = `<div style="display:flex;flex-direction:column;opacity:${opacity}"><div style="font-weight:bold;display:flex;align-items:center;flex-wrap:wrap">${escapeHtml(p.nickname)} ${badges}</div><span style="font-size:0.8em;color:${sColor};margin-top:2px">${p.status || 'в клане'}</span></div>`
    div.onclick = () => selectPlayer(p)
    container.appendChild(div)
  })
}

export function filterPlayerList() { const i = document.getElementById('player-search-input') as HTMLInputElement; if (i) renderPlayerList(i.value) }

export async function selectPlayer(p: Player) {
  state.currentEditId = p.id
  const t = document.getElementById('form-title'); if (t) t.innerText = 'Ред: ' + p.nickname
  const set = (id: string, val: any) => { const el = document.getElementById(id) as any; if (el) el.value = val ?? '' }
  set('edit-player-id', p.id); set('profile-nickname', p.nickname); set('profile-discord-id', p.discord_id)
  set('profile-kd', p.kd); set('profile-kda', p.kda); set('profile-points', p.points)
  const sh = document.getElementById('profile-sledgehammer') as HTMLInputElement; if (sh) sh.checked = !!p.has_sledgehammer
  set('profile-speed-combat', p.speed_combat); set('profile-penetration-combat', p.penetration_combat)
  set('profile-speed-combined', p.speed_combined); set('profile-penetration-combined', p.penetration_combined)

  const map: Record<string, string> = {
    'select-rifle': p.main_rifle || '', 'select-smg': p.main_smg || '', 'select-sniper': p.sniper || '',
    'select-pistol': p.secondary_pistol || '', 'select-machine-gun': p.machine_gun || '', 'select-shotgun': p.shotgun || '',
    'select-armor-combat': p.armor_combat || '', 'select-armor-combined': p.armor_combined || '',
    'profile-status': p.status || 'в клане', 'profile-squad': p.squad || '', 'profile-role': p.role || '',
  }
  Object.entries(map).forEach(([id, val]) => {
    const el = document.getElementById(id) as any
    if (el?.tomselect) el.tomselect.setValue(val, true); else if (el) el.value = val
  })

  const bd = document.getElementById('btn-delete'); if (bd) bd.style.display = 'block'
  renderPlayerList()
  await renderPlayerAttendanceTable(p.id)
  const cw = document.getElementById('player-notes-wrapper'); if (cw) cw.style.display = 'block'
  const tw = document.getElementById('player-timekeeper-notes-wrapper'); if (tw) tw.style.display = 'block'
  await loadPlayerNotes(p.id)
}

export async function renderPlayerAttendanceTable(playerId: number) {
  const container = document.getElementById('player-attendance-vertical'); if (!container) return
  let q = supabaseClient.from('attendance').select('*').eq('player_id', playerId)
  q = filterBySeason(q)
  const { data: att } = await q
  let html = '<table class="attendance-table" style="font-size:0.8em"><thead><tr><th>Этап</th>'
  for (let i = 1; i <= 12; i++) html += `<th>Т${i}</th>`
  html += '</tr></thead><tbody>'
  for (let stage = 1; stage <= 3; stage++) {
    html += `<tr><td>Э${stage}</td>`
    for (let t = 1; t <= 12; t++) {
      const globalStage = (t - 1) * 3 + stage
      const record = att?.find(a => a.tournament_number === globalStage)
      const status = record?.status || '-'
      const color = status === 'Пришел' ? 'var(--success-color)' : status === 'Не пришел' ? 'var(--danger-color)' : status === 'Отгул' ? 'var(--accent-color)' : '#555'
      const sym = status === 'Пришел' ? '✓' : status === 'Не пришел' ? '✗' : status === 'Отгул' ? 'О' : '-'
      html += `<td style="color:${color};font-weight:bold;padding:4px" title="${status}">${sym}</td>`
    }
    html += '</tr>'
  }
  html += '</tbody></table>'
  container.innerHTML = html
}

export function clearForm() {
  const s = document.getElementById('player-search-input') as HTMLInputElement; if (s) s.value = ''
  state.currentEditId = null
  const t = document.getElementById('form-title'); if (t) t.innerText = 'Новый боец'
  setVal('edit-player-id', '')
  ;['nickname','discord-id','kd','kda','points','speed-combat','penetration-combat','speed-combined','penetration-combined'].forEach(f => setVal('profile-' + f, ''))
  const sh = document.getElementById('profile-sledgehammer') as HTMLInputElement; if (sh) sh.checked = false
  ;['select-rifle','select-smg','select-sniper','select-pistol','select-machine-gun','select-shotgun','select-armor-combat','select-armor-combined','profile-status','profile-squad','profile-role'].forEach(id => {
    const el = document.getElementById(id) as any
    if (el?.tomselect) el.tomselect.clear(true); else if (el) el.value = ''
  })
  const bd = document.getElementById('btn-delete'); if (bd) bd.style.display = 'none'
  const cw = document.getElementById('player-notes-wrapper'); if (cw) cw.style.display = 'none'
  const tw = document.getElementById('player-timekeeper-notes-wrapper'); if (tw) tw.style.display = 'none'
  const av = document.getElementById('player-attendance-vertical'); if (av) av.innerHTML = ''
  renderPlayerList()
}

function setVal(id: string, val: string) { const el = document.getElementById(id); if (el) (el as HTMLInputElement).value = val }

export async function saveProfile() {
  const nick = (document.getElementById('profile-nickname') as HTMLInputElement).value.trim()
  if (!nick) return showToast('Введите ник!', 'error')
  const selectedSquad = (document.getElementById('profile-squad') as HTMLSelectElement).value
  const selectedRole = (document.getElementById('profile-role') as HTMLSelectElement).value

  if (selectedSquad && selectedRole) {
    const existing = state.allPlayers.find(x => x.squad === selectedSquad && x.role === selectedRole && x.id !== state.currentEditId)
    if (existing) await supabaseClient.from('players').update({ squad: null, role: null }).eq('id', existing.id)
  }

  const data: any = {
    nickname: nick, discord_id: (document.getElementById('profile-discord-id') as HTMLInputElement).value.trim(),
    kd: parseFloat((document.getElementById('profile-kd') as HTMLInputElement).value) || 0,
    kda: parseFloat((document.getElementById('profile-kda') as HTMLInputElement).value) || 0,
    points: parseInt((document.getElementById('profile-points') as HTMLInputElement).value) || 0,
    main_rifle: (document.getElementById('select-rifle') as HTMLSelectElement).value,
    main_smg: (document.getElementById('select-smg') as HTMLSelectElement).value,
    sniper: (document.getElementById('select-sniper') as HTMLSelectElement).value,
    secondary_pistol: (document.getElementById('select-pistol') as HTMLSelectElement).value,
    armor_combat: (document.getElementById('select-armor-combat') as HTMLSelectElement).value,
    armor_combined: (document.getElementById('select-armor-combined') as HTMLSelectElement).value,
    machine_gun: (document.getElementById('select-machine-gun') as HTMLSelectElement).value,
    shotgun: (document.getElementById('select-shotgun') as HTMLSelectElement).value,
    has_sledgehammer: (document.getElementById('profile-sledgehammer') as HTMLInputElement).checked,
    speed_combat: parseInt((document.getElementById('profile-speed-combat') as HTMLInputElement).value) || 0,
    penetration_combat: parseInt((document.getElementById('profile-penetration-combat') as HTMLInputElement).value) || 0,
    speed_combined: parseInt((document.getElementById('profile-speed-combined') as HTMLInputElement).value) || 0,
    penetration_combined: parseInt((document.getElementById('profile-penetration-combined') as HTMLInputElement).value) || 0,
    status: (document.getElementById('profile-status') as HTMLSelectElement).value,
    squad: selectedSquad || null, role: selectedRole || null,
    season_id: (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId,
  }

  let error: any
  if (state.currentEditId) { const res = await supabaseClient.from('players').update(data).eq('id', state.currentEditId); error = res.error }
  else { const res = await supabaseClient.from('players').insert([data]); error = res.error }

  if (error) showToast('Ошибка: ' + error.message, 'error')
  else { showToast('Сохранено!', 'success'); await (await import('./data')).loadAllData(); clearForm() }
}

export async function deletePlayer() {
  if (!state.currentEditId || !confirm('Удалить?')) return
  const { error } = await supabaseClient.from('players').delete().eq('id', state.currentEditId)
  if (error) showToast('Ошибка', 'error')
  else { showToast('Удален', 'success'); await (await import('./data')).loadAllData(); clearForm() }
}

export async function loadMyProfile(player: Player) {
  if (!player) return
  const c = document.getElementById('my-profile-content'); if (c) c.style.display = 'block'
  setTxt('my-kd', player.kd || 0); setTxt('my-kda', player.kda || 0); setTxt('my-points', player.points || 0)
  setTxt('my-squad', player.squad ? `${player.squad} (${player.role})` : 'Не в отряде')
  const statusEl = document.getElementById('my-status')
  if (statusEl) {
    statusEl.innerText = player.status || 'в клане'
    statusEl.style.color = player.status === 'кикнут' ? 'var(--danger-color)' : player.status === 'в обработке' ? 'var(--accent-color)' : 'var(--success-color)'
  }

  let qMatches = supabaseClient.from('clan_matches').select('*').order('stage_number', { ascending: true, nullsFirst: false })
  qMatches = filterBySeason(qMatches)
  const { data: matches } = await qMatches
  let totalGears = 0, totalRating = 1000
  matches?.forEach(match => {
    const cScore = match.clan_score || 0, eScore = match.enemy_points || 0
    const currentTier = getTierData(totalRating)
    if (match.gears_earned !== null && match.gears_earned !== undefined) totalGears += match.gears_earned
    else {
      if (cScore > eScore) totalGears += currentTier.winGears
      else if (cScore < eScore && cScore >= eScore * 0.2) totalGears += currentTier.lossGears
    }
    if (cScore > eScore) totalRating += 50
    else if (cScore < eScore) totalRating -= 50
  })
  setTxt('my-gears', totalGears)

  const attContainer = document.getElementById('my-attendance-table')
  let q = supabaseClient.from('attendance').select('*').eq('player_id', player.id)
  q = filterBySeason(q)
  const { data: att } = await q
  let html = '<table class="attendance-table" style="font-size:0.85em"><thead><tr><th>Турнир</th><th>Э1</th><th>Э2</th><th>Э3</th></tr></thead><tbody>'
  const maxT = Math.max(3, ...(att || []).map(a => Math.ceil(a.tournament_number / 3)))
  for (let t = 1; t <= maxT; t++) {
    html += `<tr><td>Турнир ${t}</td>`
    for (let st = 1; st <= 3; st++) {
      const globalStage = (t - 1) * 3 + st
      const record = att?.find(a => a.tournament_number === globalStage)
      const status = record?.status || '-'
      const color = status === 'Пришел' ? 'var(--success-color)' : status === 'Не пришел' ? 'var(--danger-color)' : status === 'Отгул' ? 'var(--accent-color)' : '#555'
      const sym = status === 'Пришел' ? '✓' : status === 'Не пришел' ? '✗' : status === 'Отгул' ? 'О' : '-'
      html += `<td style="color:${color};font-weight:bold" title="${status}">${sym}</td>`
    }
    html += '</tr>'
  }
  html += '</tbody></table>'
  if (attContainer) attContainer.innerHTML = att?.length ? html : '<div style="color:var(--text-muted);text-align:center;padding:10px">Нет данных о посещаемости</div>'
}

function setTxt(id: string, val: any) { const el = document.getElementById(id); if (el) el.innerText = val }

export async function loadPlayerNotes(playerId: number) {
  const { data: notes, error } = await supabaseClient.from('player_notes').select('*').eq('player_id', playerId).order('created_at', { ascending: false })
  const coachList = document.getElementById('player-notes-list'), tkList = document.getElementById('player-timekeeper-notes-list')
  if (!coachList || !tkList) return
  if (error) { coachList.innerHTML = 'Ошибка'; tkList.innerHTML = ''; return }
  const coachNotes = (notes || []).filter(n => n.note_type === 'coach'), tkNotes = (notes || []).filter(n => n.note_type === 'timekeeper')
  const render = (arr: any[]) => arr.length === 0 ? 'Нет заметок' : arr.map(n => `<div style="background:var(--card-bg);border:1px solid var(--border-color);border-radius:4px;padding:8px 10px;margin-bottom:6px;font-size:0.9em;display:flex;justify-content:space-between;align-items:center"><div>${escapeHtml(n.content)}</div><button class="btn btn-danger" style="padding:2px 8px;font-size:0.8em" onclick="window.deletePlayerNote(${n.id}, ${playerId})">✕</button></div>`).join('')
  coachList.innerHTML = render(coachNotes); tkList.innerHTML = render(tkNotes)
}

export async function addPlayerNote(type: 'coach' | 'timekeeper') {
  if (!state.currentEditId) return showToast('Выберите игрока', 'error')
  const inputId = type === 'coach' ? 'player-note-input' : 'player-timekeeper-note-input'
  const content = (document.getElementById(inputId) as HTMLTextAreaElement).value.trim(); if (!content) return
  await supabaseClient.from('player_notes').insert([{ player_id: state.currentEditId, note_type: type, content }])
  ;(document.getElementById(inputId) as HTMLTextAreaElement).value = ''
  showToast('Добавлено', 'success')
  await (await import('./data')).loadAllData()
  await loadPlayerNotes(state.currentEditId)
}

export async function deletePlayerNote(noteId: number, playerId: number) {
  if (!confirm('Удалить?')) return
  await supabaseClient.from('player_notes').delete().eq('id', noteId)
  await (await import('./data')).loadAllData()
  await loadPlayerNotes(playerId)
}

// ===== ТОПЫ: данные только из загруженных скриншотов =====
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
