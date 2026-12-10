import os

ROOT = r"C:\clan-site-v3"
main_path = os.path.join(ROOT, "src/main.ts")

with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

print("=== Удаление всех ссылок на calendar ===\n")

# Удаляем все упоминания calendar
lines = main.split('\n')
new_lines = []
for line in lines:
    if 'calendar' in line.lower() and ('import' in line or 'calendar.' in line):
        print(f"  Удаляю: {line.strip()}")
        continue
    new_lines.append(line)

main = '\n'.join(new_lines)

# Также удаляем из Object.assign
main = main.replace("loadCalendar: calendar.loadCalendar,\n", "")
main = main.replace("addUpcomingMatch: calendar.addUpcomingMatch,\n", "")
main = main.replace("generateBulkCalendar: calendar.generateBulkCalendar,\n", "")
main = main.replace("deleteCalendarEvents: calendar.deleteCalendarEvents,\n", "")
main = main.replace("moveCalendarToHistory: calendar.moveCalendarToHistory,\n", "")

# Удаляем вызов в openTab
main = main.replace("if (tabName === 'tab-calendar') calendar.loadCalendar();\n", "")

# Удаляем из setupRealtimeSync
main = main.replace("calendar.loadCalendar,\n", "")

with open(main_path, "w", encoding="utf-8") as f:
    f.write(main)

print("\n✓ Все ссылки на calendar удалены")

# Проверяем что осталось
with open(main_path, "r", encoding="utf-8") as f:
    check = f.read()
if 'calendar' in check.lower():
    print("\n⚠️ Остались упоминания calendar:")
    for i, line in enumerate(check.split('\n'), 1):
        if 'calendar' in line.lower():
            print(f"  Строка {i}: {line.strip()}")
else:
    print("✓ calendar полностью удалён")

print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: remove calendar references'")
print("  git push")