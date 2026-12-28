<template>
  <div class="auth-page">
    <h1>Авторизация</h1>
    <div v-if="loading">Загрузка вариантов авторизации...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else class="oauth-list">
      <OAuthWidget
        v-for="provider in providers"
        :key="provider.provider"
        :provider="provider.provider"
        :label="provider.label"
        :symbol="provider.symbol"
        @click="handleLogin(provider.provider)"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { httpRequest } from '@/shared/api'
import OAuthWidget from '@/widgets/oauth-widget/OAuthWidget.vue'
import { OAUTH_PROVIDERS } from '@/widgets/oauth-widget'
import type { OAuthProvider } from '@/pages/types/interfaces'

const providers = ref<OAuthProvider[]>([])
const loading = ref(true)
const error = ref('')

const fetchOAuthUrls = async () => {
  try {
    const [blueskyRes, googleRes] = await Promise.all([
      httpRequest<{ oauth_url?: string; url?: string }>('/auth/oauth/bluesky/oauth-url'),
      httpRequest<{ oauth_url?: string; url?: string }>('/auth/oauth/google/oauth-url')
    ])

    providers.value = OAUTH_PROVIDERS.map((p) => {
      const res = p.provider === 'bluesky' ? blueskyRes : googleRes
      const url = res.data.oauth_url || res.data.url || p.url
      return { ...p, url }
    })
  } catch (err) {
    error.value = 'Не удалось загрузить ссылки авторизации'
  } finally {
    loading.value = false
  }
}

const handleLogin = (provider: 'bluesky' | 'google') => {
  const found = providers.value.find((p) => p.provider === provider)
  if (found?.url) {
    window.location.href = found.url
  }
}

onMounted(() => {
  fetchOAuthUrls()
})
</script>

<style scoped>
.auth-page {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  text-align: center;
}

.oauth-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  width: 100%;
  max-width: 360px;
  padding: 0 24px;
}

.error {
  color: #ef4444;
  margin-top: 16px;
}
</style>