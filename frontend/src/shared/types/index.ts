import { AxiosResponse } from 'axios'

export interface RootState {
  token: string | null
  isAuthenticated: boolean
  status: 'online' | 'recent' | 'offline'
  isOnline: boolean
  lastActivity: number | null
  ws: WebSocket | null
  login: (token: string) => void
  logout: () => void
  recordActivityAndSetOnline: () => void
  computeOnlineStatus: () => void
  connectWs: (stream: string) => void
  disconnectWs: () => void
}

export interface HttpClientOptions {
  method?: 'get' | 'post' | 'put' | 'patch' | 'delete'
  data?: any
  queryParams?: Record<string, string | number | boolean>
  pathParams?: Record<string, string | number>
  headers?: Record<string, string>
  auth?: boolean
}

export type HttpResponse<T = any> = AxiosResponse<T>

export interface WsClientOptions {
  stream: string
  auth?: boolean
  data?: any
  queryParams?: Record<string, string | number | boolean>
  pathParams?: Record<string, string | number>
  headers?: Record<string, string>
}

export type WsResponse = AxiosResponse<any> & { response_status?: number }