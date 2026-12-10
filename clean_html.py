import re

html_path = r"C:\clan-site-v3\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

print("=== Полная очистка HTML ===\n")

# 1. Удаляем ВСЕ комментарии (включая вложенные)
html = re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)
print("✓ Все комментарии удалены")

# 2. Удаляем все текстовые инструкции
instructions = [
    r'Добавить сюда остальные вкладки.*?Просто скопируй содержимое каждого',
    r'из старого index\.html.*?вставь сюда.*?убрав старые табы',
    r'Просто скопируй содержимое каждого.*?и вставь сюда',
]
for pattern in instructions:
    html = re.sub(pattern, '', html, flags=re.DOTALL)
print("✓ Текстовые инструкции удалены")

# 3. Удаляем все блоки [COMMENT_START]...[COMMENT_END]
html = re.sub(r'\[COMMENT_START\].*?\[COMMENT_END\]', '', html, flags=re.DOTALL)
print("✓ Блоки [COMMENT_START] удалены")

# 4. Находим и удаляем ВСЕ блоки tab-profile (их может быть несколько)
tab_profile_pattern = r'<div id="tab-profile"[^>]*>.*?</div>\s*</div>\s*</div>'
matches = list(re.finditer(tab_profile_pattern, html, re.DOTALL))
print(f"\nНайдено блоков tab-profile: {len(matches)}")

if len(matches) > 1:
    print("⚠️ Найдено несколько блоков! Удаляем все кроме первого...")
    # Оставляем только первый блок tab-profile
    first_match = matches[0]
    first_block = first_match.group()
    
    # Удаляем все блоки tab-profile
    html = re.sub(tab_profile_pattern, '', html, flags=re.DOTALL)
    
    # Вставляем один чистый блок после tab-tops
    clean_profile_block = '''
        <!-- БАЗА ИГРОКОВ -->
        <div id="tab-profile" class="tab-content">
          <div class="profile-layout">
            <div class="player-list-panel">
              <div class="player-list-header"><h3 style="margin:0; text-transform: uppercase; font-size:1.1em;">Бойцы</h3><button class="btn" onclick="clearForm()" style="padding:6px 12px; font-size:0.8em;">Новый</button></div>
              <div style="padding: 10px; border-bottom: 1px solid var(--border-color);"><input type="text" id="player-search-input" placeholder="ПОИСК..." oninput="filterPlayerList()" class="search-input" style="margin-bottom:0; text-transform: uppercase;"></div>
              <div class="player-list" id="player-list-container"></div>
            </div>
            <div class="profile-form-panel">
              <h2 id="form-title" style="margin-top:0; color:var(--accent-color); text-align: center; margin-bottom: 20px; text-transform: uppercase;">Новый боец</h2>
              <input type="hidden" id="edit-player-id">
              <div class="form-grid-3">
                <div class="form-group"><label>Никнейм</label><input type="text" id="profile-nickname"></div>
                <div class="form-group"><label>Discord ID</label><input type="text" id="profile-discord-id"></div>
                <div class="form-group"><label>Статус</label><select id="profile-status"><option value="в обработке">В обработке</option><option value="в клане">В клане</option><option value="кикнут">Кикнут</option></select></div>
              </div>
              <div class="form-grid-3">
                <div class="form-group"><label>КД</label><input type="number" step="0.1" id="profile-kd"></div>
                <div class="form-group"><label>КДА</label><input type="number" step="0.1" id="profile-kda"></div>
                <div class="form-group"><label>Очки</label><input type="number" id="profile-points"></div>
              </div>
              <div class="form-grid-3"><div class="checkbox-group" style="grid-column: 1 / -1;"><input type="checkbox" id="profile-sledgehammer"><label for="profile-sledgehammer">Кувалда</label></div></div>
              <div class="form-grid-2" style="margin-top: 15px;">
                <div class="form-group"><label>Отряд</label><select id="profile-squad"></select></div>
                <div class="form-group"><label>Роль</label><select id="profile-role"></select></div>
              </div>
              <div class="form-grid-2" style="margin-top: 15px;">
                <div class="form-group"><label>Автомат</label><select id="select-rifle"></select></div>
                <div class="form-group"><label>ПП</label><select id="select-smg"></select></div>
                <div class="form-group"><label>Пулемет</label><select id="select-machine-gun"></select></div>
                <div class="form-group"><label>Дробовик</label><select id="select-shotgun"></select></div>
                <div class="form-group"><label>Снайперка</label><select id="select-sniper"></select></div>
                <div class="form-group"><label>Пистолет</label><select id="select-pistol"></select></div>
              </div>
              <h3 class="form-section-title">Броня</h3>
              <div class="form-grid-2">
                <div>
                  <div class="form-group"><label>Боевая броня</label><select id="select-armor-combat"></select></div>
                  <div class="form-grid-2">
                    <div class="form-group"><label>Скорость</label><input type="number" id="profile-speed-combat"></div>
                    <div class="form-group"><label>Приведенка</label><input type="number" id="profile-penetration-combat"></div>
                  </div>
                </div>
                <div>
                  <div class="form-group"><label>Комбинированная</label><select id="select-armor-combined"></select></div>
                  <div class="form-grid-2">
                    <div class="form-group"><label>Скорость</label><input type="number" id="profile-speed-combined"></div>
                    <div class="form-group"><label>Приведенка</label><input type="number" id="profile-penetration-combined"></div>
                  </div>
                </div>
              </div>
              <h3 class="form-section-title">Посещаемость по турнирам</h3>
              <div id="player-attendance-vertical" style="overflow-x: auto; margin-bottom: 15px;"></div>
              <div id="player-notes-wrapper" style="margin-top:20px; padding:15px; background:var(--bg-color); border-radius:var(--radius); border:1px solid var(--border-color); display:none;">
                <h3 style="color:var(--accent-color); margin-top:0; margin-bottom:12px; text-align:center; font-size:1em; text-transform:uppercase;">📝 Заметки тренера</h3>
                <div id="player-notes-list" style="max-height:150px; overflow-y:auto; margin-bottom:8px;"></div>
                <div class="form-group" style="margin-bottom:8px;">
                  <textarea id="player-note-input" rows="2" placeholder="Текст заметки..." style="width:100%; padding:8px; background:var(--input-bg); color:var(--text-color); border:1px solid var(--border-color); border-radius:var(--radius); font-size:0.9em; resize:vertical;"></textarea>
                </div>
                <button class="btn" onclick="addPlayerNote('coach')" style="width:100%; padding:8px;">+ Добавить</button>
              </div>
              <div id="player-timekeeper-notes-wrapper" style="margin-top:20px; padding:15px; background:var(--bg-color); border-radius:var(--radius); border:1px solid var(--border-color); display:none;">
                <h3 style="color:#9cdcfe; margin-top:0; margin-bottom:12px; text-align:center; font-size:1em; text-transform:uppercase;">📋 Заметки табельщика</h3>
                <div id="player-timekeeper-notes-list" style="max-height:150px; overflow-y:auto; margin-bottom:8px;"></div>
                <div class="form-group" style="margin-bottom:8px;">
                  <textarea id="player-timekeeper-note-input" rows="2" placeholder="Текст заметки..." style="width:100%; padding:8px; background:var(--input-bg); color:var(--text-color); border:1px solid var(--border-color); border-radius:var(--radius); font-size:0.9em; resize:vertical;"></textarea>
                </div>
                <button class="btn" onclick="addPlayerNote('timekeeper')" style="width:100%; padding:8px; background:#9cdcfe;">+ Добавить</button>
              </div>
              <div style="margin-top:25px; display:flex; gap:10px; flex-wrap:wrap;">
                <button class="btn" onclick="saveProfile()">Сохранить</button>
                <button class="btn" style="background:var(--accent-color);" onclick="recalculatePlayerStats(currentEditId)">Пересчитать</button>
                <button class="btn btn-danger" onclick="deletePlayer()" id="btn-delete" style="display:none;">Удалить</button>
              </div>
            </div>
          </div>
        </div>
'''
    
    # Вставляем после tab-tops
    if '<div id="tab-tops"' in html:
        idx = html.find('<div id="tab-tops"')
        # Находим конец блока tab-tops
        next_div = html.find('<div id="tab-', idx + 100)
        if next_div != -1:
            html = html[:next_div] + clean_profile_block + '\n        ' + html[next_div:]
            print("✓ Чистый блок tab-profile вставлен")
        else:
            print("❌ Не найдена точка вставки")
else:
    print("✓ Блок tab-profile один")

# 5. Удаляем лишние переносы строк
html = re.sub(r'\n{4,}', '\n\n\n', html)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: clean HTML completely'")
print("  git push")