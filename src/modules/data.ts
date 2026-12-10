import { supabaseClient } from '../lib/supabase'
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
    ;(await import('./profile')).renderTops()
    ;(await import('./profile')).renderPlayerList()
    ;(await import('./profile')).fillPlayerSelects()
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
