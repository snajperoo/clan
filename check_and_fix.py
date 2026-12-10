import os

ROOT = r"C:\clan-site-v3"

print("=== ПРОВЕРКА ФАЙЛОВ ===\n")

# 1. Проверяем HTML
html_path = os.path.join(ROOT, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

print("1. HTML проверка:")
print(f"   tab-profile найден: {'id=\"tab-profile\"' in html}")
print(f"   player-list-container найден: {'id=\"player-list-container\"' in html}")
print(f"   form-title найден: {'id=\"form-title\"' in html}")

# Считаем сколько раз встречается tab-profile
count = html.count('id="tab-profile"')
print(f"   Количество tab-profile: {count}")

if count == 0:
    print("\n   ❌ БЛОК ОТСУТСТВУЕТ! Добавляем...")
    
    profile_block = '''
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
    marker = '</div>\n        </div>\n\n        <!-- МОЙ ПРОФИЛЬ -->'
    if marker in html:
        html = html.replace(marker, '</div>\n        </div>\n' + profile_block + '\n        <!-- МОЙ ПРОФИЛЬ -->')
        print("   ✓ Блок добавлен после tab-tops")
    else:
        # Альтернативная точка вставки
        marker2 = '<div id="tab-my-profile"'
        if marker2 in html:
            html = html.replace(marker2, profile_block + '\n        <div id="tab-my-profile"')
            print("   ✓ Блок добавлен перед tab-my-profile")
        else:
            print("   ❌ Не найдена точка вставки!")
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

elif count > 1:
    print(f"\n   ⚠️ НАЙДЕНО {count} БЛОКОВ! Удаляем дубликаты...")
    # Оставляем только первый
    parts = html.split('id="tab-profile"')
    if len(parts) > 2:
        # Находим первый блок и оставляем его, остальные удаляем
        first_end = html.find('</div>\n        </div>', html.find('id="tab-profile"')) + len('</div>\n        </div>')
        # Удаляем все остальные вхождения
        remaining = html[first_end:]
        remaining = remaining.replace('<div id="tab-profile"', '<div id="tab-profile-DELETED"')
        html = html[:first_end] + remaining
        print("   ✓ Дубликаты удалены")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html)

# 2. Проверяем CSS
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

print("\n2. CSS проверка:")
print(f"   .tab-content.active {{ display: block }}: {'.tab-content.active { display: block !important; }' in css}")
print(f"   #tab-profile правило: {'#tab-profile' in css}")

# Добавляем критические правила в конец
critical_css = """

/* ===== КРИТИЧЕСКИЕ ПРАВИЛА ДЛЯ TAB-PROFILE ===== */
#tab-profile { display: none !important; }
body.is-admin #tab-profile { display: block !important; }
#tab-profile.active { display: block !important; }

#tab-profile .profile-layout { display: flex !important; gap: 20px; height: calc(100vh - 200px); }
#tab-profile .player-list-panel { display: flex !important; flex-direction: column; width: 380px; background: var(--card-bg); border-radius: var(--radius); border: 1px solid var(--border-color); overflow: hidden; }
#tab-profile .profile-form-panel { display: block !important; flex: 1; background: var(--card-bg); border-radius: var(--radius); padding: 20px; border: 1px solid var(--border-color); overflow-y: auto; }
"""

if '#tab-profile .profile-layout' not in css:
    css += critical_css
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("   ✓ Критические CSS правила добавлены")

# 3. Проверяем main.ts
main_path = os.path.join(ROOT, "src/main.ts")
with open(main_path, "r", encoding="utf-8") as f:
    main = f.read()

print("\n3. main.ts проверка:")
print(f"   renderPlayerList вызывается: {'profile.renderPlayerList()' in main}")

if 'profile.renderPlayerList()' not in main:
    print("   ❌ renderPlayerList не вызывается! Добавляем...")
    old = "if (tabName === 'tab-profile') {"
    new = """if (tabName === 'tab-profile') {
    console.log('Opening profile tab');
    profile.renderPlayerList();
    profile.fillPlayerSelects();
  }"""
    if old in main:
        main = main.replace(old, new)
        with open(main_path, "w", encoding="utf-8") as f:
            f.write(main)
        print("   ✓ Вызов добавлен")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: profile tab final check'")
print("  git push")