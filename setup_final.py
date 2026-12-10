import os

ROOT = r"C:\clan-site-v3"

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  OK: {path}")

print("=== Финал: стили и HTML ===\n")

# ========== src/style.css ==========
write("src/style.css", r'''
:root {
  --bg-color: #0d0f0d;
  --bg-gradient: radial-gradient(circle at top left, #1a201a, #0d0f0d);
  --text-color: #d1d5d1;
  --panel-bg: rgba(25, 30, 25, 0.85);
  --card-bg: rgba(35, 40, 35, 0.9);
  --border-color: #2a3a2a;
  --accent-color: #ff9800;
  --accent-glow: rgba(255, 152, 0, 0.3);
  --success-color: #4caf50;
  --danger-color: #e53935;
  --text-muted: #7a857a;
  --input-bg: #111411;
  --radius: 4px;
  --sidebar-width: 240px;
  --sidebar-collapsed: 64px;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
img { max-width: 100%; height: auto; }

body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: var(--bg-gradient);
  background-attachment: fixed;
  color: var(--text-color);
  min-height: 100vh;
  font-size: 14px;
}

::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg-color); }
::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: var(--radius); }
::-webkit-scrollbar-thumb:hover { background: var(--accent-color); }

.app-layout { display: flex; min-height: 100vh; }

/* SIDEBAR */
.sidebar {
  width: var(--sidebar-width);
  background: var(--panel-bg);
  border-right: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  transition: width 0.3s ease;
  position: fixed;
  height: 100vh;
  z-index: 100;
  overflow: hidden;
}
.sidebar.collapsed { width: var(--sidebar-collapsed); }

.sidebar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  border-bottom: 1px solid var(--border-color);
}
.logo { display: flex; align-items: center; gap: 10px; }
.logo-icon {
  width: 32px; height: 32px;
  background: var(--accent-color);
  color: #000;
  border-radius: 6px;
  display: flex; align-items: center; justify-content: center;
  font-weight: bold; font-size: 18px;
  flex-shrink: 0;
}
.logo-text {
  font-weight: 900;
  color: var(--accent-color);
  text-transform: uppercase;
  letter-spacing: 1px;
  font-size: 14px;
  white-space: nowrap;
}
.sidebar-toggle {
  background: none; border: none;
  color: var(--text-color); cursor: pointer; padding: 4px;
}
.sidebar-toggle:hover { color: var(--accent-color); }

.sidebar-nav {
  flex: 1;
  padding: 8px;
  overflow-y: auto;
}
.nav-item {
  display: flex; align-items: center; gap: 12px;
  padding: 10px 12px;
  border-radius: var(--radius);
  cursor: pointer;
  color: var(--text-color);
  text-decoration: none;
  transition: all 0.2s;
  margin-bottom: 2px;
  white-space: nowrap;
}
.nav-item:hover { background: rgba(255, 152, 0, 0.1); color: var(--accent-color); }
.nav-item.active { background: var(--accent-color); color: #000; }
.nav-item svg { flex-shrink: 0; }

.sidebar.collapsed .logo-text,
.sidebar.collapsed .nav-label,
.sidebar.collapsed .season-selector-wrapper label,
.sidebar.collapsed .logout-btn .nav-label { display: none; }

.sidebar-footer {
  padding: 12px;
  border-top: 1px solid var(--border-color);
  display: flex; flex-direction: column; gap: 8px;
}
.season-selector-wrapper { display: flex; flex-direction: column; gap: 4px; }
.season-selector-wrapper label { font-size: 10px; color: var(--text-muted); text-transform: uppercase; }
.season-selector-wrapper select {
  background: var(--input-bg); color: var(--accent-color);
  border: 1px solid var(--border-color);
  padding: 6px; border-radius: var(--radius);
  font-family: 'Courier New', monospace;
  font-weight: bold; cursor: pointer;
}
.logout-btn {
  display: flex; align-items: center; gap: 10px;
  padding: 8px 12px;
  background: var(--danger-color); color: #fff;
  border: none; border-radius: var(--radius);
  cursor: pointer; font-weight: bold;
  font-family: inherit;
}
.logout-btn:hover { background: #ef5350; }

/* MAIN */
.main-content {
  flex: 1;
  margin-left: var(--sidebar-width);
  transition: margin-left 0.3s ease;
  display: flex; flex-direction: column;
  min-height: 100vh;
}
.sidebar.collapsed ~ .main-content { margin-left: var(--sidebar-collapsed); }

.top-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  border-bottom: 1px solid var(--border-color);
  background: var(--panel-bg);
  flex-wrap: wrap;
  gap: 10px;
}
.top-bar h1 {
  color: var(--accent-color);
  font-size: 24px;
  text-transform: uppercase;
  letter-spacing: 2px;
  text-shadow: 0 0 10px var(--accent-glow);
}

.content-area { flex: 1; padding: 24px; overflow-y: auto; }

.tab-content { display: none; animation: fadeIn 0.3s ease; }
.tab-content.active { display: block; }
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(5px); }
  to { opacity: 1; transform: translateY(0); }
}

/* TABLES */
table { width: 100%; border-collapse: collapse; margin-top: 5px; }
th, td {
  padding: 8px 10px; text-align: left; font-size: 0.9em;
  border-bottom: 1px solid var(--border-color);
  font-family: 'Courier New', monospace;
}
th {
  background-color: #111411; color: var(--accent-color);
  font-weight: bold; text-transform: uppercase;
  font-size: 0.85em; letter-spacing: 1px;
  border-bottom: 2px solid var(--accent-color);
}
tr:hover { background-color: rgba(255, 152, 0, 0.05); }

/* BUTTONS */
.btn {
  padding: 8px 15px; border-radius: var(--radius); border: none;
  background: var(--success-color); color: #000;
  font-weight: bold; text-transform: uppercase;
  cursor: pointer; transition: all 0.2s;
  font-family: 'Courier New', monospace; font-size: 0.85em;
}
.btn:hover { background: #66bb6a; box-shadow: 0 0 10px rgba(76, 175, 80, 0.4); }
.btn-danger { background: var(--danger-color); color: #fff; }
.btn-danger:hover { background: #ef5350; }
.btn-sm { padding: 6px 10px; font-size: 0.75em; }

/* FORMS */
.form-group { margin-bottom: 10px; }
.form-group label {
  display: block; margin-bottom: 5px;
  color: var(--text-muted); font-size: 0.8em;
  font-weight: bold; text-transform: uppercase; letter-spacing: 1px;
}
.form-group input:not([type="checkbox"]):not([type="time"]):not([type="date"]),
.form-group select {
  width: 100%; padding: 8px 10px; border-radius: var(--radius);
  border: 1px solid var(--border-color);
  background: var(--input-bg); color: var(--text-color);
  font-size: 0.95em; font-family: 'Courier New', monospace;
}
.form-group input[type="date"], .form-group input[type="time"] {
  width: 100%; padding: 7px 10px; border-radius: var(--radius);
  border: 1px solid var(--border-color);
  background: var(--input-bg); color: var(--text-color);
  font-size: 0.95em; font-family: 'Courier New', monospace;
}
.form-group input:focus, .form-group select:focus {
  outline: none; border-color: var(--accent-color);
  box-shadow: 0 0 8px var(--accent-glow);
}
.checkbox-group { display: flex; align-items: center; gap: 8px; margin-top: 15px; }
.checkbox-group input[type="checkbox"] { width: 18px; height: 18px; cursor: pointer; accent-color: var(--accent-color); }
.checkbox-group label { margin: 0; cursor: pointer; color: var(--text-color); font-size: 0.95em; font-weight: bold; text-transform: uppercase; }

/* MODALS */
.modal-overlay {
  display: flex; position: fixed; top: 0; left: 0;
  width: 100%; height: 100%;
  background: rgba(0,0,0,0.85);
  z-index: 2000;
  justify-content: center; align-items: center;
  backdrop-filter: blur(5px);
  animation: fadeIn 0.2s;
}
.modal-content {
  background: var(--panel-bg); padding: 25px;
  border-radius: var(--radius);
  width: 100%; max-width: 500px;
  border: 1px solid var(--accent-color);
  box-shadow: 0 0 30px rgba(255, 152, 0, 0.2);
}
.search-input {
  width: 100%; padding: 8px 12px; border-radius: var(--radius);
  border: 1px solid var(--border-color);
  background: var(--input-bg); color: var(--text-color);
  font-size: 0.95em; margin-bottom: 15px;
  font-family: 'Courier New', monospace;
}
.search-input:focus {
  outline: none; border-color: var(--accent-color);
  box-shadow: 0 0 8px var(--accent-glow);
}

/* TOAST */
#toast-container {
  position: fixed; top: 20px; right: 20px;
  z-index: 9999; display: flex; flex-direction: column; gap: 10px;
}
.toast {
  padding: 12px 20px; border-radius: var(--radius);
  font-weight: bold; box-shadow: 0 10px 30px rgba(0,0,0,0.5);
  animation: slideIn 0.3s ease, fadeOut 0.3s ease 2.7s forwards;
  display: flex; align-items: center; gap: 10px;
  min-width: 250px; color: #000;
  text-transform: uppercase;
  font-family: 'Courier New', monospace; font-size: 0.9em;
}
.toast-success { background: var(--success-color); border-left: 5px solid #2e7d32; }
.toast-error { background: var(--danger-color); color: #fff; border-left: 5px solid #b71c1c; }
.toast-info { background: var(--accent-color); border-left: 5px solid #e65100; }
@keyframes slideIn { from { transform: translateX(100%); opacity: 0; } to { transform: translateX(0); opacity: 1; } }
@keyframes fadeOut { from { opacity: 1; } to { opacity: 0; } }

/* ADMIN */
.admin-only { display: none !important; }
body.is-admin .admin-only { display: flex !important; }

/* TOMSELECT */
.ts-wrapper .ts-control {
  background-color: var(--input-bg) !important;
  border: 1px solid var(--border-color) !important;
  color: var(--text-color) !important;
  border-radius: var(--radius) !important;
  padding: 6px 10px !important;
  box-shadow: none !important;
  font-family: 'Courier New', monospace; font-size: 0.9em;
}
.ts-wrapper.focus .ts-control {
  border-color: var(--accent-color) !important;
  box-shadow: 0 0 10px var(--accent-glow) !important;
}
.ts-dropdown {
  background-color: var(--panel-bg) !important;
  border: 1px solid var(--border-color) !important;
  color: var(--text-color) !important;
  border-radius: var(--radius) !important;
  backdrop-filter: blur(15px);
  font-family: 'Courier New', monospace; font-size: 0.9em;
}
.ts-dropdown .option { padding: 6px 10px; color: var(--text-color); }
.ts-dropdown .option.active { background-color: rgba(255, 152, 0, 0.2) !important; color: var(--accent-color) !important; }
.ts-dropdown .option:hover { background-color: rgba(255,255,255,0.05); }
.ts-control > input { color: var(--text-color) !important; }

/* PROFILE LAYOUT */
.profile-layout { display: flex; gap: 20px; height: calc(100vh - 200px); }
.player-list-panel { width: 380px; background: var(--card-bg); border-radius: var(--radius); display: flex; flex-direction: column; border: 1px solid var(--border-color); overflow: hidden; }
.player-list-header { padding: 12px 15px; background: #111411; border-bottom: 1px solid var(--border-color); display: flex; justify-content: space-between; align-items: center; }
.player-list { flex: 1; overflow-y: auto; padding: 8px; }
.player-item { padding: 10px 12px; margin-bottom: 6px; background: #1a1e1a; border-radius: var(--radius); cursor: pointer; border: 1px solid var(--border-color); display: flex; justify-content: space-between; align-items: center; transition: all 0.2s; font-family: 'Courier New', monospace; font-size: 0.95em; }
.player-item:hover, .player-item.active { border-color: var(--accent-color); background: rgba(255, 152, 0, 0.1); transform: translateX(3px); }
.profile-form-panel { flex: 1; background: var(--card-bg); border-radius: var(--radius); padding: 20px; border: 1px solid var(--border-color); overflow-y: auto; }
.form-grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-bottom: 10px; }
.form-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; }
.form-section-title { grid-column: 1 / -1; color: var(--accent-color); margin: 15px 0 10px 0; border-bottom: 2px dashed var(--border-color); padding-bottom: 5px; font-size: 1.1em; text-transform: uppercase; letter-spacing: 1px; }

/* ROSTER */
.roster-layout { display: flex; gap: 15px; align-items: flex-start; }
.roster-board { flex: 1; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 15px; align-items: start; }
.squad-card { background: var(--card-bg); border-radius: var(--radius); padding: 12px; border: 1px solid var(--border-color); height: max-content; display: flex; flex-direction: column; }
.squad-title { text-align: center; color: var(--accent-color); font-weight: bold; margin-bottom: 10px; padding-bottom: 8px; border-bottom: 2px solid var(--border-color); text-transform: uppercase; letter-spacing: 1px; font-size: 1em; }
.role-slot { display: flex; justify-content: space-between; align-items: center; padding: 8px 10px; margin-bottom: 4px; border-radius: var(--radius); background: #111411; border: 1px solid var(--border-color); min-height: 40px; transition: 0.2s; }
.role-slot.drag-over { border-color: var(--success-color); background: rgba(76, 175, 80, 0.1); transform: scale(1.02); }
.role-slot span { font-size: 0.9em; font-weight: bold; word-break: break-word; font-family: 'Courier New', monospace; }
.free-players-panel { width: 300px; background: var(--card-bg); border-radius: var(--radius); padding: 15px; border: 1px solid var(--border-color); position: sticky; top: 10px; min-height: 200px; }
.free-player-item { background: #111411; padding: 8px 10px; border-radius: var(--radius); margin-bottom: 6px; cursor: grab; border: 1px solid var(--border-color); display: flex; justify-content: space-between; transition: 0.2s; font-family: 'Courier New', monospace; font-weight: bold; font-size: 0.9em;}
.free-player-item:hover { border-color: var(--accent-color); }
.free-player-item.dragging { opacity: 0.5; transform: scale(0.95); }

/* ATTENDANCE & STATS */
.attendance-table, .stats-table { width: 100%; border-collapse: collapse; background: transparent; }
.attendance-table th, .attendance-table td, .stats-table th, .stats-table td { padding: 6px; text-align: center; font-size: 0.85em; border: 1px solid var(--border-color); background: var(--card-bg); font-family: 'Courier New', monospace; }
.attendance-table th, .stats-table th { background: #111411; color: var(--accent-color); }
.attendance-table tr td:first-child, .stats-table tr td:first-child { text-align: left; font-weight: bold; }
.attendance-table select { width: 100%; padding: 4px; background: var(--input-bg); color: var(--text-color); border: 1px solid var(--border-color); border-radius: var(--radius); font-family: 'Courier New', monospace; font-size: 0.9em; }
.stats-table input { width: 40px; padding: 4px; background: var(--input-bg); color: var(--text-color); border: 1px solid var(--border-color); border-radius: var(--radius); text-align: center; font-family: 'Courier New', monospace; font-size: 0.9em; }

.status-1 { color: var(--success-color); font-weight: bold; }
.status-2 { color: var(--danger-color); font-weight: bold; }
.status-3 { color: var(--accent-color); font-weight: bold; }
.stage-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px; flex-wrap: wrap; gap: 10px; }

/* ANALYTICS */
.analytics-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }
.analytics-card { background: var(--card-bg); border-radius: var(--radius); padding: 20px; border: 1px solid var(--border-color); }
.analytics-card table { border-collapse: collapse; }
.analytics-card th, .analytics-card td { padding: 8px; border-bottom: 1px solid var(--border-color); text-align: left; }
.analytics-card td:first-child { font-weight: bold; color: var(--accent-color); width: 30px; }
.stats-summary { display: flex; justify-content: space-around; text-align: center; font-size: 1.1em; margin-top: 15px; flex-wrap: wrap; gap: 15px; }
.stats-summary div { background: var(--card-bg); padding: 15px 20px; border-radius: var(--radius); border: 1px solid var(--border-color); }

/* COMPARE */
.compare-table { width: 100%; border-collapse: collapse; margin-top: 20px; background: var(--card-bg); border-radius: var(--radius); overflow: hidden; border: 1px solid var(--border-color); }
.compare-table th, .compare-table td { padding: 10px 15px; text-align: center; border-bottom: 1px solid var(--border-color); font-family: 'Courier New', monospace; font-size: 0.9em; }
.compare-table th { background: #111411; font-size: 1em; color: var(--text-color); font-weight: bold; text-transform: uppercase; }
.compare-table th:first-child { text-align: left; color: var(--text-muted); width: 25%; }
.compare-table td:first-child { text-align: left; font-weight: 500; color: var(--text-muted); }
.compare-table tr:hover { background: rgba(255,152,0,0.05); }
.compare-winner { color: var(--success-color); font-weight: bold; text-shadow: 0 0 5px rgba(76, 175, 80, 0.4); }

/* HISTORY */
.horizontal-history { display: flex; flex-direction: row; gap: 15px; overflow-x: auto; padding: 10px 0; scroll-behavior: smooth; }
.history-card { min-width: 260px; background: var(--card-bg); border-radius: var(--radius); padding: 15px; border: 1px solid var(--border-color); display: flex; flex-direction: column; gap: 5px; }
.history-card.win { border-color: var(--success-color); }
.history-card.loss { border-color: var(--danger-color); }

/* CALENDAR */
.calendar-card { margin-bottom: 15px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; padding: 15px; background: var(--card-bg); border: 1px solid var(--border-color); border-radius: 4px; }

/* TOURNAMENT GROUPS */
details.tournament-group { margin-bottom: 15px; background: var(--bg-color); border: 1px solid var(--border-color); border-radius: var(--radius); }
details.tournament-group summary { padding: 10px 15px; background: var(--card-bg); cursor: pointer; font-weight: bold; color: var(--accent-color); text-transform: uppercase; border-radius: var(--radius); outline: none; font-size: 1.05em; }
details.tournament-group[open] summary { border-bottom: 1px solid var(--border-color); border-radius: var(--radius) var(--radius) 0 0; }
.tournament-content { padding: 15px; overflow-x: auto; }

/* BADGES */
.badge-coach { background: #4caf50; color: #000; padding: 2px 8px; border-radius: 12px; font-size: 0.85em; font-weight: bold; margin-left: 8px; display: inline-block; }
.badge-tk { background: #9cdcfe; color: #000; padding: 2px 8px; border-radius: 12px; font-size: 0.85em; font-weight: bold; margin-left: 4px; display: inline-block; }

/* MISSED */
.missed-select { padding: 4px; border-radius: var(--radius); background: var(--input-bg); color: var(--text-color); border: 1px solid var(--border-color); font-size: 0.85em; font-family: 'Courier New', monospace; }

/* RESPONSIVE */
@media (max-width: 768px) {
  .sidebar { width: var(--sidebar-collapsed); }
  .sidebar .logo-text, .sidebar .nav-label { display: none; }
  .main-content { margin-left: var(--sidebar-collapsed); }
  .profile-layout { flex-direction: column; height: auto; }
  .player-list-panel { width: 100%; max-height: 400px; }
  .roster-layout { flex-direction: column; }
  .free-players-panel { width: 100%; position: static; }
  .form-grid-2, .form-grid-3 { grid-template-columns: 1fr; }
}
''')

# ========== index.html ==========
write("index.html", r'''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>STALZONE КЛАН</title>
</head>
<body>
  <div id="toast-container"></div>

  <div class="app-layout">
    <!-- БОКОВОЕ МЕНЮ -->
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

    <!-- ОСНОВНОЙ КОНТЕНТ -->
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

        <!-- СОСТАВ -->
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

        <!-- КАЛЕНДАРЬ -->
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

        <!-- ШТРАФЫ -->
        <div id="tab-fines" class="tab-content admin-only">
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
        <div id="tab-attendance" class="tab-content admin-only">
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
        <div id="tab-missed" class="tab-content admin-only">
          <div class="stage-header"><h2 style="color:var(--danger-color); margin:0; text-transform: uppercase;">Пропуски</h2></div>
          <div style="overflow-x: auto;"><table class="attendance-table"><thead><tr><th style="width: 20%;">Боец</th><th style="width: 15%;">Кол-во</th><th style="width: 65%;">Детали</th></tr></thead><tbody id="missed-table-body"></tbody></table></div>
        </div>

        <!-- СТАТИСТИКА -->
        <div id="tab-stats" class="tab-content admin-only">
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
''')

print("\n" + "="*50)
print("ПРОЕКТ ПОЛНОСТЬЮ ГОТОВ!")
print("="*50)
print("\nСледующие шаги:")
print("1. Открой .env и вставь свой VITE_SUPABASE_ANON_KEY")
print("2. Запусти: npm run dev")
print("3. Открой http://localhost:3000")
print("\nДля деплоя на Vercel:")
print("  git init")
print("  git add .")
print("  git commit -m 'initial'")
print("  git branch -M main")
print("  git remote add origin https://github.com/snajperoo/clan.git")
print("  git push -u origin main --force")