export function formatDate(date: string | Date, format: 'chat' | 'chat_user' = 'chat'): string {
  const dateObj = typeof date === 'string' ? new Date(date) : date
  const now = new Date()
  const diffMs = now.getTime() - dateObj.getTime()
  const diffDays = diffMs / (1000 * 60 * 60 * 24)

  if (format === 'chat_user') {
    if (diffMs < 0) return 'В будущем'
    if (diffDays < 1) return 'Вчера'
    return `${dateObj.getDate()}.${dateObj.getMonth() + 1}.${dateObj.getFullYear()}`
  }

  if (format === 'chat') {
    const date = dateObj.getDate()
    const month = dateObj.toLocaleString('ru-RU', { month: 'long' })
    const year = dateObj.getFullYear()
    return `${date} ${month} ${year}`
  }

  return dateObj.toLocaleDateString()
}