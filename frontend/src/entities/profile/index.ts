export interface Profile {
  id: number
  user_id: number
  username: string
  name: string
  sourname: string | null
  provider: 'bluesky' | 'google'
  cheer: 'happy' | 'wonder' | 'sad' | 'agry' | 'desperate' | 'tense' | null
  avatar?: string
  date: string
  status: 'online' | 'recent' | 'offline'
}