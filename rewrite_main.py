import os

ROOT = r"C:\clan-site-v3"
main_path = os.path.join(ROOT, "src/main.ts")

main_content = r'''import './style.css';
import 'tom-select/dist/css/tom-select.bootstrap5.min.css';
import { state } from './state/global';
import * as seasons from './modules/seasons';
import * as data from './modules/data';
import * as auth from './modules/auth';
import * as backups from './modules/backups';
import * as profile from './modules/profile';
import * as roster from './modules/roster';
import * as attendance from './modules/attendance';
import * as missed from './modules/missed';
import * as stats from './modules/stats';
import * as compare from './modules/compare';
import * as history from './modules/history';
import * as fines from './modules/fines';
import * as analytics from './modules/analytics';
import * as recognition from './modules/recognition';

export function openTab(evt: MouseEvent, tabName: string) {
  document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
  document.getElementById(tabName)?.classList.add('active');
  document.querySelector(`.nav-item[data-tab="${tabName}"]`)?.classList.add('active');

  const title = document.getElementById('page-title');
  if (title) {
    const labels: Record<string, string> = {
      'tab-tops': 'Топы', 'tab-profile': 'База игроков', 'tab-roster': 'Состав',
      'tab-compare': 'Сравнение', 'tab-history': 'История',
      'tab-fines': 'Штрафы', 'tab-attendance': 'Посещаемость', 'tab-missed': 'Пропуски',
      'tab-stats': 'Статистика', 'tab-analytics': 'Аналитика'
    };
    title.textContent = labels[tabName] || '';
  }

  if (tabName === 'tab-roster') roster.initDragAndDrop();
  if (tabName === 'tab-profile') {
    console.log('Opening profile tab, players count:', state.allPlayers.length);
    profile.renderPlayerList();
    profile.fillPlayerSelects();
  }
  if (tabName === 'tab-compare') compare.initCompareTab();
  if (tabName === 'tab-history') history.loadMatchHistory();
  if (tabName === 'tab-fines') fines.loadFines();
  if (tabName === 'tab-attendance') attendance.loadAttendance();
  if (tabName === 'tab-missed') missed.loadAllMissed();
  if (tabName === 'tab-stats') stats.loadMatchStats();
  if (tabName === 'tab-analytics') analytics.loadAnalytics();
}

export function toggleSidebar() {
  document.getElementById('sidebar')?.classList.toggle('collapsed');
}

const w = window as any;
Object.assign(w, {
  openTab, toggleSidebar,
  switchViewingSeason: seasons.switchViewingSeason,
  openSeasonModal: seasons.openSeasonModal, createSeason: seasons.createSeason,
  checkLogin: () => auth.checkLogin(data.loadAllData, profile.loadMyProfile),
  logout: auth.logout,
  exportBackup: backups.exportBackup, importBackup: backups.importBackup, restoreFromDB: backups.restoreFromDB,
  renderPlayerList: profile.renderPlayerList, filterPlayerList: profile.filterPlayerList,
  selectPlayer: profile.selectPlayer, clearForm: profile.clearForm,
  saveProfile: profile.saveProfile, deletePlayer: profile.deletePlayer,
  recalculatePlayerStats: stats.recalculatePlayerStats,
  addPlayerNote: profile.addPlayerNote, deletePlayerNote: profile.deletePlayerNote,
  initDragAndDrop: roster.initDragAndDrop, handleDrop: roster.handleDrop, removeFromSquad: roster.removeFromSquad,
  openSquadNamesModal: roster.openSquadNamesModal, saveSquadNames: roster.saveSquadNames, clearAllSquads: roster.clearAllSquads,
  loadAttendance: attendance.loadAttendance, updateAttendance: attendance.updateAttendance,
  addTournament: attendance.addTournament, deleteTournament: attendance.deleteTournament,
  loadAllMissed: missed.loadAllMissed, updateMissedStatus: missed.updateMissedStatus,
  loadMatchStats: stats.loadMatchStats, updateMatchStat: stats.updateMatchStat,
  sortTops: profile.sortTops,
  loadMatchHistory: history.loadMatchHistory, addMatchHistory: history.addMatchHistory,
  updateMatchData: history.updateMatchData, deleteMatch: history.deleteMatch,
  loadFines: fines.loadFines, addFine: fines.addFine, toggleFineStatus: fines.toggleFineStatus, deleteFine: fines.deleteFine,
  loadAnalytics: analytics.loadAnalytics,
  sendAnalyticsScreenshot: analytics.sendAnalyticsScreenshot, sendRosterScreenshot: analytics.sendRosterScreenshot,
  openPhotoModal: recognition.openPhotoModal, closePhotoModal: recognition.closePhotoModal,
  confirmPhotoUpload: recognition.confirmPhotoUpload, saveAbsentStatuses: recognition.saveAbsentStatuses,
  goToPlayerProfile: (playerId: number) => {
    if (!state.isAdmin) return;
    document.querySelector('.nav-item[data-tab="tab-profile"]')?.dispatchEvent(new MouseEvent('click', { bubbles: true }));
    const p = state.allPlayers.find(x => x.id === playerId);
    if (p) setTimeout(() => profile.selectPlayer(p), 50);
  },
});

async function init() {
  await seasons.loadSeasons();
  await data.loadAllData();
  await backups.checkAndBackupIfStale();
  data.setupRealtimeSync(data.loadAllData, roster.initDragAndDrop, attendance.loadAttendance,
    missed.loadAllMissed, stats.loadMatchStats, history.loadMatchHistory, analytics.loadAnalytics);
}
init();
'''

with open(main_path, "w", encoding="utf-8") as f:
    f.write(main_content)

print("✓ main.ts полностью переписан (без calendar)")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'fix: rewrite main.ts clean'")
print("  git push")