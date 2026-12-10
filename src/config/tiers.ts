export interface TierSettings { name: string; minRating: number; winGears: number; lossGears: number }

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
