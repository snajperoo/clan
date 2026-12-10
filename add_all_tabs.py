html_path = r"C:\clan-site-v3\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Находим место перед закрывающим </div> content-area
# Ищем конец tab-profile блока
profile_end = html.find('</div>\n        </div>\n      </div>\n    </main>')

if profile_end == -1:
    # Альтернативный поиск
    profile_end = html.rfind('</div>\n    </main>')

if profile_end == -1:
    print("❌ Не найдена точка вставки!")
else:
    # Все недостающие вкладки
    missing_tabs = '''
        <div id="tab-roster" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">Состав клана</h2>
            <div class="admin-only" style="gap: 10px; flex-wrap: wrap;">
              <button class="btn" onclick="openSquadNamesModal()" style="background:var(--accent-color); color:#000;">⚙️ Названия</button>
              <button class="btn btn-danger" onclick="clearAllSquads()" id="btn-clear-roster">Очистить</button>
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

        <div id="tab-history" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">История матчей</h2>
          </div>
          <div class="analytics-card" style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom: 20px;">
            <h3 style="color:var(--accent-color); margin-top:0; text-transform: uppercase;">Общая диагностика</h3>
            <div style="display:flex; justify-content:center; gap:20px; margin-bottom:20px; width:100%; flex-wrap:wrap;">
              <div style="background:rgba(255,152,0,0.1); border:2px solid var(--accent-color); border-radius:var(--radius); padding:15px 25px; text-align:center; flex:1; min-width:150px;">
                <div style="color:var(--accent-color); font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Рейтинг</div>
                <div><strong id="hr-rating" style="color:var(--accent-color); font-size:2.2em; font-family:'Courier New', monospace;">1000</strong></div>
              </div>
              <div style="background:rgba(255,255,255,0.05); border:2px solid #555; border-radius:var(--radius); padding:15px 25px; text-align:center; flex:1; min-width:150px;">
                <div style="color:var(--text-muted); font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Тир</div>
                <div><strong id="hr-tier" style="color:var(--accent-color); font-size:2.2em; font-family:'Courier New', monospace;">E</strong></div>
              </div>
              <div style="background:rgba(156,220,254,0.05); border:2px solid #9cdcfe; border-radius:var(--radius); padding:15px 25px; text-align:center; flex:1; min-width:150px;">
                <div style="color:#9cdcfe; font-size:0.85em; text-transform:uppercase; font-weight:bold; margin-bottom:5px;">Гильзы</div>
                <div><strong id="hr-gears" style="color:#9cdcfe; font-size:2.2em; font-family:'Courier New', monospace;">0</strong></div>
              </div>
            </div>
            <div style="display:flex; gap:30px; align-items:center;">
              <div style="width: 150px; height: 150px;"><canvas id="matchHistoryChart"></canvas></div>
              <div id="history-winrate" style="display:flex; flex-direction:column; gap:8px; font-size:1em; font-family:'Courier New', monospace;">
                <div><span style="color:var(--text-muted);">Победы:</span> <strong id="hr-wins" style="color:var(--success-color);">0</strong> <span id="hr-wins-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Поражения:</span> <strong id="hr-losses" style="color:var(--danger-color);">0</strong> <span id="hr-losses-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Ничьи:</span> <strong id="hr-draws" style="color:var(--accent-color);">0</strong> <span id="hr-draws-pct" style="color:var(--text-muted);">(0%)</span></div>
                <div><span style="color:var(--text-muted);">Всего:</span> <strong id="hr-total">0</strong> игр</div>
              </div>
            </div>
          </div>
          <div style="display:flex; justify-content:center; margin-bottom: 20px;" class="admin-only"><button class="btn" onclick="addMatchHistory()">Добавить матч</button></div>
          <div class="horizontal-history" id="history-timeline"></div>
        </div>

        <div id="tab-calendar" class="tab-content">
          <div class="stage-header">
            <h2 style="color:var(--accent-color); margin:0; text-transform: uppercase;">📅 Календарь</h2>
            <label style="display:flex; align-items:center; gap:8px; cursor:pointer; color:var(--text-muted); font-size:0.9em;">
              <input type="checkbox" id="show-past-calendar" onchange="loadCalendar()" style="accent-color:var(--accent-color); width:16px; height:16px;"> Показывать прошедшие
            </label>
          </div>
          <div class="admin-only" style="background:var(--card-bg); padding:20px; border-radius:var(--radius); margin-bottom:20px; border:1px solid var(--border-color);">
            <h3 style="color:var(--accent-color); margin-top:0; text-transform:uppercase;">Запланировать</h3>
            <div class="form-grid-3">
              <div class="form-group"><label>Дата</label><input type="date" id="cal-date"></div>
              <div class="form-group"><label>Время</label><input type="time" id="cal-time"></div>
              <div class="form-group"><label>Номер турнира</label><input type="number" id="cal-tournament"></div>
            </div>
            <div class="form-grid-2">
              <div class="form-group"><label>Заметки</label><input type="text" id="cal-notes"></div>
              <div class="form-group"><label>Этап (опционально)</label><input type="number" id="cal-stage"></div>
            </div>
            <button class="btn" onclick="addUpcomingMatch()" style="margin-top:10px;">Добавить</button>
          </div>
          <div class="admin-only" style="background:var(--card-bg); padding:20px; border-radius:var(--radius); margin-bottom:20px; border:1px solid var(--accent-color);">
            <h3 style="color:var(--accent-color); margin-top:0; text-transform:uppercase;">⚡ Массовое заполнение</h3>
            <div class="form-grid-2">
              <div class="form-group"><label>Начало</label><input type="date" id="bulk-start"></div>
              <div class="form-group"><label>Конец</label><input type="date" id="bulk-end"></div>
            </div>
            <div class="form-grid-2">
              <div class="form-group"><label>Стартовый турнир</label><input type="number" id="bulk-start-tournament" value="1"></div>
              <div class="form-group"><label>Время</label><input type="time" id="bulk-time" value="19:00"></div>
            </div>
            <div class="form-group" style="display:flex; gap:15px; flex-wrap:wrap; margin-top:10px;">
              <label><input type="checkbox" class="bulk-day" value="1"> Пн</label>
              <label><input type="checkbox" class="bulk-day" value="2"> Вт</label>
              <label><input type="checkbox" class="bulk-day" value="3"> Ср</label>
              <label><input type="checkbox" class="bulk-day" value="4" checked> Чт</label>
              <label><input type="checkbox" class="bulk-day" value="5" checked> Пт</label>
              <label><input type="checkbox" class="bulk-day" value="6" checked> Сб</label>
              <label><input type="checkbox" class="bulk-day" value="0"> Вс</label>
            </div>
            <div class="form-group"><label>Заметки</label><input type="text" id="bulk-notes" placeholder="Сезон 2"></div>
            <button class="btn" onclick="generateBulkCalendar()" style="margin-top:10px; width:100%; background:var(--accent-color); color:#000;">Сгенерировать</button>
          </div>
          <div id="calendar-list"></div>
        </div>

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

        <div id="tab-missed" class="tab-content">
          <div class="stage-header"><h2 style="color:var(--danger-color); margin:0; text-transform: uppercase;">Пропуски</h2></div>
          <div style="overflow-x: auto;"><table class="attendance-table"><thead><tr><th style="width: 20%;">Боец</th><th style="width: 15%;">Кол-во</th><th style="width: 65%;">Детали</th></tr></thead><tbody id="missed-table-body"></tbody></table></div>
        </div>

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

        <div id="tab-analytics" class="tab-content">
          <div class="stage-header">
            <h2 style="text-align:center; color:var(--accent-color); margin:0; text-transform: uppercase;">Аналитика</h2>
            <div style="display:flex; gap:15px; align-items:center; flex-wrap:wrap;">
              <button class="btn admin-only" onclick="sendAnalyticsScreenshot()" style="background:#5865F2; color:white;">Опубликовать</button>
            </div>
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
          <div class="stats-summary" style="margin-top:25px;">
            <div><span style="color:var(--text-muted);">Всего:</span> <strong id="stat-total-players">0</strong></div>
            <div><span style="color:var(--text-muted);">В отрядах:</span> <strong id="stat-in-squads">0</strong></div>
            <div><span style="color:var(--text-muted);">Резерв:</span> <strong id="stat-free">0</strong></div>
          </div>
          <div class="analytics-card" style="margin-top: 25px;">
            <h3 style="color:var(--accent-color); text-align:center; margin-top:0; text-transform: uppercase;">Средние</h3>
            <div class="stats-summary" style="margin-top:15px; flex-wrap:wrap;">
              <div style="flex: 1; min-width: 120px;"><span style="color:var(--text-muted); font-size:0.8em;">КД (этап)</span><br><strong id="avg-kd-stage" style="font-size:1.5em; color:var(--accent-color);">0.00</strong></div>
              <div style="flex: 1; min-width: 120px;"><span style="color:var(--text-muted); font-size:0.8em;">КДА (этап)</span><br><strong id="avg-kda-stage" style="font-size:1.5em; color:var(--accent-color);">0.00</strong></div>
              <div style="flex: 1; min-width: 120px;"><span style="color:var(--text-muted); font-size:0.8em;">Очки (этап)</span><br><strong id="avg-points-stage" style="font-size:1.5em; color:var(--accent-color);">0</strong></div>
            </div>
            <div class="stats-summary" style="margin-top:15px; flex-wrap:wrap; border-top: 1px solid var(--border-color); padding-top: 15px;">
              <div style="flex: 1; min-width: 120px;"><span style="color:var(--text-muted); font-size:0.8em;">Общий КД</span><br><strong id="avg-kd-total" style="font-size:1.5em; color: var(--success-color);">0.00</strong></div>
              <div style="flex: 1; min-width: 120px;"><span style="color:var(--text-muted); font-size:0.8em;">Общий КДА</span><br><strong id="avg-kda-total" style="font-size:1.5em; color: var(--success-color);">0.00</strong></div>
              <div style="flex: 1; min-width: 120px;"><span style="color:var(--text-muted); font-size:0.8em;">Общие очки</span><br><strong id="avg-points-total" style="font-size:1.5em; color: var(--success-color);">0</strong></div>
            </div>
          </div>
        </div>
'''

    # Вставляем перед закрывающим </div> content-area
    # Находим </div>\n    </main>
    insert_point = html.find('</div>\n    </main>')
    if insert_point != -1:
        html = html[:insert_point] + missing_tabs + '\n      ' + html[insert_point:]
        print("✓ Все вкладки добавлены")
    else:
        print("❌ Точка вставки не найдена")
        # Попробуем другой вариант
        insert_point = html.rfind('</div>\n  </div>\n</div>')
        if insert_point != -1:
            html = html[:insert_point] + missing_tabs + '\n    ' + html[insert_point:]
            print("✓ Вкладки добавлены (альтернативная точка)")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'add: all missing tabs'")
print("  git push")