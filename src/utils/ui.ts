import TomSelect from 'tom-select'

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
  new TomSelect(el, { create: false, sortField: [{ field: 'text', direction: 'asc' }], maxItems: 1, dropdownDirection: direction } as any)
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
