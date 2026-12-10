import type { Player, Season, Attendance, Fine, PlayerNote } from '../types/database'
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
