import os

ROOT = r"C:\clan-site-v3"
html_path = os.path.join(ROOT, "index.html")

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Проверяем, есть ли уже блок tab-profile
if 'id="tab-profile"' in html:
    print("tab-profile already exists, checking content...")
    if 'id="player-list-container"' in html:
        print("player-list-container exists too - HTML is OK")
    else:
        print("tab-profile exists but player-list-container is missing!")
else:
    print("tab-profile block is MISSING - adding it...")
    
    # Находим место после tab-tops и добавляем tab-profile
    profile_html = r'''
        <!-- МОЙ ПРОФИЛЬ -->
        <div id="tab-my-profile" class="tab-content">
          <h2 style="text-align:center; color:var(--accent-color); margin-bottom: 20px; text-transform: uppercase;">Личный кабинет</h2>
          <div id="my-profile-content" style="display:none;">
            <div class="analytics-card" style="margin-bottom:20px;">
              <h3 style="color:var(--accent-color); text-align:center; margin-top:0; text-transform: uppercase;">Моя статистика (сезон)</h3>
              <div class="stats-summary" style="margin-top:15px;">
                <div><span style="color:var(--text-muted);">КД:</span> <strong id="my-kd">0</strong></div>
                <div><span style="color:var(--text-muted);">КДА:</span> <strong id="my-kda">0</strong></div>
                <div><span style="color:var(--text-muted);">Очки:</span> <strong id="my-points">0</strong></div>
                <div><span style="color:var(--text-muted);">Гильзы:</span> <strong id="my-gears" style="color:#9cdcfe;">0</strong></div>
                <div><span style="color:var(--text-muted);">Отряд:</span> <strong id="my-squad">-</strong></div>
                <div><span style="color:var(--text-muted);">Статус:</span> <strong id="my-status">-</strong></div>
              </div>
            </div>
            <div class="analytics-card" style="margin-bottom:20px;">
              <h3 style="color:var(--success-color); text-align:center; margin-top:0; text-transform: uppercase;">Моя посещаемость</h3>
              <div id="my-attendance-table" style="overflow-x: auto; margin-top: 15px;"></div>
            </div>
          </div>
        </div>

        <!-- БАЗА ИГРОКОВ -->
        <div id="tab-profile" class="tab-content admin-only">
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
    
    # Вставляем после закрывающего </div> блока tab-tops
    # Ищем конец блока tab-tops
    marker = '</div>\n        </div>\n\n        <!-- МОЙ ПРОФИЛЬ -->'
    if marker in html:
        html = html.replace(marker, '</div>\n        </div>\n' + profile_html + '\n        <!-- МОЙ ПРОФИЛЬ -->')
        print("Inserted tab-profile block")
    else:
        # Альтернативный поиск - после tab-tops
        marker2 = '<div id="tab-my-profile"'
        if marker2 in html:
            html = html.replace(marker2, profile_html + '\n        <!-- МОЙ ПРОФИЛЬ -->\n        <div id="tab-my-profile"')
            print("Inserted tab-profile before my-profile")
        else:
            print("ERROR: Could not find insertion point!")
            print("Please manually add the tab-profile block to index.html")
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

# Также проверяем CSS
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

if '.tab-content.active { display: block !important; }' not in css:
    css += "\n\n/* FIX: Tab display */\n.tab-content { display: none !important; }\n.tab-content.active { display: block !important; }\nbody.is-admin .tab-content.admin-only { display: none !important; }\nbody.is-admin .tab-content.admin-only.active { display: block !important; }\n"
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("Fixed: CSS tab display rules")

print("\n=== Done! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: add missing profile tab HTML'")
print("  git push")