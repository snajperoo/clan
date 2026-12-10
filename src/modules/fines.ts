import { supabaseClient } from '../lib/supabase';
import { state } from '../state/global';
import { showToast, escapeHtml } from '../utils/ui';
import type { Fine } from '../types/database';

export async function loadFines() {
  const { data } = await supabaseClient.from('fines').select('*, players(nickname)').order('created_at', { ascending: false });
  const tb = document.getElementById('fines-table-body'); if (!tb) return;
  tb.innerHTML = (data as Fine[] || []).map(f => `
    <tr>
      <td><strong>${escapeHtml(f.players?.nickname || '??')}</strong></td>
      <td>${escapeHtml(f.reason)}</td>
      <td style="color:red">${f.amount} RUB</td>
      <td class="${f.status === 'open' ? 'status-1' : 'status-3'}">${f.status === 'open' ? 'Открыт' : 'Закрыт'}</td>
      <td>
        <button class="btn" style="padding:4px 8px" onclick="window.toggleFineStatus(${f.id}, '${f.status}')">${f.status === 'open' ? 'Закрыть' : 'Открыть'}</button>
        <button class="btn btn-danger" style="padding:4px 8px" onclick="window.deleteFine(${f.id})">X</button>
      </td>
    </tr>`).join('');
}

export async function addFine() {
  const pid = (document.getElementById('fine-player') as HTMLSelectElement).value;
  const r = (document.getElementById('fine-reason') as HTMLInputElement).value.trim();
  const a = parseInt((document.getElementById('fine-amount') as HTMLInputElement).value) || 0;
  if (!pid || !r) return showToast('Выберите игрока', 'error');
  await supabaseClient.from('fines').insert([{ player_id: pid, reason: r, amount: a, status: 'open' }]);
  showToast('Добавлен', 'success');
  (document.getElementById('fine-reason') as HTMLInputElement).value = '';
  (document.getElementById('fine-amount') as HTMLInputElement).value = '';
  loadFines();
}

export async function toggleFineStatus(id: number, st: string) {
  await supabaseClient.from('fines').update({ status: st === 'open' ? 'closed' : 'open' }).eq('id', id);
  loadFines();
}
export async function deleteFine(id: number) {
  if (confirm('Удалить?')) { await supabaseClient.from('fines').delete().eq('id', id); loadFines(); }
}
