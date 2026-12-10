import type { Player } from '../types/database'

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
