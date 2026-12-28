import { create } from 'zustand'
import type { RootState } from '@/shared/types'

const ONLINE_THRESHOLD_MS = 6 * 60 * 1000 // 6 минут

export const useRootStore = create<RootState>((set, get) => ({
  token: localStorage.getItem('token'),
  isAuthenticated: !!localStorage.getItem('token'),
  status: 'offline',
  isOnline: false,
  lastActivity: null,
  ws: null,

  login: (token) =>
    set({ token, isAuthenticated: true, lastActivity: Date.now() }),

  logout: () => {
    const { ws } = get()
    if (ws) {
      ws.close()
    }
    set({ token: '', isAuthenticated: false, status: 'offline', isOnline: false, lastActivity: null, ws: null })
  },

  recordActivityAndSetOnline: () => {
    set({ lastActivity: Date.now(), status: 'online', isOnline: true })
  },

  computeOnlineStatus: () => {
    const { lastActivity, status } = get()
    if (!lastActivity) {
      set({ status: 'offline', isOnline: false })
      return
    }
    const now = Date.now()
    const diff = now - lastActivity
    if (diff <= ONLINE_THRESHOLD_MS) {
      if (status !== 'online') set({ status: 'online', isOnline: true })
    } else {
      if (status !== 'recent') set({ status: 'recent', isOnline: true })
    }
  },

  connectWs: (stream: string) => {
    const { token } = get()
    const url = `ws://localhost:8080/ws/${stream}${token ? `?token=${token}` : ''}`
    const ws = new WebSocket(url)
    ws.onopen = () => {
      get().recordActivityAndSetOnline()
      get().computeOnlineStatus()
    }
    ws.onmessage = () => {
      get().recordActivityAndSetOnline()
      get().computeOnlineStatus()
    }
    ws.onclose = () => {
      set({ ws: null })
    }
    set({ ws })
  },

  disconnectWs: () => {
    const { ws } = get()
    if (ws) {
      ws.close()
    }
    set({ ws: null })
  }
}))