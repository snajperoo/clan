import { supabaseClient } from '../lib/supabase'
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
