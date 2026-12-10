import os

ROOT = r"C:\clan-site-v3"

# ====== 1. Исправить data.ts ======
data_path = os.path.join(ROOT, "src/modules/data.ts")
with open(data_path, "r", encoding="utf-8") as f:
    data = f.read()

# Находим и заменяем сигнатуру функции
old_sig = "export function setupRealtimeSync(loadAllData: () => Promise<void>, initDragAndDrop: () => void, loadAttendance: () => Promise<void>, loadAllMissed: () => Promise<void>, loadMatchStats: () => Promise<void>, loadMatchHistory: () => Promise<void>, loadCalendar: () => Promise<void>, loadAnalytics: () => Promise<void>)"
new_sig = "export function setupRealtimeSync(loadAllData: () => Promise<void>, initDragAndDrop: () => void, loadAttendance: () => Promise<void>, loadAllMissed: () => Promise<void>, loadMatchStats: () => Promise<void>, loadMatchHistory: () => Promise<void>, loadAnalytics: () => Promise<void>)"

if old_sig in data:
    data = data.replace(old_sig, new_sig)
    print("✓ Сигнатура setupRealtimeSync обновлена")
else:
    print("⚠️ Сигнатура не найдена, возможно уже изменена")

# Удаляем вызов loadCalendar из функции
old_call = "if (document.getElementById('tab-calendar')?.classList.contains('active')) loadCalendar()"
if old_call in data:
    data = data.replace(old_call + "\n", "")
    print("✓ Вызов loadCalendar удалён")

with open(data_path, "w", encoding="utf-8") as f:
    f.write(data)

# ====== 2. Исправить main.ts ======
main_path = os.path.join(ROOT, "src/main.ts")
with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

# Заменяем вызов setupRealtimeSync
old_call_main = """data.setupRealtimeSync(data.loadAllData, roster.initDragAndDrop, attendance.loadAttendance,
    missed.loadAllMissed, stats.loadMatchStats, history.loadMatchHistory, analytics.loadAnalytics);"""

if old_call_main in main:
    print("✓ Вызов setupRealtimeSync уже правильный (7 аргументов)")
else:
    # Ищем старый вызов и заменяем
    import re
    pattern = r'data\.setupRealtimeSync\([^)]+\);'
    match = re.search(pattern, main, re.DOTALL)
    if match:
        old = match.group()
        new = """data.setupRealtimeSync(data.loadAllData, roster.initDragAndDrop, attendance.loadAttendance,
    missed.loadAllMissed, stats.loadMatchStats, history.loadMatchHistory, analytics.loadAnalytics);"""
        main = main.replace(old, new)
        with open(main_path, "w", encoding="utf-8") as f:
            f.write(main)
        print("✓ Вызов setupRealtimeSync обновлён")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: update setupRealtimeSync signature'")
print("  git push")