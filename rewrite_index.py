html_path = r"C:\clan-site-v3\index.html"

clean_html = '''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>STALZONE КЛАН</title>
</head>
<body>
  <div id="toast-container"></div>

  <div class="app-layout">
    <aside class="sidebar" id="sidebar">
      <div class="sidebar-header">
        <div class="logo">
          <div class="logo-icon">S</div>
          <span class="logo-text">STALZONE</span>
        </div>
        <button class="sidebar-toggle" onclick="toggleSidebar()">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/>
          </svg>
        </button>
      </div>

      <nav class="sidebar-nav">
        <a class="nav-item active" data-tab="tab-tops" onclick="openTab(event, 'tab-tops')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
          <span class="nav-label">Топы</span>
        </a>
        <a class="nav-item admin-only" data-tab="tab-profile" onclick="openTab(event, 'tab-profile')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
          <span class="nav-label">База игроков</span>
        </a>
        <a class="nav-item" data-tab="tab-roster" onclick="openTab(event, 'tab-roster')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>
          <span class="nav-label">Состав</span>
        </a>
        <a class="nav-item" data-tab="tab-compare" onclick="openTab(event, 'tab-compare')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
          <span class="nav-label">Сравнение</span>
        </a>
        <a class="nav-item" data-tab="tab-history" onclick="openTab(event, 'tab-history')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
          <span class="nav-label">История</span>
        </a>
        <a class="nav-item" data-tab="tab-calendar" onclick="openTab(event, 'tab-calendar')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
          <span class="nav-label">Календарь</span>
        </a>
        <a class="nav-item admin-only" data-tab="tab-fines" onclick="openTab(event, 'tab-fines')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
          <span class="nav-label">Штрафы</span>
        </a>
        <a class="nav-item admin-only" data-tab="tab-attendance" onclick="openTab(event, 'tab-attendance')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="8.5" cy="7" r="4"/><polyline points="17 11 19 13 23 9"/></svg>
          <span class="nav-label">Посещаемость</span>
        </a>
        <a class="nav-item admin-only" data-tab="tab-missed" onclick="openTab(event, 'tab-missed')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
          <span class="nav-label">Пропуски</span>
        </a>
        <a class="nav-item admin-only" data-tab="tab-stats" onclick="openTab(event, 'tab-stats')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
          <span class="nav-label">Статистика</span>
        </a>
        <a class="nav-item" data-tab="tab-analytics" onclick="openTab(event, 'tab-analytics')">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21.21 15.89A10 10 0 1 1 8 2.83"/><path d="M22 12A10 10 0 0 0 12 2v10z"/></svg>
          <span class="nav-label">Аналитика</span>
        </a>
      </nav>

      <div class="sidebar-footer">
        <div class="season-selector-wrapper">
          <label>Сезон</label>
          <select id="season-selector" onchange="switchViewingSeason(this.value)"></select>
        </div>
        <button class="logout-btn" id="logout-btn" onclick="logout()" style="display:none">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
          <span class="nav-label">Выход</span>
        </button>
      </div>
    </aside>

    <main class="main-content">
      <header class="top-bar">
        <h1 id="page-title">Топы</h1>
        <div class="admin-actions admin-only" style="gap:8px">
          <button class="btn btn-sm" onclick="exportBackup()" style="background:#5865F2">💾 Скачать</button>
          <button class="btn btn-sm" onclick="restoreFromDB()" style="background:#e67e22">📂 Из БД</button>
          <button class="btn btn-sm" onclick="document.getElementById('import-backup').click()" style="background:#9b59b6">⬆️ Файл</button>
          <input type="file" id="import-backup" accept=".json" style="display:none" onchange="importBackup(this)">
          <button class="btn btn-sm" onclick="openSeasonModal()" style="background:var(--success-color)">+ Сезон</button>
        </div>
      </header>

      <div class="content-area">
        <div id="tab-tops" class="tab-content active">
          <div id="loading-tops">Загрузка данных...</div>
          <div id="table-tops" style="display:none">
            <table>
              <thead><tr>
                <th>Место</th>
                <th onclick="sortTops('nickname')" style="cursor:pointer">Никнейм</th>
                <th onclick="sortTops('kd')" style="cursor:pointer">КД</th>
                <th onclick="sortTops('kda')" style="cursor:pointer">КДА</th>
                <th onclick="sortTops('points')" style="cursor:pointer">Очки</th>
              </tr></thead>
              <tbody id="players-table-body"></tbody>
            </table>
          </div>
        </div>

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
      </div>
    </main>
  </div>

  <div id="login-modal" class="modal-overlay" style="display:flex">
    <div class="modal-content" style="text-align:center">
      <h2 style="color:var(--accent-color);margin-top:0;text-transform:uppercase">Вход</h2>
      <p style="color:var(--text-muted);font-size:0.9em;margin-bottom:20px">Введите Никнейм или Пароль</p>
      <div class="form-group"><input type="text" id="login-input" placeholder="НИК / ПАРОЛЬ" style="text-align:center;font-size:1.1em"></div>
      <button class="btn" style="width:100%;padding:12px;font-size:1.1em" onclick="checkLogin()">Войти</button>
      <div id="login-error" style="color:var(--danger-color);margin-top:15px;font-weight:bold"></div>
    </div>
  </div>

  <div id="photo-modal" class="modal-overlay" style="display:none">
    <div class="modal-content" style="max-width:600px;max-height:90vh;display:flex;flex-direction:column">
      <h3 style="text-align:center;color:var(--accent-color);margin-top:0;text-transform:uppercase">Загрузка фото</h3>
      <p style="text-align:center;color:var(--text-muted);font-size:0.9em;margin-bottom:15px">Для каждого фото укажите турнир и этап</p>
      <div id="photo-preview" style="flex:1;overflow-y:auto;margin-bottom:20px;display:none"></div>
      <button class="btn" style="width:100%;margin-bottom:10px" onclick="confirmPhotoUpload()">РАСПОЗНАТЬ</button>
      <button class="btn btn-danger" style="width:100%" onclick="closePhotoModal()">ОТМЕНА</button>
    </div>
  </div>

  <div id="absent-modal" class="modal-overlay" style="display:none">
    <div class="modal-content" style="max-height:80vh;display:flex;flex-direction:column">
      <h3 style="text-align:center;color:var(--danger-color);margin-top:0;text-transform:uppercase">Отсутствующие на фото</h3>
      <div id="absent-players-list" style="flex:1;overflow-y:auto;margin-bottom:20px;background:var(--bg-color);padding:10px;border-radius:var(--radius);border:1px solid var(--border-color)"></div>
      <button class="btn" style="width:100%;margin-bottom:10px" onclick="saveAbsentStatuses()">ПОДТВЕРДИТЬ</button>
      <button class="btn btn-danger" style="width:100%" onclick="document.getElementById('absent-modal').style.display='none'">ОТМЕНА</button>
    </div>
  </div>

  <div id="squad-names-modal" class="modal-overlay" style="display:none">
    <div class="modal-content">
      <h3 style="text-align:center;color:var(--accent-color);margin-top:0;text-transform:uppercase">Названия отрядов</h3>
      <div id="squad-names-inputs"></div>
      <button class="btn" style="width:100%;margin-bottom:10px" onclick="saveSquadNames()">СОХРАНИТЬ</button>
      <button class="btn btn-danger" style="width:100%" onclick="document.getElementById('squad-names-modal').style.display='none'">ОТМЕНА</button>
    </div>
  </div>

  <div id="season-modal" class="modal-overlay" style="display:none">
    <div class="modal-content">
      <h3 style="text-align:center;color:var(--accent-color);margin-top:0;text-transform:uppercase">Новый сезон</h3>
      <div class="form-group"><label>Название</label><input type="text" id="new-season-name"></div>
      <button class="btn" style="width:100%;margin-bottom:10px" onclick="createSeason()">СОЗДАТЬ</button>
      <button class="btn btn-danger" style="width:100%" onclick="document.getElementById('season-modal').style.display='none'">ОТМЕНА</button>
    </div>
  </div>

  <script type="module" src="/src/main.ts"></script>
</body>
</html>
'''

with open(html_path, "w", encoding="utf-8") as f:
    f.write(clean_html)

print("✓ index.html полностью переписан")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: rewrite index.html clean'")
print("  git push")