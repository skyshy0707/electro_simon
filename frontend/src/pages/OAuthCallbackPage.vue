<template>
  <div class="oauth-callback">
    <div v-if="loading">Загрузка токена...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else>Авторизация завершена. Перенаправление на главную...</div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { httpRequest } from '@/shared/api'
import { useRootStore } from '@/shared/store/useStore'
import { createWsClient } from '@/shared/api'

const router = useRouter()
const rootStore = useRootStore()

const urlParams = new URLSearchParams(window.location.search)
const provider = urlParams.get('provider') || ''
const q = urlParams.get('q') || ''

let loading = true
let error = ''

const fetchToken = async () => {
  try {
    const response = await httpRequest<{ access_token?: string }>(
      `/auth/oauth/${provider}/access-token`,
      {
        queryParams: { q }
      }
    )

    const token = response.data.access_token
    if (token) {
      document.cookie = `SIMON-JARRETT-CHAT-${provider.toUpperCase()}-ACCESS_TOKEN=${token}; path=/; domain=`
      localStorage.setItem('token', token)
      rootStore.login(token)

      // shared п. 4: после успешной авторизации создаётся экземпляр Websocket
      // в состоянии глобального уровня, который используется в клиенте по п. 3
      createWsClient({
        stream: 'app:chat',
        auth: true
      })

      router.push('/')
    } else {
      error = 'Не удалось получить токен доступа'
    }
  } catch (err) {
    error = 'Ошибка при получении токена доступа'
  } finally {
    loading = false
  }
}

onMounted(() => {
  if (provider && q) {
    fetchToken()
  } else {
    error = 'Некорректные параметры авторизации'
    loading = false
  }
})
</script>

<style scoped>
.oauth-callback {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  text-align: center;
}

.error {
  color: #ef4444;
  margin-top: 16px;
}
</style>