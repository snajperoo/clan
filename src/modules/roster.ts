import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { showToast, escapeHtml } from '../utils/ui'

export function initDragAndDrop(filterText = '') {
  console.log('initDragAndDrop called, players:', state.activePlayers.length, 'squads:', state.SQUADS_CONFIG.length);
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
