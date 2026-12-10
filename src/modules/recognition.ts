import { supabaseClient } from '../lib/supabase';
import { state } from '../state/global';
import { showToast, compressImage } from '../utils/ui';
import { findBestPlayerMatch } from '../utils/fuzzy';
import { loadAttendance } from './attendance';
import { loadMatchStats } from './stats';

export function openPhotoModal(input: HTMLInputElement) {
  if (!input.files || !input.files.length) return;
  state.currentPhotoFiles = Array.from(input.files);

  const preview = document.getElementById('photo-preview');
  const oldStage = document.getElementById('modal-stage');
  if (oldStage?.parentElement) oldStage.parentElement.style.display = 'none';

  if (preview) {
    preview.innerHTML = ''; preview.style.display = 'flex';
    preview.style.flexDirection = 'column'; preview.style.gap = '10px';
    let maxTourney = Math.max(1, Math.ceil(state.maxAttendanceStage / 3));

    state.currentPhotoFiles.forEach((file, index) => {
      const block = document.createElement('div');
      block.style.cssText = 'display:flex;align-items:center;gap:10px;background:var(--input-bg);padding:10px;border-radius:var(--radius);border:1px solid var(--border-color);flex-wrap:wrap';
      const img = document.createElement('img');
      img.style.cssText = 'width:50px;height:50px;object-fit:cover;border-radius:4px';
      const reader = new FileReader();
      reader.onload = e => { img.src = e.target?.result as string; };
      reader.readAsDataURL(file);

      const name = document.createElement('span');
      name.textContent = file.name;
      name.style.cssText = 'font-size:0.8em;color:var(--text-muted);flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:100px';

      const tourneySel = document.createElement('select');
      tourneySel.className = 'photo-tourney-select'; tourneySel.style.cssText = 'padding:4px;font-size:0.8em';
      for (let i = 1; i <= Math.max(maxTourney, 5); i++) {
        const o = document.createElement('option'); o.value = String(i); o.textContent = `Турнир ${i}`;
        if (i === maxTourney) o.selected = true; tourneySel.appendChild(o);
      }
      const stageSel = document.createElement('select');
      stageSel.className = 'photo-stage-select'; stageSel.style.cssText = 'padding:4px;font-size:0.8em';
      for (let i = 1; i <= 3; i++) {
        const o = document.createElement('option'); o.value = String(i); o.textContent = `Этап ${i}`;
        if (i === index + 1 && i <= 3) o.selected = true; stageSel.appendChild(o);
      }
      const controls = document.createElement('div');
      controls.style.cssText = 'display:flex;gap:5px';
      controls.append(tourneySel, stageSel);
      block.append(img, name, controls);
      preview.appendChild(block);
    });
  }
  const m = document.getElementById('photo-modal'); if (m) m.style.display = 'flex';
}

export function closePhotoModal() {
  const m = document.getElementById('photo-modal'); if (m) m.style.display = 'none';
  (document.getElementById('attendance-photo') as HTMLInputElement).value = '';
  state.currentPhotoFiles = [];
  const preview = document.getElementById('photo-preview');
  if (preview) { preview.innerHTML = ''; preview.style.display = 'none'; }
  const oldStage = document.getElementById('modal-stage');
  if (oldStage?.parentElement) oldStage.parentElement.style.display = 'block';
}

async function recognizeNicks(base64: string): Promise<string[]> {
  const { data, error } = await supabaseClient.functions.invoke('recognize', {
    body: { image: base64, mode: 'attendance' },
  });
  if (error) throw new Error(error.message || 'Edge function error');
  const arr = Array.isArray(data) ? data : data?.nicks || [];
  return arr.filter((x: any) => typeof x === 'string');
}

export async function confirmPhotoUpload() {
  if (!state.currentPhotoFiles.length) return showToast('Файлы не выбраны', 'error');

  const tourneySelects = document.querySelectorAll('.photo-tourney-select');
  const stageSelects = document.querySelectorAll('.photo-stage-select');
  const uploads: { file: File; globalStage: number }[] = [];
  tourneySelects.forEach((sel, i) => {
    const tourney = parseInt((sel as HTMLSelectElement).value, 10);
    const stage = parseInt((stageSelects[i] as HTMLSelectElement)?.value, 10);
    if (!Number.isInteger(tourney) || !Number.isInteger(stage) || stage < 1 || stage > 3) return;
    if (state.currentPhotoFiles[i]) uploads.push({ file: state.currentPhotoFiles[i], globalStage: (tourney - 1) * 3 + stage });
  });
  if (!uploads.length) return showToast('Не удалось определить турнир/этап', 'error');

  showToast(`Сжатие и отправка ${uploads.length} фото...`, 'info');
  closePhotoModal();

  state.pendingMatchedPlayers = []; state.pendingAbsentPlayers = [];
  let currentUploadStage: number | null = null;
  const currentSeasonId = (state.activeSeasonId === 'all' || !state.activeSeasonId) ? 1 : state.activeSeasonId;

  for (const upload of uploads) {
    try {
      const base64Data = await compressImage(upload.file);
      const foundNicks = await recognizeNicks(base64Data);
      if (!foundNicks.length) { showToast(`ИИ не нашел ников (Этап ${upload.globalStage})`, 'info'); continue; }

      currentUploadStage = upload.globalStage;
      const matchedIds = new Set<number>();
      foundNicks.forEach(raw => {
        const match = findBestPlayerMatch(raw, state.activePlayers);
        if (match && !matchedIds.has(match.id)) { matchedIds.add(match.id); state.pendingMatchedPlayers.push(match); }
      });
      state.activePlayers.filter(p => !matchedIds.has(p.id)).forEach(p => {
        const existing = state.allAttendance.find(a => a.player_id === p.id && a.tournament_number === upload.globalStage);
        state.pendingAbsentPlayers.push({ id: p.id, nickname: p.nickname, existingStatus: existing?.status || 'Не пришел' });
      });
    } catch (err: any) { showToast('Ошибка ИИ: ' + err.message, 'error'); }
  }

  if (state.pendingMatchedPlayers.length && currentUploadStage) {
    for (const p of state.pendingMatchedPlayers) {
      await supabaseClient.from('attendance').upsert(
        { player_id: p.id, tournament_number: currentUploadStage, status: 'Пришел', season_id: currentSeasonId },
        { onConflict: 'player_id, tournament_number, season_id' }
      );
    }
    showToast(`Отмечено "Пришел": ${state.pendingMatchedPlayers.length}`, 'success');
  }
  if (state.pendingAbsentPlayers.length && currentUploadStage) {
    state.currentAbsentStage = currentUploadStage; state.pendingSeasonId = currentSeasonId;
    openAbsentModal();
  } else { loadAttendance(); loadMatchStats(); }
}

function openAbsentModal() {
  const list = document.getElementById('absent-players-list'); if (!list) return;
  list.innerHTML = '';
  state.pendingAbsentPlayers.forEach((p: any) => {
    const div = document.createElement('div');
    div.style.cssText = 'display:flex;justify-content:space-between;align-items:center;padding:8px;border-bottom:1px solid var(--border-color)';
    div.innerHTML = `<span style="font-weight:bold;font-family:'Courier New',monospace">${p.nickname}</span>
      <select id="absent-select-${p.id}" style="width:140px;padding:4px;background:var(--input-bg);color:var(--text-color);border:1px solid var(--border-color);border-radius:4px">
        <option value="Не пришел" ${p.existingStatus === 'Не пришел' ? 'selected' : ''}>Не пришел</option>
        <option value="Отгул" ${p.existingStatus === 'Отгул' ? 'selected' : ''}>Отгул</option>
        <option value="Пришел" ${p.existingStatus === 'Пришел' ? 'selected' : ''}>Пришел</option>
      </select>`;
    list.appendChild(div);
  });
  const m = document.getElementById('absent-modal'); if (m) m.style.display = 'flex';
}

export async function saveAbsentStatuses() {
  if (!state.currentAbsentStage || !state.pendingAbsentPlayers.length) {
    const m = document.getElementById('absent-modal'); if (m) m.style.display = 'none'; return;
  }
  let updated = 0;
  for (const p of state.pendingAbsentPlayers) {
    const sel = document.getElementById(`absent-select-${p.id}`) as HTMLSelectElement;
    const status = sel?.value || 'Не пришел';
    const { error } = await supabaseClient.from('attendance').upsert(
      { player_id: p.id, tournament_number: state.currentAbsentStage, status, season_id: state.pendingSeasonId },
      { onConflict: 'player_id, tournament_number, season_id' }
    );
    if (!error) updated++;
  }
  const m = document.getElementById('absent-modal'); if (m) m.style.display = 'none';
  showToast(`Статусы сохранены (${updated})`, 'success');
  state.pendingAbsentPlayers = []; state.pendingMatchedPlayers = []; state.currentAbsentStage = null;
  loadAttendance(); loadMatchStats();
  if (document.getElementById('tab-history')?.classList.contains('active')) (await import('./history')).loadMatchHistory();
}
