import os

ROOT = r"C:\clan-site-v3"

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  OK: {path}")

print("=== Создание файлов ===\n")

# ========== package.json ==========
write("package.json", r'''{
  "name": "clan-site-v3",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "@supabase/supabase-js": "^2.45.4",
    "chart.js": "^4.4.4",
    "html2canvas": "^1.4.1",
    "tom-select": "^2.3.1"
  },
  "devDependencies": {
    "typescript": "^5.5.4",
    "vite": "^5.4.2"
  }
}
''')

# ========== tsconfig.json ==========
write("tsconfig.json", r'''{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "strict": false,
    "noUnusedLocals": false,
    "noUnusedParameters": false
  },
  "include": ["src"]
}
''')

# ========== vite.config.ts ==========
write("vite.config.ts", r'''import { defineConfig } from 'vite'
export default defineConfig({
  build: { outDir: 'dist', sourcemap: false },
  server: { port: 3000 },
})
''')

# ========== .env ==========
write(".env", r'''VITE_SUPABASE_URL=https://zrtolmvlnhayiwbtobmk.supabase.co
VITE_SUPABASE_ANON_KEY=ВСТАВЬ_СЮДА_КЛЮЧ_ИЗ_SUPABASE
''')

# ========== src/lib/supabase.ts ==========
write("src/lib/supabase.ts", r'''import { createClient } from '@supabase/supabase-js'

const url = import.meta.env.VITE_SUPABASE_URL as string
const key = import.meta.env.VITE_SUPABASE_ANON_KEY as string

if (!url || !key) throw new Error('Missing VITE_SUPABASE_URL or VITE_SUPABASE_ANON_KEY in .env')

export const supabaseClient = createClient(url, key)
''')

# ========== src/types/database.ts ==========
write("src/types/database.ts", r'''export interface Player {
  id: number
  nickname: string
  discord_id?: string
  kd: number
  kda: number
  points: number
  has_sledgehammer: boolean
  speed_combat?: number
  penetration_combat?: number
  speed_combined?: number
  penetration_combined?: number
  status?: string
  squad?: string
  role?: string
  main_rifle?: string
  main_smg?: string
  sniper?: string
  secondary_pistol?: string
  machine_gun?: string
  shotgun?: string
  armor_combat?: string
  armor_combined?: string
  season_id?: number
}

export interface Season { id: number; name: string; is_active: boolean }
export interface Attendance { id?: number; player_id: number; tournament_number: number; status: string; season_id: number }
export interface MatchStat { id?: number; player_id: number; stage_number: number; kills: number; deaths: number; assists: number; points: number; season_id: number }
export interface ClanMatch { id: number; match_date?: string; clan_score: number; enemy_points: number; enemy_name?: string; map_name?: string; stage_number?: number; gears_earned?: number | null; season_id: number }
export interface Fine { id: number; player_id: number; reason: string; amount: number; status: 'open' | 'closed'; created_at?: string; players?: { nickname: string } }
export interface ClanCalendar { id: number; match_date: string; match_time?: string; tournament_number?: number; stage_number?: number; notes?: string; season_id: number }
export interface PlayerNote { id: number; player_id: number; note_type: 'coach' | 'timekeeper'; content: string; created_at?: string }
export interface ClanSetting { key: string; value: any }
export interface Backup { id: number; data: Record<string, any[]>; size_bytes: number; created_at?: string }
export interface Weapon { name: string }
export interface ArmorItem { name: string; type?: string }
''')

# ========== src/config/tiers.ts ==========
write("src/config/tiers.ts", r'''export interface TierSettings { name: string; minRating: number; winGears: number; lossGears: number }

export const TIER_SETTINGS: TierSettings[] = [
  { name: 'E', minRating: 0,    winGears: 1250,  lossGears: 500  },
  { name: 'D', minRating: 1250, winGears: 1750,  lossGears: 500  },
  { name: 'C', minRating: 1450, winGears: 2400,  lossGears: 800  },
  { name: 'B', minRating: 1650, winGears: 3300,  lossGears: 1200 },
  { name: 'A', minRating: 1850, winGears: 4700,  lossGears: 1800 },
  { name: 'S', minRating: 2050, winGears: 7000,  lossGears: 3000 },
]

export function getTierData(rating: number): TierSettings {
  let current = TIER_SETTINGS[0]
  for (const t of TIER_SETTINGS) if (rating >= t.minRating) current = t
  return current
}
''')

# ========== src/config/squads.ts ==========
write("src/config/squads.ts", r'''export interface SquadConfig { name: string; roles: string[] }

export const SQUADS_CONFIG: SquadConfig[] = [
  { name: '1 Штурмовой отряд', roles: ['Командир отряда', 'Зам. командира отряда', 'Боец 1', 'Боец 2', 'Боец 3', 'Запас'] },
  { name: '2 Штурмовой отряд', roles: ['Командир отряда', 'Зам. командира отряда', 'Боец 1', 'Боец 2', 'Боец 3', 'Запас'] },
  { name: '3 Штурмовой отряд', roles: ['Командир отряда', 'Зам. командира отряда', 'Боец 1', 'Боец 2', 'Боец 3', 'Запас'] },
  { name: '4 Отряд поддержки', roles: ['Командир отряда', 'Зам. командира отряда', 'Боец 1', 'Боец 2', 'Боец 3', 'Запас'] },
  { name: '5 Отряд поддержки', roles: ['Командир отряда', 'Зам. командира отряда', 'Боец 1', 'Боец 2', 'Боец 3', 'Запас'] },
  { name: '6 Отряд ралики',    roles: ['Командир отряда', 'Зам. командира отряда', 'Боец 1', 'Боец 2', 'Боец 3', 'Запас'] },
]
''')

# ========== src/state/global.ts ==========
write("src/state/global.ts", r'''import type { Player, Season, Attendance, Fine, PlayerNote } from '../types/database'
import { SQUADS_CONFIG } from '../config/squads'

export const state = {
  allPlayers: [] as Player[],
  activePlayers: [] as Player[],
  allFines: [] as Fine[],
  allAttendance: [] as Attendance[],
  allNotes: [] as PlayerNote[],
  allSeasons: [] as Season[],
  activeSeasonId: null as number | 'all' | null,
  currentEditId: null as number | null,
  maxAttendanceStage: 3,
  isAdmin: false,
  currentPhotoFiles: [] as File[],
  pendingAbsentPlayers: [] as any[],
  pendingMatchedPlayers: [] as Player[],
  currentAbsentStage: null as number | null,
  pendingSeasonId: null as number | null,
  currentSortColumn: 'kd',
  currentSortDirection: 'desc' as 'asc' | 'desc',
  myChart: null as any,
  SQUADS_CONFIG: SQUADS_CONFIG.map(s => ({ ...s, roles: [...s.roles] })),
}

export const ADMIN_SECRET_CODE = 'ADMIN123'
export const BACKUP_RETENTION = 30
export const BACKUP_TABLES = ['players', 'attendance', 'match_stats', 'clan_matches', 'fines', 'clan_calendar', 'player_notes', 'clan_settings', 'seasons'] as const
export const STATUS_PRIORITY: Record<string, number> = { 'в клане': 1, 'в обработке': 2, 'кикнут': 3 }
''')

# ========== src/utils/fuzzy.ts ==========
write("src/utils/fuzzy.ts", r'''import type { Player } from '../types/database'

export function levenshteinDistance(a: string, b: string): number {
  if (a.length === 0) return b.length
  if (b.length === 0) return a.length
  const matrix: number[][] = []
  for (let i = 0; i <= b.length; i++) matrix[i] = [i]
  for (let j = 0; j <= a.length; j++) matrix[0][j] = j
  for (let i = 1; i <= b.length; i++) {
    for (let j = 1; j <= a.length; j++) {
      matrix[i][j] = b.charAt(i - 1) === a.charAt(j - 1)
        ? matrix[i - 1][j - 1]
        : Math.min(matrix[i - 1][j - 1] + 1, matrix[i][j - 1] + 1, matrix[i - 1][j] + 1)
    }
  }
  return matrix[b.length][a.length]
}

export function findBestPlayerMatch(recognizedNick: string, playersList: Player[]): Player | null {
  let best: Player | null = null
  let minDist = 999
  const normRec = recognizedNick.toLowerCase().replace(/[^a-zа-я0-9_]/g, '')

  for (const p of playersList) {
    const normDb = p.nickname.toLowerCase().replace(/[^a-zа-я0-9_]/g, '')
    if (normRec === normDb) return p
    if ((normDb.includes(normRec) || normRec.includes(normDb)) && Math.abs(normRec.length - normDb.length) <= 3) return p
    const dist = levenshteinDistance(normRec, normDb)
    const maxAllowed = Math.floor(normDb.length / 3) + 1
    if (dist < minDist && dist <= maxAllowed) { minDist = dist; best = p }
  }
  return best
}
''')

# ========== src/utils/ui.ts ==========
write("src/utils/ui.ts", r'''import TomSelect from 'tom-select'

export function showToast(message: string, type: 'success' | 'error' | 'info' = 'success') {
  const container = document.getElementById('toast-container')
  if (!container) return
  const toast = document.createElement('div')
  toast.className = 'toast toast-' + type
  const icon = type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️'
  toast.innerHTML = '<span style="font-size:1.2em">' + icon + '</span> <span>' + message + '</span>'
  container.appendChild(toast)
  setTimeout(() => toast.remove(), 3000)
}

export function initSearchableSelect(id: string, direction: 'up' | 'down' = 'up') {
  const el = document.getElementById(id) as HTMLSelectElement | null
  if (!el) return
  if ((el as any).tomselect) (el as any).tomselect.destroy()
  new TomSelect(el, { create: false, sortField: { field: 'text', direction: 'asc' }, maxItems: 1, dropdownDirection: direction })
}

export function escapeHtml(value: unknown): string {
  return String(value ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]!))
}

export function compressImage(file: File, maxWidth = 1200, maxHeight = 1200, quality = 0.7): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader()
    reader.readAsDataURL(file)
    reader.onload = e => {
      const img = new Image()
      img.src = e.target?.result as string
      img.onload = () => {
        let { width, height } = img
        if (width > maxWidth) { height = Math.round(height * maxWidth / width); width = maxWidth }
        if (height > maxHeight) { width = Math.round(width * maxHeight / height); height = maxHeight }
        const canvas = document.createElement('canvas')
        canvas.width = width; canvas.height = height
        canvas.getContext('2d')!.drawImage(img, 0, 0, width, height)
        resolve(canvas.toDataURL('image/jpeg', quality).split(',')[1])
      }
      img.onerror = reject
    }
    reader.onerror = reject
  })
}
''')

print("\n=== Базовые файлы созданы! ===")
print("Теперь запускай: python setup_modules.py")