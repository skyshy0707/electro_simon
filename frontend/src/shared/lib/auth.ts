export function getAuthorizationHeader(): string {
  const token = localStorage.getItem('token')
  return token ? `Bearer ${token}` : ''
}

export function getWsGatewayUrl(): string {
  return import.meta.env.VITE_WS_URL || 'ws://localhost:8080/ws'
}