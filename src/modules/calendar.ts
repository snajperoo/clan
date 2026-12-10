import { supabaseClient } from '../lib/supabase'
import { state } from '../state/global'
import { filterBySeason } from './seasons'
import { showToast } from '../utils/ui'
import type { ClanCalendar } from '../types/database'

export async function loadCalendar() {
  const list = document.getElementById('calendar-list'); if (!list) return;
  list.innerHTML = 'Загрузка...';
  const { data: events, error } = await supabaseClient.from('clan_calendar')
    .select('*').order('match_date', { ascending: true }).order('tournament_number', { ascending: true });
  if (error) { list.innerHTML = `<div style="color:red">Ошибка БД: ${error.message}</div>`; return; }

  let qMatches = supabaseClient.from('clan_matches').select('stage_number');
  qMatches = filterBySeason(qMatches);
  const { data: matches } = await qMatches;
  const maxStage = matches?.length ? Math.max(...matches.map(m => m.stage_number || 0)) : 0;
  const bulkInput = document.getElementById('bulk-start-tournament') as HTMLInputElement;
  if (bulkInput) bulkInput.value = String((Math.ceil(maxStage / 3) || 0) + 1);

  const showPast = (document.getElementById('show-past-calendar') as HTMLInputElement)?.checked || false;
  const now = new Date();
  const todayStr = new Date().toISOString().split('T')[0];

  const filtered = (events as ClanCalendar[] || []).filter(e => {
    if (!(state.activeSeasonId === 'all' || Number(e.season_id) === Number(state.activeSeasonId))) return false;
    if (showPast) return true;
    if (e.match_date < todayStr) return false;
    if (e.match_date === todayStr && e.match_time) {
      const dt = new Date(`${e.match_date}T${e.match_time}`);
      if (dt < new Date(now.getTime() - 3 * 3600 * 1000)) return false;
    }
    return true;
  });

  if (filtered.length === 0) {
    list.innerHTML = '<div style="text-align:center;padding:20px;color:var(--text-muted)">Нет предстоящих турниров</div>';
    return;
  }

  const grouped: Record<string, any> = {};
  filtered.forEach(e => {
    const key = `${e.match_date}_${e.tournament_number}_${e.match_time}`;
    if (!grouped[key]) grouped[key] = { date: e.match_date, time: e.match_time, tourney: e.tournament_number, notes: e.notes, stages: [], ids: [] };
    if (e.stage_number) grouped[key].stages.push(e.stage_number);
    grouped[key].ids.push(e.id);
  });

  list.innerHTML = '';
  Object.values(grouped).forEach((g: any) => {
    const isPast = g.date < todayStr;
    const dateStr = g.date ? new Date(g.date).toLocaleDateString('ru-RU') : 'Дата не указана';
    const timeStr = g.time ? String(g.time).slice(0, 5) : '';
    const stagesStr = g.stages.length ? g.stages.sort((a: number, b: number) => a - b).join(', ') : '-';
    const idsStr = g.ids.join(',');
    const pastTag = isPast ? '<span style="color:var(--danger-color);font-size:0.8em;margin-left:10px">(ПРОШЕЛ)</span>' : '';
    list.innerHTML += `
      <div class="calendar-card" style="margin-bottom:15px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;padding:15px;background:var(--card-bg);border:1px solid var(--border-color);border-radius:4px;opacity:${isPast ? 0.5 : 1}">
        <div>
          <div style="color:var(--accent-color);font-weight:bold;font-size:1.1em">${dateStr} ${timeStr ? 'в ' + timeStr : ''} ${pastTag}</div>
          <div style="font-size:0.9em;margin-top:5px">Турнир: <strong>${g.tourney || '-'}</strong> | Этапы: <strong>${stagesStr}</strong></div>
          <div style="color:var(--text-muted);font-size:0.9em;margin-top:5px">${g.notes || ''}</div>
        </div>
        ${state.isAdmin ? `
        <div style="display:flex;gap:10px;align-items:center">
          <button class="btn" style="background:var(--accent-color);color:#000" onclick="window.moveCalendarToHistory(${g.ids[0]}, '${g.date}', ${g.tourney}, ${g.stages[0] || 1})">Провести матч</button>
          <button class="btn btn-danger" style="padding:6px 12px" onclick="window.deleteCalendarEvents([${idsStr}])">X</button>
        </div>` : ''}
      </div>`;
  });
}

export async function moveCalendarToHistory(calId: number, date: string, tourney: number, stage: number) {
  if (!state.isAdmin || !confirm('Перенести в Историю матчей?')) return;
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;
  const { error: insErr } = await supabaseClient.from('clan_matches').insert([{
    match_date: date, clan_score: 0, enemy_points: 0, enemy_name: 'Неизвестный враг',
    map_name: 'Низина', stage_number: tourney || 1, season_id: seasonId,
  }]);
  if (insErr) return showToast('Ошибка: ' + insErr.message, 'error');
  await supabaseClient.from('clan_calendar').delete().eq('id', calId);
  showToast('Турнир перенесен в Историю!', 'success');
  loadCalendar();
  (await import('./history')).loadMatchHistory();
}

export async function addUpcomingMatch() {
  if (!state.isAdmin) return;
  const date = (document.getElementById('cal-date') as HTMLInputElement).value;
  const time = (document.getElementById('cal-time') as HTMLInputElement).value;
  const tourney = parseInt((document.getElementById('cal-tournament') as HTMLInputElement).value) || null;
  const stage = parseInt((document.getElementById('cal-stage') as HTMLInputElement).value) || null;
  const notes = (document.getElementById('cal-notes') as HTMLInputElement).value.trim();
  if (!date) return showToast('Выберите дату', 'error');
  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;
  const { error } = await supabaseClient.from('clan_calendar')
    .insert([{ match_date: date, match_time: time || null, tournament_number: tourney, stage_number: stage, notes, season_id: seasonId }]);
  if (error) return showToast('Ошибка БД: ' + error.message, 'error');
  showToast('Добавлен', 'success'); loadCalendar();
}

export async function generateBulkCalendar() {
  if (!state.isAdmin) return;
  const btn = document.querySelector('button[onclick="window.generateBulkCalendar()"]') as HTMLButtonElement;
  if (btn) { btn.disabled = true; btn.innerText = 'Генерация...'; }
  const startStr = (document.getElementById('bulk-start') as HTMLInputElement).value;
  const endStr = (document.getElementById('bulk-end') as HTMLInputElement).value;
  const time = (document.getElementById('bulk-time') as HTMLInputElement).value;
  const notes = (document.getElementById('bulk-notes') as HTMLInputElement).value.trim();
  const startTourney = parseInt((document.getElementById('bulk-start-tournament') as HTMLInputElement).value) || 1;
  const restore = () => { if (btn) { btn.disabled = false; btn.innerText = 'Сгенерировать'; } };
  if (!startStr || !endStr) { restore(); return showToast('Укажите даты', 'error'); }

  const selectedDays = Array.from(document.querySelectorAll('.bulk-day:checked')).map(cb => parseInt((cb as HTMLInputElement).value));
  if (!selectedDays.length) { restore(); return showToast('Выберите дни', 'error'); }

  const seasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;
  let current = new Date(startStr); const end = new Date(endStr);
  const events: any[] = []; let currentTourney = startTourney;
  while (current <= end) {
    if (selectedDays.includes(current.getDay())) {
      const dateStr = `${current.getFullYear()}-${String(current.getMonth() + 1).padStart(2, '0')}-${String(current.getDate()).padStart(2, '0')}`;
      for (let s = 1; s <= 3; s++) events.push({ match_date: dateStr, match_time: time || null, tournament_number: currentTourney, stage_number: s, notes, season_id: seasonId });
      currentTourney++;
    }
    current.setDate(current.getDate() + 1);
  }
  if (!events.length) { restore(); return showToast('Нет дней', 'info'); }
  const { error } = await supabaseClient.from('clan_calendar').insert(events);
  restore();
  if (error) showToast('Ошибка БД: ' + error.message, 'error');
  else {
    showToast(`Добавлено ${events.length / 3} турниров`, 'success');
    (document.getElementById('bulk-start') as HTMLInputElement).value = '';
    (document.getElementById('bulk-end') as HTMLInputElement).value = '';
    loadCalendar();
  }
}

export async function deleteCalendarEvents(ids: number[]) {
  if (!state.isAdmin || !confirm('Удалить?')) return;
  for (const id of ids) await supabaseClient.from('clan_calendar').delete().eq('id', id);
  loadCalendar(); showToast('Удалено', 'success');
}
