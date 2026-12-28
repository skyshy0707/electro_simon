export interface Message {
  id: number
  text: string
  date: string
  user_id: number
  reply_to: number | null
  when_seen: string | null
}