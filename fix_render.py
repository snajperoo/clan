import os

ROOT = r"C:\clan-site-v3"

# Исправить data.ts — добавить вызовы render после загрузки
data_path = os.path.join(ROOT, "src/modules/data.ts")
with open(data_path, "r", encoding="utf-8") as f:
    content = f.read()

# Найти блок if (players) и добавить вызовы
old = """  if (players) {
    state.allPlayers = players
    state.activePlayers = players.filter(p => !p.status || p.status === 'в клане')
  }"""

new = """  if (players) {
    state.allPlayers = players
    state.activePlayers = players.filter(p => !p.status || p.status === 'в клане')
    ;(await import('./profile')).renderTops()
    ;(await import('./profile')).renderPlayerList()
    ;(await import('./profile')).fillPlayerSelects()
  }"""

content = content.replace(old, new)

with open(data_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed: src/modules/data.ts")
print("\nТеперь выполни:")
print("  git add .")
print("  git commit -m 'fix: call render after load'")
print("  git push")