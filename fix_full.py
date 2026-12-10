import os

ROOT = r"C:\clan-site-v3"

# ====== 1. ПОЛНОСТЬЮ ПЕРЕПИСАТЬ index.html ======
html_path = os.path.join(ROOT, "index.html")

html = '''<!DOCTYPE html>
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

        <!-- ТОПЫ -->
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

        <!-- СОСТАВ -->
        <div id="tab-roster" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">Состав клана</h2>
            <div class="admin-only" style="gap: 10px; flex-wrap: wrap;">
              <button class="btn" onclick="openSquadNamesModal()" style="background:var(--accent-color); color:#000;">⚙️ Названия</button>
              <button class="btn btn-danger" onclick="clearAllSquads()">Очистить</button>
              <button class="btn" onclick="sendRosterScreenshot()" style="background:#5865F2; color:white;">Опубликовать</button>
            </div>
          </div>
          <div class="roster-layout">
            <div class="roster-board" id="roster-board"></div>
            <div class="free-players-panel">
              <h3 style="margin-top:0; color:var(--accent-color); text-transform: uppercase;">Резерв</h3>
              <input type="text" id="free-search-input" placeholder="ПОИСК..." oninput="initDragAndDrop(this.value)" class="search-input">
              <div id="free-players-list"></div>
            </div>
          </div>
        </div>

        <!-- СРАВНЕНИЕ -->
        <div id="tab-compare" class="tab-content">
          <h2 style="text-align:center; color:var(--accent-color); margin-bottom: 20px; text-transform: uppercase;">Сравнение</h2>
          <div style="max-width: 900px; margin: 0 auto 25px auto;">
            <div class="form-grid-2">
              <div class="form-group"><label>Бойцы (до 4-х)</label><select id="compare-players" multiple></select></div>
              <div class="form-group"><label>Период</label><select id="compare-period"></select></div>
            </div>
          </div>
          <div id="compare-results" style="max-width: 1100px; margin: 0 auto; overflow-x: auto;">
            <div style="text-align:center; color:var(--text-muted); padding: 20px; text-transform: uppercase;">Выберите бойцов</div>
          </div>
        </div>

        <!-- ИСТОРИЯ -->
        <div id="tab-history" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">История матчей</h2>
          </div>
          <div class="history-top-panel">
            <div class="history-stats-row">
              <div class="history-stat-card rating">
                <div style="color:var(--accent-color); font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Рейтинг</div>
                <div><strong id="hr-rating" style="color:var(--accent-color); font-size:2.2em; font-family:'Courier New', monospace;">1000</strong></div>
              </div>
              <div class="history-stat-card tier">
                <div style="color:var(--text-muted); font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Тир</div>
                <div><strong id="hr-tier" style="color:var(--accent-color); font-size:2.2em; font-family:'Courier New', monospace;">E</strong></div>
              </div>
              <div class="history-stat-card gears">
                <div style="color:#9cdcfe; font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Гильзы</div>
                <div><strong id="hr-gears" style="color:#9cdcfe; font-size:2.2em; font-family:'Courier New', monospace;">0</strong></div>
              </div>
            </div>
            <div class="history-winrate-section">
              <div style="width: 150px; height: 150px;"><canvas id="matchHistoryChart"></canvas></div>
              <div id="history-winrate" style="display:flex; flex-direction:column; gap:8px; font-size:1em; font-family:'Courier New', monospace;">
                <div><span style="color:var(--text-muted);">Победы:</span> <strong id="hr-wins" style="color:var(--success-color);">0</strong> <span id="hr-wins-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Поражения:</span> <strong id="hr-losses" style="color:var(--danger-color);">0</strong> <span id="hr-losses-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Ничьи:</span> <strong id="hr-draws" style="color:var(--accent-color);">0</strong> <span id="hr-draws-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Всего:</span> <strong id="hr-total">0</strong> игр</div>
              </div>
            </div>
            <div style="display:flex; justify-content:center;" class="admin-only">
              <button class="btn" onclick="addMatchHistory()">Добавить матч</button>
            </div>
          </div>
          <div class="horizontal-history" id="history-timeline"></div>
        </div>

        <!-- ШТРАФЫ -->
        <div id="tab-fines" class="tab-content">
          <h2 style="text-align:center; color:var(--accent-color); margin-bottom: 20px; text-transform: uppercase;">Штрафы</h2>
          <div style="background:var(--card-bg); padding:15px; border-radius:var(--radius); margin-bottom:20px; display:flex; gap:10px; align-items:flex-end; flex-wrap:wrap; border:1px solid var(--border-color);">
            <div class="form-group" style="flex:2; margin:0;"><label>Боец</label><select id="fine-player"></select></div>
            <div class="form-group" style="flex:2; margin:0;"><label>Причина</label><input type="text" id="fine-reason"></div>
            <div class="form-group" style="flex:1; margin:0;"><label>Сумма</label><input type="number" id="fine-amount"></div>
            <button class="btn" onclick="addFine()">Добавить</button>
          </div>
          <table><thead><tr><th>Боец</th><th>Причина</th><th>Сумма</th><th>Статус</th><th>Действия</th></tr></thead><tbody id="fines-table-body"></tbody></table>
        </div>

        <!-- ПОСЕЩАЕМОСТЬ -->
        <div id="tab-attendance" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">Посещаемость</h2>
            <div style="display:flex; gap:10px; flex-wrap:wrap; align-items:center;">
              <button class="btn" onclick="addTournament()">+ Турнир</button>
              <button class="btn btn-danger" onclick="deleteTournament()">- Турнир</button>
            </div>
          </div>
          <input type="text" id="attendance-search" placeholder="ПОИСК..." oninput="loadAttendance()" class="search-input">
          <div style="background:var(--card-bg); padding:15px; border-radius:var(--radius); margin-bottom:20px; border:1px solid var(--border-color);">
            <button class="btn" onclick="document.getElementById('attendance-photo').click()" style="width:100%; padding:12px; font-size:1.1em; background:var(--accent-color); color:#000;">ЗАГРУЗИТЬ ФОТО</button>
            <input type="file" id="attendance-photo" multiple accept="image/*" style="display:none;" onchange="openPhotoModal(this)">
            <div id="photo-status" style="color:var(--success-color); font-weight:bold; text-align:center; margin-top:15px; font-size:1em; text-transform: uppercase;"></div>
          </div>
          <div id="attendance-container"></div>
        </div>

        <!-- ПРОПУСКИ -->
        <div id="tab-missed" class="tab-content">
          <div class="stage-header"><h2 style="color:var(--danger-color); margin:0; text-transform: uppercase;">Пропуски</h2></div>
          <div style="overflow-x: auto;"><table class="attendance-table"><thead><tr><th style="width: 20%;">Боец</th><th style="width: 15%;">Кол-во</th><th style="width: 65%;">Детали</th></tr></thead><tbody id="missed-table-body"></tbody></table></div>
        </div>

        <!-- СТАТИСТИКА -->
        <div id="tab-stats" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">Статистика</h2>
            <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
              <button class="btn" onclick="addTournament()">+ Турнир</button>
              <button class="btn btn-danger" onclick="deleteTournament()">- Турнир</button>
            </div>
          </div>
          <input type="text" id="stats-search" placeholder="ПОИСК..." oninput="loadMatchStats()" class="search-input">
          <div id="stats-container"></div>
        </div>

        <!-- АНАЛИТИКА -->
        <div id="tab-analytics" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">Аналитика</h2>
            <button class="btn admin-only" onclick="sendAnalyticsScreenshot()" style="background:#5865F2; color:white;">Опубликовать</button>
          </div>
          <div class="analytics-grid">
            <div class="analytics-card">
              <h3 style="color:var(--accent-color); text-align:center; margin-bottom:15px; text-transform: uppercase;">ТОП КД</h3>
              <table id="top-kd-table" style="width:100%;"><thead><tr><th>#</th><th>Боец</th><th>КД</th></tr></thead><tbody></tbody></table>
            </div>
            <div class="analytics-card">
              <h3 style="color:var(--success-color); text-align:center; margin-bottom:15px; text-transform: uppercase;">ТОП КДА</h3>
              <table id="top-kda-table" style="width:100%;"><thead><tr><th>#</th><th>Боец</th><th>КДА</th></tr></thead><tbody></tbody></table>
            </div>
            <div class="analytics-card">
              <h3 style="color:var(--accent-color); text-align:center; margin-bottom:15px; text-transform: uppercase;">ТОП ОЧКИ</h3>
              <table id="top-points-table" style="width:100%;"><thead><tr><th>#</th><th>Боец</th><th>Очки</th></tr></thead><tbody></tbody></table>
            </div>
            <div class="analytics-card">
              <h3 style="color:#9cdcfe; text-align:center; margin-bottom:15px; text-transform: uppercase;">СТАТИСТИКА ПО КАРТАМ</h3>
              <table id="map-stats-table" style="width:100%;">
                <thead><tr><th>Карта</th><th>Игр</th><th>Победы</th><th>Винрейт</th></tr></thead>
                <tbody></tbody>
              </table>
            </div>
          </div>
          <div class="stats-summary">
            <div><span style="color:var(--text-muted);">Всего:</span> <strong id="stat-total-players">0</strong></div>
            <div><span style="color:var(--text-muted);">В отрядах:</span> <strong id="stat-in-squads">0</strong></div>
            <div><span style="color:var(--text-muted);">Резерв:</span> <strong id="stat-free">0</strong></div>
          </div>
          <div class="analytics-card" style="margin-top: 25px;">
            <h3 style="color:var(--accent-color); text-align:center; margin-top:0; text-transform: uppercase;">Средние</h3>
            <div class="stats-summary" style="margin-top:15px;">
              <div><span style="color:var(--text-muted); font-size:0.8em;">КД (этап)</span><br><strong id="avg-kd-stage" style="font-size:1.5em; color:var(--accent-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">КДА (этап)</span><br><strong id="avg-kda-stage" style="font-size:1.5em; color:var(--accent-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">Очки (этап)</span><br><strong id="avg-points-stage" style="font-size:1.5em; color:var(--accent-color);">0</strong></div>
            </div>
            <div class="stats-summary" style="margin-top:15px; border-top: 1px solid var(--border-color); padding-top: 15px;">
              <div><span style="color:var(--text-muted); font-size:0.8em;">Общий КД</span><br><strong id="avg-kd-total" style="font-size:1.5em; color: var(--success-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">Общий КДА</span><br><strong id="avg-kda-total" style="font-size:1.5em; color: var(--success-color);">0.00</strong></div>
              <div><span style="color:var(--text-muted); font-size:0.8em;">Общие очки</span><br><strong id="avg-points-total" style="font-size:1.5em; color: var(--success-color);">0</strong></div>
            </div>
          </div>
        </div>

      </div>
    </main>
  </div>

  <!-- МОДАЛКИ -->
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
    f.write(html)
print("✓ index.html полностью переписан со ВСЕМИ вкладками")

# ====== 2. ОБНОВИТЬ CSS ДЛЯ ИСТОРИИ ======
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Удаляем старый блок истории
import re
css = re.sub(r'/\* ===== ИСТОРИЯ:.*?\*/.*?\.history-card\.loss\s*\{[^}]*border-width:\s*2px;\s*\}', '', css, flags=re.DOTALL)

# Добавляем новый
new_history_css = """

/* ===== ИСТОРИЯ: ПАНЕЛЬ СВЕРХУ + ПРОКРУТКА МАТЧЕЙ ===== */
#tab-history {
  display: flex;
  flex-direction: column;
  height: calc(100vh - 140px);
  overflow: hidden;
}

.history-top-panel {
  flex-shrink: 0;
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  border-radius: var(--radius);
  padding: 20px;
  margin-bottom: 15px;
}

.history-stats-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 20px;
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
  gap: 40px;
  margin-bottom: 15px;
  flex-wrap: wrap;
}

.horizontal-history {
  flex: 1;
  display: flex;
  flex-direction: row;
  flex-wrap: nowrap;
  gap: 15px;
  overflow-x: auto;
  overflow-y: auto;
  padding: 10px 0;
  scroll-behavior: smooth;
  min-height: 0;
}

.horizontal-history::-webkit-scrollbar {
  height: 8px;
  width: 8px;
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
  min-width: 280px;
  max-width: 280px;
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 15px;
  border: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  gap: 8px;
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
"""

css += new_history_css
with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)
print("✓ CSS истории обновлён")

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: full index.html + history layout'")
print("  git push")