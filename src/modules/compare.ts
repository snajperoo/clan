import TomSelect from 'tom-select'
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
  new TomSelect(select, { create: false, sortField: [{ field: 'text', direction: 'asc' }], maxItems: 4, plugins: ['remove_button'], onChange: () => renderComparison() })
  new TomSelect(periodSelect, { create: false, sortField: [{ field: 'text', direction: 'asc' }], onChange: () => renderComparison() })
}

export function renderComparison() {
  const selectEl = document.getElementById('compare-players') as any
  const container = document.getElementById('compare-results'); if (!selectEl?.tomselect || !container) return
  const selectedIds = Array.from(selectEl.tomselect.getValue() as string[])
  if (selectedIds.length < 2) { container.innerHTML = '<div style="text-align:center;padding:20px">Выберите двух</div>'; return }
  const players = selectedIds.map(id => state.allPlayers.find(p => String(p.id) === String(id))).filter(Boolean)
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
        const numVal = parseFloat(String(val)) || 0
        const isWinner = numVal === bestVal && players.filter(x => (parseFloat(String(x[stat.key as any])) || 0) === bestVal).length < players.length
        tbody += `<td class="${isWinner ? 'compare-winner' : ''}">${val || '-'}</td>`
      } else tbody += `<td>${val || '-'}</td>`
    })
    tbody += '</tr>'
  })
  tbody += '</tbody>'
  container.innerHTML = `<table class="compare-table">${thead}${tbody}</table>`
}
