import { supabaseClient } from '../lib/supabase'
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
