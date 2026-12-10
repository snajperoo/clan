import os

ROOT = r"C:\clan-site-v3"

# 1. Исправить compare.ts — привести id к числу
compare_path = os.path.join(ROOT, "src/modules/compare.ts")
with open(compare_path, "r", encoding="utf-8") as f:
    content = f.read()

# Заменить p.id == id на String(p.id) == String(id)
content = content.replace(
    "const players = selectedIds.map(id => state.allPlayers.find(p => p.id == id)).filter(Boolean)",
    "const players = selectedIds.map(id => state.allPlayers.find(p => String(p.id) === String(id))).filter(Boolean)"
)

with open(compare_path, "w", encoding="utf-8") as f:
    f.write(content)
print("Fixed: src/modules/compare.ts")

# 2. Исправить ui.ts — убрать dropdownDirection или привести к any
ui_path = os.path.join(ROOT, "src/utils/ui.ts")
with open(ui_path, "r", encoding="utf-8") as f:
    content = f.read()

# Заменить dropdownDirection на (dropdownDirection: direction as any)
content = content.replace(
    "new TomSelect(el, { create: false, sortField: [{ field: 'text', direction: 'asc' }], maxItems: 1, dropdownDirection: direction })",
    "new TomSelect(el, { create: false, sortField: [{ field: 'text', direction: 'asc' }], maxItems: 1, dropdownDirection: direction } as any)"
)

with open(ui_path, "w", encoding="utf-8") as f:
    f.write(content)
print("Fixed: src/utils/ui.ts")

print("\n=== Done! ===")
print("Теперь выполни:")
print("  git add .")
print("  git commit -m 'fix TS errors'")
print("  git push")