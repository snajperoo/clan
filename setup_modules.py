import os

ROOT = r"C:\clan-site-v3"

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  OK: {path}")

print("=== Модули часть 1 ===\n")

# ========== src/modules/seasons.ts ==========
write("src/modules/seasons.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { showToast } from '../utils/ui'

export async function loadSeasons() {
  const { data, error } = await supabaseClient.from('seasons').select('*').order('id')
  const sel = document.getElementById('season-selector') as HTMLSelectElement
  if (!sel) return
  if (error || !data || data.length === 0) {
    sel.innerHTML = '<option value="all">Все время</option>'
    state.activeSeasonId = 'all'
    return
  }
  state.allSeasons = data
  sel.innerHTML = ''
  const optAll = document.createElement('option')
  optAll.value = 'all'; optAll.textContent = 'Все время'
  sel.appendChild(optAll)
  state.allSeasons.forEach(s => {
    const opt = document.createElement('option')
    opt.value = String(s.id); opt.textContent = s.name
    if (s.is_active) { opt.selected = true; state.activeSeasonId = s.id }
    sel.appendChild(opt)
  })
  if (!state.activeSeasonId) {
    if (state.allSeasons.length > 0) { state.activeSeasonId = state.allSeasons[0].id; sel.value = String(state.activeSeasonId) }
    else state.activeSeasonId = 'all'
  }
}

export function switchViewingSeason(val: string) {
  state.activeSeasonId = val === 'all' ? 'all' : parseInt(val)
}

export function filterBySeason(query: any): any {
  if (state.activeSeasonId === 'all' || !state.activeSeasonId) return query
  return query.eq('season_id', state.activeSeasonId)
}

export function openSeasonModal() {
  const i = document.getElementById('new-season-name') as HTMLInputElement
  if (i) i.value = ''
  const m = document.getElementById('season-modal')
  if (m) m.style.display = 'flex'
}

export async function createSeason() {
  const i = document.getElementById('new-season-name') as HTMLInputElement
  const name = i?.value.trim()
  if (!name) return showToast('Введите название', 'error')
  await supabaseClient.from('seasons').update({ is_active: false }).neq('id', 0)
  const { data } = await supabaseClient.from('seasons').insert([{ name, is_active: true }]).select().single()
  if (data) {
    const m = document.getElementById('season-modal')
    if (m) m.style.display = 'none'
    showToast('Сезон создан!', 'success')
    await loadSeasons()
  }
}
''')

# ========== src/modules/data.ts ==========
write("src/modules/data.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'
import { initSearchableSelect } from '../utils/ui'
import type { Weapon, ArmorItem } from '../types/database'

export async function loadSquadConfig() {
  const { data } = await supabaseClient.from('clan_settings').select('value').eq('key', 'squads').maybeSingle()
  if (data?.value && Array.isArray(data.value) && data.value.length === 6) {
    state.SQUADS_CONFIG.forEach((sq, i) => { sq.name = data.value[i] })
  }
}

export async function loadAllData() {
  await loadSquadConfig()
  populateProfileDropdowns()

  let q = supabaseClient.from('players').select('*').order('kd', { ascending: false })
  q = filterBySeason(q)
  const { data: players } = await q
  if (players) {
    state.allPlayers = players
    state.activePlayers = players.filter(p => !p.status || p.status === 'в клане')
  }

  const { data: notesData } = await supabaseClient.from('player_notes').select('*')
  if (notesData) state.allNotes = notesData

  const loadWeap = async (table: string, selId: string, vetName: string) => {
    const { data } = await supabaseClient.from(table).select('name').order('name')
    const sel = document.getElementById(selId) as HTMLSelectElement
    if (!sel) return
    sel.innerHTML = '<option value="">-- Выберите --</option>'
    ;(data as Weapon[] | null)?.forEach(i => {
      const o = document.createElement('option'); o.value = i.name; o.textContent = i.name; sel.appendChild(o)
    })
    const v = document.createElement('option'); v.value = vetName; v.textContent = vetName; v.style.color = 'var(--accent-color)'; sel.appendChild(v)
  }
  await loadWeap('assault_rifles', 'select-rifle', 'Ветеранское')
  await loadWeap('smgs', 'select-smg', 'Ветеранское')
  await loadWeap('pistols', 'select-pistol', 'Ветеранское')
  await loadWeap('snipers', 'select-sniper', 'Ветеранское')
  await loadWeap('machine_guns', 'select-machine-gun', 'Ветеранское')
  await loadWeap('shotguns', 'select-shotgun', 'Ветеранское')

  const { data: armorItems } = await supabaseClient.from('armor').select('name, type').order('name')
  const fillArmor = (selId: string, typeFilter: string) => {
    const sel = document.getElementById(selId) as HTMLSelectElement
    if (!sel) return
    sel.innerHTML = '<option value="">-- Выберите --</option>'
    ;(armorItems as ArmorItem[] | null)?.filter(i => (i.type || 'combat') === typeFilter).forEach(i => {
      const o = document.createElement('option'); o.value = i.name; o.textContent = i.name; sel.appendChild(o)
    })
    const v = document.createElement('option'); v.value = 'Ветеранская'; v.textContent = 'Ветеранская'; v.style.color = 'var(--danger-color)'; sel.appendChild(v)
  }
  fillArmor('select-armor-combat', 'combat')
  fillArmor('select-armor-combined', 'combined')

  ;['select-rifle','select-smg','select-sniper','select-pistol','select-machine-gun','select-shotgun','select-armor-combat','select-armor-combined','profile-squad','profile-role','profile-status','fine-player'].forEach(id => initSearchableSelect(id))
}

function populateProfileDropdowns() {
  const squadSelect = document.getElementById('profile-squad') as HTMLSelectElement
  const roleSelect = document.getElementById('profile-role') as HTMLSelectElement
  if (!squadSelect || !roleSelect) return
  if ((squadSelect as any).tomselect) (squadSelect as any).tomselect.destroy()
  if ((roleSelect as any).tomselect) (roleSelect as any).tomselect.destroy()
  squadSelect.innerHTML = '<option value="">-- Без отряда --</option>'
  state.SQUADS_CONFIG.forEach(sq => { squadSelect.innerHTML += `<option value="${sq.name}">${sq.name}</option>` })
  roleSelect.innerHTML = '<option value="">-- Без роли --</option>'
  state.SQUADS_CONFIG[0].roles.forEach(r => { roleSelect.innerHTML += `<option value="${r}">${r}</option>` })
}

export function setupRealtimeSync(loadAllData: () => Promise<void>, initDragAndDrop: () => void, loadAttendance: () => Promise<void>, loadAllMissed: () => Promise<void>, loadMatchStats: () => Promise<void>, loadMatchHistory: () => Promise<void>, loadCalendar: () => Promise<void>, loadAnalytics: () => Promise<void>) {
  supabaseClient.channel('schema-db-changes').on('postgres_changes', { event: '*', schema: 'public' }, () => {
    loadAllData().then(() => {
      if (document.getElementById('tab-roster')?.classList.contains('active')) initDragAndDrop()
      if (document.getElementById('tab-attendance')?.classList.contains('active')) loadAttendance()
      if (document.getElementById('tab-missed')?.classList.contains('active')) loadAllMissed()
      if (document.getElementById('tab-stats')?.classList.contains('active')) loadMatchStats()
      if (document.getElementById('tab-history')?.classList.contains('active')) loadMatchHistory()
      if (document.getElementById('tab-calendar')?.classList.contains('active')) loadCalendar()
      if (document.getElementById('tab-analytics')?.classList.contains('active')) loadAnalytics()
    })
  }).subscribe()
}
''')

# ========== src/modules/auth.ts ==========
write("src/modules/auth.ts", r'''import { state, ADMIN_SECRET_CODE } from '../state/global'
import { showToast } from '../utils/ui'
import type { Player } from '../types/database'

export function checkLogin(loadAllData: () => Promise<void>, loadMyProfile: (p: Player) => Promise<void>) {
  const input = document.getElementById('login-input') as HTMLInputElement
  if (!input) return
  const value = input.value.trim()
  if (!value) return

  if (value === ADMIN_SECRET_CODE) {
    state.isAdmin = true
    document.body.classList.add('is-admin')
    const m = document.getElementById('login-modal'); if (m) m.style.display = 'none'
    const lb = document.getElementById('logout-btn'); if (lb) lb.style.display = 'flex'
    loadAllData()
    showToast('Вход выполнен', 'info')
  } else {
    const player = state.allPlayers.find(p => p.nickname?.toLowerCase() === value.toLowerCase())
    if (player) {
      const m = document.getElementById('login-modal'); if (m) m.style.display = 'none'
      const lb = document.getElementById('logout-btn'); if (lb) lb.style.display = 'flex'
      loadAllData().then(() => loadMyProfile(player))
      showToast('Успешный вход', 'success')
    } else {
      const e = document.getElementById('login-error'); if (e) e.innerText = 'Игрок с таким ником не найден.'
    }
  }
}

export function logout() { location.reload() }
''')

# ========== src/modules/backups.ts ==========
write("src/modules/backups.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state, BACKUP_TABLES, BACKUP_RETENTION } from '../state/global'
import { showToast } from '../utils/ui'

export async function exportBackup() {
  showToast('Создание бэкапа...', 'info')
  const backup: Record<string, any[]> = {}
  for (const t of BACKUP_TABLES) { const { data } = await supabaseClient.from(t).select('*'); backup[t] = data || [] }
  const blob = new Blob([JSON.stringify(backup, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a'); a.href = url; a.download = `backup_clan_${new Date().toISOString().slice(0, 10)}.json`; a.click()
  URL.revokeObjectURL(url)
  showToast('Бэкап скачан', 'success')
}

export function importBackup(input: HTMLInputElement) {
  const file = input.files?.[0]; if (!file) return
  const reader = new FileReader()
  reader.onload = async e => {
    try {
      const data = JSON.parse(e.target?.result as string)
      if (!confirm('Вы уверены? Текущие данные будут перезаписаны.')) return
      showToast('Восстановление...', 'info')
      for (const [table, rows] of Object.entries(data)) if (rows && (rows as any[]).length > 0) await supabaseClient.from(table).upsert(rows as any[])
      showToast('Данные восстановлены!', 'success'); location.reload()
    } catch (err: any) { showToast('Ошибка JSON: ' + err.message, 'error') }
  }
  reader.readAsText(file)
}

export async function createAutoBackup(silent = false): Promise<boolean> {
  if (!silent) showToast('Создание бэкапа в БД...', 'info')
  const data: Record<string, any[]> = {}
  for (const t of BACKUP_TABLES) { const { data: rows, error } = await supabaseClient.from(t).select('*'); if (error) return false; data[t] = rows || [] }
  const sizeBytes = new Blob([JSON.stringify(data)]).size
  const { error } = await supabaseClient.from('backups').insert([{ data, size_bytes: sizeBytes }])
  if (error) return false
  const { data: all } = await supabaseClient.from('backups').select('id').order('created_at', { ascending: false })
  if (all && all.length > BACKUP_RETENTION) await supabaseClient.from('backups').delete().in('id', all.slice(BACKUP_RETENTION).map(b => b.id))
  return true
}

export async function checkAndBackupIfStale() {
  try {
    const { data } = await supabaseClient.from('backups').select('created_at').order('created_at', { ascending: false }).limit(1)
    if (!data || data.length === 0) { await createAutoBackup(true); return }
    if ((Date.now() - new Date(data[0].created_at).getTime()) / 60000 > 90) await createAutoBackup(true)
  } catch (e) { console.error('checkAndBackupIfStale:', e) }
}

export async function restoreFromDB() {
  if (!state.isAdmin) return showToast('Нужен вход админа', 'error')
  const { data: backups, error } = await supabaseClient.from('backups').select('id, created_at, size_bytes').order('created_at', { ascending: false })
  if (error) return showToast('Ошибка: ' + error.message, 'error')
  if (!backups?.length) return showToast('Бэкапов нет', 'info')
  const list = backups.map((b, i) => `${i + 1}. ${new Date(b.created_at).toLocaleString('ru-RU')} — ${(b.size_bytes / 1024).toFixed(1)} КБ`).join('\n')
  const choice = prompt('Выберите бэкап (номер):\n\n' + list); if (!choice) return
  const idx = parseInt(choice) - 1; if (isNaN(idx) || !backups[idx]) return showToast('Неверный номер', 'error')
  if (!confirm(`Восстановить бэкап от ${new Date(backups[idx].created_at).toLocaleString('ru-RU')}?`)) return
  showToast('Восстановление...', 'info')
  const { data: backup } = await supabaseClient.from('backups').select('data').eq('id', backups[idx].id).single()
  if (!backup) return showToast('Ошибка чтения', 'error')
  for (const [table, rows] of Object.entries(backup.data)) if (Array.isArray(rows) && rows.length > 0) await supabaseClient.from(table).upsert(rows)
  showToast('Восстановлено!', 'success'); setTimeout(() => location.reload(), 1200)
}
''')

# ========== src/modules/profile.ts ==========
write("src/modules/profile.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state, STATUS_PRIORITY } from '../state/global'
import { filterBySeason } from './seasons'
import { showToast, initSearchableSelect, escapeHtml } from '../utils/ui'
import { getTierData } from '../config/tiers'
import type { Player } from '../types/database'

export function renderTops() {
  const loading = document.getElementById('loading-tops'); if (loading) loading.style.display = 'none'
  const table = document.getElementById('table-tops'); if (table) table.style.display = 'block'
  const tbody = document.getElementById('players-table-body'); if (!tbody) return

  const sorted = [...state.activePlayers].sort((a, b) => {
    const va: any = a[state.currentSortColumn as keyof Player] ?? ''
    const vb: any = b[state.currentSortColumn as keyof Player] ?? ''
    if (typeof va === 'string' && typeof vb === 'string') return state.currentSortDirection === 'asc' ? va.localeCompare(vb) : vb.localeCompare(va)
    return state.currentSortDirection === 'asc' ? (parseFloat(va) || 0) - (parseFloat(vb) || 0) : (parseFloat(vb) || 0) - (parseFloat(va) || 0)
  })

  if (sorted.length === 0) { tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; color:var(--text-muted)">Нет данных за этот период</td></tr>'; return }
  tbody.innerHTML = sorted.map((p, i) => `<tr><td>#${i + 1}</td><td><strong>${escapeHtml(p.nickname)}</strong></td><td>${p.kd}</td><td>${p.kda}</td><td style="color:var(--accent-color);font-weight:bold">${p.points}</td></tr>`).join('')
}

export function sortTops(column: string) {
  if (state.currentSortColumn === column) state.currentSortDirection = state.currentSortDirection === 'asc' ? 'desc' : 'asc'
  else { state.currentSortColumn = column; state.currentSortDirection = 'desc' }
  renderTops()
}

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
''')

# ========== src/modules/roster.ts ==========
write("src/modules/roster.ts", r'''import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { showToast, escapeHtml } from '../utils/ui'

export function initDragAndDrop(filterText = '') {
  const board = document.getElementById('roster-board'); if (!board) return; board.innerHTML = ''
  state.SQUADS_CONFIG.forEach(sq => {
    const card = document.createElement('div'); card.className = 'squad-card'; let rH = ''
    sq.roles.forEach(role => {
      const a = state.activePlayers.find(p => p.squad === sq.name && p.role === role)
      const n = a ? `<span style="cursor:pointer;color:var(--accent-color);text-decoration:underline" onclick="event.stopPropagation();window.goToPlayerProfile(${a.id})">${escapeHtml(a.nickname)}</span>` : 'Свободно'
      const c = a ? 'player-name' : 'empty-slot', id = a ? a.id : ''
      const rB = a && state.isAdmin ? `<button class="btn btn-danger" style="padding:2px 5px;font-size:0.75em;margin-left:5px" onclick="event.stopPropagation();window.removeFromSquad(${a.id})">➖</button>` : ''
      const displayRole = role.replace(' 1', '').replace(' 2', '').replace(' 3', '')
      rH += `<div class="role-slot" data-squad="${sq.name}" data-role="${role}" data-player-id="${id}" ondragover="event.preventDefault();this.classList.add('drag-over')" ondragleave="this.classList.remove('drag-over')" ondrop="window.handleDrop(event, this)"><span>${displayRole}</span><span class="${c}">${n} ${rB}</span></div>`
    })
    card.innerHTML = `<div class="squad-title">${sq.name}</div>${rH}`; board.appendChild(card)
  })

  const freeList = document.getElementById('free-players-list'); if (!freeList) return; freeList.innerHTML = ''
  freeList.ondragover = e => e.preventDefault()
  freeList.ondrop = async e => {
    e.preventDefault(); if (!state.isAdmin) return
    const id = e.dataTransfer.getData('text/plain')
    if (id) { await supabaseClient.from('players').update({ squad: null, role: null }).eq('id', id); await (await import('./data')).loadAllData(); initDragAndDrop() }
  }

  const searchLower = filterText.toLowerCase().trim()
  const free = state.activePlayers.filter(p => !p.squad && p.nickname.toLowerCase().includes(searchLower))
  free.forEach(p => {
    const i = document.createElement('div'); i.className = 'free-player-item'; i.draggable = state.isAdmin
    i.ondragstart = e => { e.dataTransfer.setData('text/plain', String(p.id)); i.classList.add('dragging') }
    i.ondragend = () => i.classList.remove('dragging')
    i.innerHTML = `<span>${escapeHtml(p.nickname)}</span>`; freeList.appendChild(i)
  })
}

export async function handleDrop(event: DragEvent, slot: HTMLElement) {
  event.preventDefault(); slot.classList.remove('drag-over'); if (!state.isAdmin) return
  const id = parseInt(event.dataTransfer?.getData('text/plain') || '0')
  const sq = slot.dataset.squad!, role = slot.dataset.role!, ex = slot.dataset.playerId ? parseInt(slot.dataset.playerId) : null
  if (!id) return
  try {
    if (ex && ex !== id) await supabaseClient.from('players').update({ squad: null, role: null }).eq('id', ex)
    await supabaseClient.from('players').update({ squad: null, role: null }).eq('id', id)
    const { error } = await supabaseClient.from('players').update({ squad: sq, role }).eq('id', id)
    if (error) throw error
    showToast('Перемещен', 'success'); await (await import('./data')).loadAllData(); initDragAndDrop()
  } catch { showToast('Ошибка', 'error'); await (await import('./data')).loadAllData(); initDragAndDrop() }
}

export async function removeFromSquad(id: number) {
  if (!state.isAdmin || !confirm('Убрать?')) return
  await supabaseClient.from('players').update({ squad: null, role: null }).eq('id', id)
  await (await import('./data')).loadAllData(); initDragAndDrop()
}

export function openSquadNamesModal() {
  if (!state.isAdmin) return
  const container = document.getElementById('squad-names-inputs'); if (!container) return; container.innerHTML = ''
  state.SQUADS_CONFIG.forEach((sq, i) => { container.innerHTML += `<div class="form-group"><label>Отряд ${i + 1}</label><input type="text" id="squad-name-input-${i}" value="${sq.name}"></div>` })
  const m = document.getElementById('squad-names-modal'); if (m) m.style.display = 'flex'
}

export async function saveSquadNames() {
  if (!state.isAdmin) return
  let changed = false; const changes: { old: string; new: string }[] = []; const uniqueNames = new Set<string>(); const newNamesArray: string[] = []
  for (let i = 0; i < state.SQUADS_CONFIG.length; i++) {
    const inputVal = (document.getElementById(`squad-name-input-${i}`) as HTMLInputElement).value.trim()
    if (!inputVal) return showToast('Пустое имя', 'error')
    if (uniqueNames.has(inputVal)) return showToast('Совпадение имен', 'error')
    uniqueNames.add(inputVal); newNamesArray.push(inputVal)
    if (inputVal !== state.SQUADS_CONFIG[i].name) { changes.push({ old: state.SQUADS_CONFIG[i].name, new: inputVal }); state.SQUADS_CONFIG[i].name = inputVal; changed = true }
  }
  if (changed) {
    const m = document.getElementById('squad-names-modal'); if (m) m.style.display = 'none'
    try {
      await supabaseClient.from('clan_settings').upsert({ key: 'squads', value: newNamesArray })
      for (const ch of changes) await supabaseClient.from('players').update({ squad: ch.new }).eq('squad', ch.old)
      await (await import('./data')).loadAllData(); initDragAndDrop()
      showToast('Названия обновлены!', 'success')
    } catch (err: any) { showToast('Ошибка: ' + err.message, 'error') }
  } else { const m = document.getElementById('squad-names-modal'); if (m) m.style.display = 'none' }
}

export async function clearAllSquads() {
  if (!state.isAdmin || !confirm('Очистить состав?')) return
  try {
    await supabaseClient.from('players').update({ squad: null, role: null }).neq('id', 0)
    showToast('Состав очищен', 'success'); await (await import('./data')).loadAllData(); initDragAndDrop()
  } catch (err: any) { showToast('Ошибка: ' + err.message, 'error') }
}
''')

print("\n=== Модули часть 1 готовы! ===")
print("Запускай: python setup_modules2.py")