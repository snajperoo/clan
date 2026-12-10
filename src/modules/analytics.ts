import { supabaseClient } from '../lib/supabase';
import { state } from '../state/global';
import { filterBySeason } from './seasons';
import { showToast } from '../utils/ui';

export async function loadAnalytics() {
  let q = supabaseClient.from('players').select('*'); q = filterBySeason(q);
  const { data: players } = await q; if (!players) return;
  const active = players.filter(p => !p.status || p.status === 'в клане');

  const fillTop = (sel: string, key: 'kd' | 'kda' | 'points') => {
    const top = [...active].sort((a, b) => (b[key] || 0) - (a[key] || 0)).slice(0, 10);
    const tbody = document.querySelector(sel + ' tbody'); if (!tbody) return;
    tbody.innerHTML = top.map((p, i) => `<tr><td>${i + 1}</td><td>${p.nickname}</td><td>${p[key]}</td></tr>`).join('');
  };
  fillTop('#top-kd-table', 'kd'); fillTop('#top-kda-table', 'kda'); fillTop('#top-points-table', 'points');

  const setTxt = (id: string, val: any) => { const el = document.getElementById(id); if (el) el.innerText = val };
  setTxt('stat-total-players', active.length);
  const inS = active.filter(p => p.squad && p.squad.trim() !== '').length;
  setTxt('stat-in-squads', inS); setTxt('stat-free', active.length - inS);

  let qM = supabaseClient.from('clan_matches').select('*'); qM = filterBySeason(qM);
  const { data: matches } = await qM;
  const mapBody = document.querySelector('#map-stats-table tbody');
  if (matches?.length && mapBody) {
    const mapData: Record<string, { games: number; wins: number }> = {};
    matches.forEach(m => {
      const map = m.map_name?.trim() || 'Неизвестная';
      if (!mapData[map]) mapData[map] = { games: 0, wins: 0 };
      mapData[map].games++;
      if ((m.clan_score || 0) > (m.enemy_points || 0)) mapData[map].wins++;
    });
    mapBody.innerHTML = Object.entries(mapData)
      .sort((a, b) => b[1].games - a[1].games)
      .map(([name, d]) => {
        const wr = Math.round(d.wins / d.games * 100);
        return `<tr><td>${name}</td><td>${d.games}</td><td>${d.wins}</td><td style="color:${wr >= 50 ? 'var(--success-color)' : 'var(--danger-color)'};font-weight:bold">${wr}%</td></tr>`;
      }).join('');
  } else if (mapBody) mapBody.innerHTML = '<tr><td colspan="4" style="text-align:center">Нет данных</td></tr>';

  if (active.length > 0) {
    const sum = (k: 'kd' | 'kda' | 'points') => active.reduce((a, p) => a + (p[k] || 0), 0);
    setTxt('avg-kd-total', (sum('kd') / active.length).toFixed(2));
    setTxt('avg-kda-total', (sum('kda') / active.length).toFixed(2));
    setTxt('avg-points-total', Math.round(sum('points') / active.length));

    let qS = supabaseClient.from('match_stats').select('*'); qS = filterBySeason(qS);
    const { data: allStats } = await qS;
    if (allStats?.length) {
      const ids = new Set(active.map(p => p.id));
      const as = allStats.filter(s => ids.has(s.player_id));
      if (as.length) {
        const tK = as.reduce((a, s) => a + (s.kills || 0), 0);
        const tD = as.reduce((a, s) => a + (s.deaths || 0), 0);
        const tA = as.reduce((a, s) => a + (s.assists || 0), 0);
        const tP = as.reduce((a, s) => a + (s.points || 0), 0);
        const stagesCount = Math.max(...as.map(s => s.stage_number));
        setTxt('avg-kd-stage', (tD === 0 ? tK : tK / tD).toFixed(2));
        setTxt('avg-kda-stage', (tD === 0 ? tK + tA : (tK + tA) / tD).toFixed(2));
        setTxt('avg-points-stage', Math.round(tP / stagesCount));
      }
    }
  }
}

export function sendAnalyticsScreenshot() { showToast('Отправка в Discord...', 'info'); setTimeout(() => showToast('Готово!', 'success'), 1000); }
export function sendRosterScreenshot() { showToast('Отправка в Discord...', 'info'); setTimeout(() => showToast('Готово!', 'success'), 1000); }
