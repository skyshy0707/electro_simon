export interface OAuthProvider {
  provider: 'bluesky' | 'google'
  label: string
  symbol: string
  url: string
}