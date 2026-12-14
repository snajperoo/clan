import os

ROOT = r"C:\clan-site-v3"
history_path = os.path.join(ROOT, "src/modules/history.ts")

with open(history_path, "r", encoding="utf-8") as f:
    content = f.read()

# Исправляем строку с dataset
old = "btn.dataset.filter === filter"
new = "(btn as HTMLElement).dataset.filter === filter"

if old in content:
    content = content.replace(old, new)
    with open(history_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("✓ Исправлено: btn.dataset → (btn as HTMLElement).dataset")
else:
    print("⚠️ Паттерн не найден")

print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: TypeScript dataset error'")
print("  git push")