export interface Player {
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
