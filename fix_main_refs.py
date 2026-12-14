import os
import re

ROOT = r"C:\clan-site-v3"
main_path = os.path.join(ROOT, "src/main.ts")

with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

print("=== Исправление ссылок в main.ts ===\n")

# Удаляем ссылки на удалённые функции
main = main.replace("updateMatchData: history.updateMatchData, ", "")
main = main.replace("deleteMatch: history.deleteMatch, ", "")
main = main.replace("updateMatchData: history.updateMatchData,", "")
main = main.replace("deleteMatch: history.deleteMatch,", "")

# Также проверяем что нет висящих запятых в Object.assign
# Ищем pattern: ",\n  }"  или ",\n});"
main = re.sub(r',(\s*\n\s*\})', r'\1', main)
main = re.sub(r',(\s*\n\s*\)\s*;)', r'\1', main)

with open(main_path, "w", encoding="utf-8") as f:
    f.write(main)

print("✓ Удалены ссылки на updateMatchData и deleteMatch")

# Проверяем что осталось
with open(main_path, "r", encoding="utf-8") as f:
    check = f.read()
if 'updateMatchData' in check or 'deleteMatch' in check:
    print("\n⚠️ Остались упоминания:")
    for i, line in enumerate(check.split('\n'), 1):
        if 'updateMatchData' in line or 'deleteMatch' in line:
            print(f"  Строка {i}: {line.strip()}")
else:
    print("✓ Все ссылки удалены")

print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: remove old history refs'")
print("  git push")