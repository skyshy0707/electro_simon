import axios, { AxiosInstance } from 'axios'
import { getAuthorizationHeader } from '@/shared/lib/auth'
import { HttpClientOptions, HttpResponse, WsClientOptions, WsResponse } from '@/shared/types'

const BACKEND_URL = import.meta.env.VITE_BACKEND_URL || 'http://localhost:8080'
const WS_URL = import.meta.env.VITE_WS_URL || 'ws://localhost:8080/ws'

const client: AxiosInstance = axios.create({
  baseURL: BACKEND_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const httpRequest = async <T = any>(
  path: string,
  options: HttpClientOptions = {}
): Promise<HttpResponse<T>> => {
  const {
    method = 'get',
    data,
    queryParams,
    pathParams,
    headers,
    auth = false
  } = options

  let url = path

  if (pathParams) {
    url = Object.entries(pathParams).reduce((acc, [key, value]) => {
      return acc.replace(`:${key}`, String(value))
    }, url)
  }

  const config: Record<string, any> = {
    method,
    url,
    params: queryParams || undefined,
    headers: headers || {}
  }

  if (data && method !== 'get' && method !== 'delete') {
    config.data = data
  }

  if (auth) {
    const authHeader = getAuthorizationHeader()
    if (authHeader) {
      config.headers = { ...config.headers, Authorization: authHeader }
    }
  }

  return client.request<T>(config)
}

export const createWsClient = (options: WsClientOptions): WsResponse => {
  const { stream, auth = false, data, queryParams, pathParams, headers } = options

  const ws = new WebSocket(`${WS_URL}/${stream}`)

  const wsHeaders: Record<string, string> = { ...(headers || {}) }

  if (auth) {
    const authHeader = getAuthorizationHeader()
    if (authHeader) {
      wsHeaders.Authorization = authHeader
    }
  }

  const wsMessage = {
    stream,
    headers: wsHeaders,
    params: queryParams,
    body: data
  }

  ws.send(JSON.stringify(wsMessage))

  return {
    data: ws,
    status: ws.readyState,
    statusText: '',
    headers: {},
    config: {} as any,
    response_status: ws.readyState
  } as unknown as WsResponse
}