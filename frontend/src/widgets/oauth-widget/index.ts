export interface OAuthProvider {
  provider: 'bluesky' | 'google'
  url: string
}

export const OAUTH_PROVIDERS: OAuthProvider[] = [
  {
    provider: 'bluesky',
    url: '/auth/oauth/bluesky/oauth-url'
  },
  {
    provider: 'google',
    url: '/auth/oauth/google/oauth-url'
  }
]