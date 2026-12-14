import os

ROOT = r"C:\clan-site-v3"
history_path = os.path.join(ROOT, "src/modules/history.ts")

with open(history_path, "r", encoding="utf-8") as f:
    content = f.read()

# Заменяем getAttribute('value') на .value для input элементов
old_save = '''export async function saveMatchEdit() {
  if (!state.isAdmin) return
  const id = Number(document.getElementById('edit-match-id').getAttribute('value'))
  if (!id) { showToast('ID матча не найден', 'error'); return }

  const date = document.getElementById('edit-match-date').getAttribute('value') || ''
  const stage = document.getElementById('edit-match-stage').getAttribute('value')
  const enemy = document.getElementById('edit-match-enemy').getAttribute('value') || ''
  const map = document.getElementById('edit-match-map').getAttribute('value') || ''
  const clanScore = document.getElementById('edit-match-clan-score').getAttribute('value')
  const enemyScore = document.getElementById('edit-match-enemy-score').getAttribute('value')
  const gears = document.getElementById('edit-match-gears').getAttribute('value')

  const update: any = {
    match_date: date,
    enemy_name: enemy,
    map_name: map,
    clan_score: clanScore === '' ? 0 : Number(clanScore),
    enemy_points: enemyScore === '' ? 0 : Number(enemyScore),
  }

  if (stage !== '') update.stage_number = Number(stage)
  if (gears !== '') update.gears_earned = Number(gears)
  else update.gears_earned = null

  const { error } = await supabaseClient.from('clan_matches').update(update).eq('id', id)
  if (error) { showToast('Ошибка: ' + error.message, 'error'); return }

  showToast('Сохранено', 'success')
  closeMatchEdit()
  loadMatchHistory()
}'''

new_save = '''export async function saveMatchEdit() {
  if (!state.isAdmin) return
  const idEl = document.getElementById('edit-match-id') as HTMLInputElement
  const id = Number(idEl.value)
  if (!id) { showToast('ID матча не найден', 'error'); return }

  const date = (document.getElementById('edit-match-date') as HTMLInputElement).value || ''
  const stage = (document.getElementById('edit-match-stage') as HTMLInputElement).value
  const enemy = (document.getElementById('edit-match-enemy') as HTMLInputElement).value || ''
  const map = (document.getElementById('edit-match-map') as HTMLInputElement).value || ''
  const clanScore = (document.getElementById('edit-match-clan-score') as HTMLInputElement).value
  const enemyScore = (document.getElementById('edit-match-enemy-score') as HTMLInputElement).value
  const gears = (document.getElementById('edit-match-gears') as HTMLInputElement).value

  const update: any = {
    match_date: date,
    enemy_name: enemy,
    map_name: map,
    clan_score: clanScore === '' ? 0 : Number(clanScore),
    enemy_points: enemyScore === '' ? 0 : Number(enemyScore),
  }

  if (stage !== '') update.stage_number = Number(stage)
  if (gears !== '') update.gears_earned = Number(gears)
  else update.gears_earned = null

  const { error } = await supabaseClient.from('clan_matches').update(update).eq('id', id)
  if (error) { showToast('Ошибка: ' + error.message, 'error'); return }

  showToast('Сохранено', 'success')
  closeMatchEdit()
  await loadMatchHistory()
}'''

if old_save in content:
    content = content.replace(old_save, new_save)
    print("✓ saveMatchEdit исправлен: getAttribute → .value")
else:
    print("⚠️ Паттерн не найден, пробуем частичную замену...")
    content = content.replace("getAttribute('value')", ".value")
    print("✓ Все getAttribute('value') заменены на .value")

# Также исправляем openMatchEdit и deleteMatchFromModal
content = content.replace(
    "document.getElementById('edit-match-id').setAttribute('value', String(match.id))",
    "(document.getElementById('edit-match-id') as HTMLInputElement).value = String(match.id)"
)
content = content.replace(
    "document.getElementById('edit-match-date').setAttribute('value', match.match_date || '')",
    "(document.getElementById('edit-match-date') as HTMLInputElement).value = match.match_date || ''"
)
content = content.replace(
    "document.getElementById('edit-match-stage').setAttribute('value', String(match.stage_number ?? ''))",
    "(document.getElementById('edit-match-stage') as HTMLInputElement).value = String(match.stage_number ?? '')"
)
content = content.replace(
    "document.getElementById('edit-match-enemy').setAttribute('value', match.enemy_name || '')",
    "(document.getElementById('edit-match-enemy') as HTMLInputElement).value = match.enemy_name || ''"
)
content = content.replace(
    "document.getElementById('edit-match-map').setAttribute('value', match.map_name || '')",
    "(document.getElementById('edit-match-map') as HTMLInputElement).value = match.map_name || ''"
)
content = content.replace(
    "document.getElementById('edit-match-clan-score').setAttribute('value', String(match.clan_score || 0))",
    "(document.getElementById('edit-match-clan-score') as HTMLInputElement).value = String(match.clan_score || 0)"
)
content = content.replace(
    "document.getElementById('edit-match-enemy-score').setAttribute('value', String(match.enemy_points || 0))",
    "(document.getElementById('edit-match-enemy-score') as HTMLInputElement).value = String(match.enemy_points || 0)"
)
content = content.replace(
    "document.getElementById('edit-match-gears').setAttribute('value', match.gears_earned !== null ? String(match.gears_earned) : '')",
    "(document.getElementById('edit-match-gears') as HTMLInputElement).value = match.gears_earned !== null ? String(match.gears_earned) : ''"
)

# Исправляем deleteMatchFromModal
content = content.replace(
    "const id = Number(document.getElementById('edit-match-id').getAttribute('value'))",
    "const id = Number((document.getElementById('edit-match-id') as HTMLInputElement).value)"
)

with open(history_path, "w", encoding="utf-8") as f:
    f.write(content)

print("✓ Все setAttribute/getAttribute заменены на .value")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: use .value instead of getAttribute'")
print("  git push")