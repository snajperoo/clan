import os

ROOT = r"C:\clan-site-v3"

# ====== 1. ИСПРАВИТЬ CSS — убрать все ограничения ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

import re
# Удаляем старый блок истории
css = re.sub(r'/\* ===== ИСТОРИЯ:.*?\*/.*?\.history-card\.loss\s*\{[^}]*border-width:\s*2px;\s*\}', '', css, flags=re.DOTALL)

new_history_css = """

/* ===== ИСТОРИЯ ===== */
#tab-history {
  /* никаких overflow и height ограничений */
}

.history-top-panel {
  background: var(--bg-color);
  padding: 15px 0;
  margin-bottom: 15px;
  border-bottom: 2px solid var(--border-color);
}

.history-top-panel.sticky {
  position: fixed;
  top: 0;
  left: 240px;
  right: 0;
  z-index: 100;
  background: var(--bg-color);
  padding: 15px 20px;
  box-shadow: 0 4px 10px rgba(0,0,0,0.5);
}

.history-stats-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 15px;
  margin-bottom: 15px;
}

.history-stat-card {
  border-radius: var(--radius);
  padding: 15px 20px;
  text-align: center;
  border: 2px solid;
}

.history-stat-card.rating {
  background: rgba(255,152,0,0.1);
  border-color: var(--accent-color);
}

.history-stat-card.tier {
  background: rgba(255,255,255,0.05);
  border-color: #555;
}

.history-stat-card.gears {
  background: rgba(156,220,254,0.05);
  border-color: #9cdcfe;
}

.history-winrate-section {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 30px;
  margin-bottom: 10px;
  flex-wrap: wrap;
}

.horizontal-history {
  display: flex;
  flex-direction: row;
  flex-wrap: nowrap;
  gap: 15px;
  overflow-x: auto;
  padding: 15px 5px;
}

.horizontal-history::-webkit-scrollbar {
  height: 8px;
}

.horizontal-history::-webkit-scrollbar-track {
  background: var(--bg-color);
  border-radius: 4px;
}

.horizontal-history::-webkit-scrollbar-thumb {
  background: var(--accent-color);
  border-radius: 4px;
}

.history-card {
  min-width: 260px;
  max-width: 260px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex-shrink: 0;
}

.history-card.win {
  border-color: var(--success-color);
  border-width: 2px;
}

.history-card.loss {
  border-color: var(--danger-color);
  border-width: 2px;
}

@media (max-width: 768px) {
  .history-stats-row {
    grid-template-columns: 1fr;
  }
  .history-winrate-section {
    flex-direction: column;
  }
  .history-top-panel.sticky {
    left: 64px;
  }
}
"""

css += new_history_css
with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)
print("✓ CSS истории обновлён")

# ====== 2. ДОБАВИТЬ JS ДЛЯ STICKY ПАНЕЛИ ======
main_path = os.path.join(ROOT, "src/main.ts")
with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

# Добавляем обработчик скролла для истории
sticky_js = """

// Sticky панель для истории
let historyPanelOffset = 0;
window.addEventListener('scroll', () => {
  const panel = document.querySelector('.history-top-panel');
  const historyTab = document.getElementById('tab-history');
  if (!panel || !historyTab) return;
  
  if (!historyTab.classList.contains('active')) {
    panel.classList.remove('sticky');
    return;
  }
  
  const rect = historyTab.getBoundingClientRect();
  if (rect.top < 0) {
    panel.classList.add('sticky');
  } else {
    panel.classList.remove('sticky');
  }
});
"""

if 'Sticky панель для истории' not in main:
    main += sticky_js
    with open(main_path, "w", encoding="utf-8") as f:
        f.write(main)
    print("✓ JS sticky добавлен")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: history fixed panel via JS'")
print("  git push")