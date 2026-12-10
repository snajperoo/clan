import { state, ADMIN_SECRET_CODE } from '../state/global'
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
    loadAllData().then(async () => {
      const profile = await import('./profile')
      profile.renderPlayerList()
      profile.fillPlayerSelects()
    })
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
