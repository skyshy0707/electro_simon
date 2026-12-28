<template>
  <div class="chat-widget">
    <div class="search-section">
      <input
        type="text"
        placeholder="Поиск сообщений..."
        v-model="searchQuery"
        @input="onSearchInput"
      />
      <button class="search-btn" @click="onSearchClick">🔍</button>
    </div>
    <MessageList :messages="messages" :user-id="currentUserId" />
    <div class="input-section">
      <ChatInput
        :on-send="handleSend"
        :on-attach="handleAttach"
        :on-emoji="handleEmoji"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRootStore } from '@/shared/store/useStore'
import { httpRequest } from '@/shared/api'
import MessageList from '@/entities/message/MessageList.vue'
import ChatInput from './ChatInput.vue'

const rootStore = useRootStore()

const currentUserId = ref<number | null>(null)
const searchQuery = ref('')
const messages = ref<any[]>([])
const offset = ref(0)

const isAuthenticated = computed(() => rootStore.isAuthenticated)

const ws = ref<WebSocket | null>(null)

const onSearchInput = (e: Event) => {
  searchQuery.value = (e.target as HTMLInputElement).value
}

const onSearchClick = () => {
  if (!isAuthenticated.value) return
  if (!searchQuery.value.trim()) return
  loadMessages()
}

const handleSend = async (textOrFormData: string | FormData) => {
  if (!isAuthenticated.value) return
  try {
    const isFormData = textOrFormData instanceof FormData
    await httpRequest('/', {
      method: 'post',
      data: textOrFormData,
      auth: true,
      headers: isFormData ? { 'Content-Type': 'multipart/form-data' } : {}
    })
    rootStore.recordActivityAndSetOnline()
    loadMessages()
  } catch (err) {
    console.error('Send error', err)
  }
}

const handleSearch = async (query: string) => {
  if (!isAuthenticated.value) return
  try {
    const res = await httpRequest<any[]>('/', {
      queryParams: { q: query },
      auth: true
    })
    messages.value = res.data.messages || []
    rootStore.recordActivityAndSetOnline()
  } catch (err) {
    console.error('Search error', err)
  }
}

const handleAttach = () => {
  if (!isAuthenticated.value) return
  const input = document.createElement('input')
  input.type = 'file'
  input.onchange = async (e: any) => {
    const file = e.target.files?.[0]
    if (!file) return
    const formData = new FormData()
    formData.append('file', file)
    await handleSend(formData)
  }
  input.click()
}

const handleEmoji = (emoji: string) => {
  rootStore.recordActivityAndSetOnline()
}

const loadMessages = async () => {
  if (!isAuthenticated.value) return
  try {
    const res = await httpRequest<any[]>('/', {
      queryParams: { offset: offset.value, q: searchQuery.value || undefined },
      auth: true
    })
    const data = res.data || []
    messages.value = data
    offset.value += 10
    rootStore.recordActivityAndSetOnline()
  } catch (err) {
    console.error('Load messages error', err)
  }
}

const connectWs = () => {
  if (ws.value) return
  const token = localStorage.getItem('token')
  const newWs = new WebSocket(`ws://localhost:8080/ws/app:chat${token ? `?token=${token}` : ''}`)
  newWs.onopen = () => {
    rootStore.recordActivityAndSetOnline()
  }
  newWs.onmessage = (event) => {
    try {
      const data = JSON.parse(event.data)
      if (data.type === 'message') {
        messages.value = [...messages.value, data]
      }
      rootStore.recordActivityAndSetOnline()
    } catch (err) {
      console.error('WS message parse error', err)
    }
  }
  newWs.onclose = () => {
    ws.value = null
  }
  ws.value = newWs
}

onMounted(() => {
  loadMessages()
  connectWs()
  const statusInterval = setInterval(() => {
    rootStore.computeOnlineStatus()
  }, 60000)
  ;(window as any).__statusInterval = statusInterval
})

onUnmounted(() => {
  if (ws.value) {
    ws.value.close()
  }
  const interval = (window as any).__statusInterval
  if (interval) clearInterval(interval)
})

watch(isAuthenticated, (auth) => {
  if (auth) {
    connectWs()
  } else {
    if (ws.value) {
      ws.value.close()
      ws.value = null
    }
  }
})
</script>

<style scoped>
.chat-widget {
  display: flex;
  flex-direction: column;
  height: 100%;
}

.search-section {
  padding: 12px 16px;
  background: var(--surface-color);
  border-bottom: 1px solid var(--border-color);
  display: flex;
  gap: 8px;
}

.search-section input {
  flex: 1;
  padding: 8px 12px;
  background: var(--bg-color);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  color: var(--text-primary);
  font-family: inherit;
}

.search-btn {
  padding: 8px 16px;
  background: var(--accent-color);
  color: #ffffff;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
}

.search-btn:hover {
  background: #357abd;
}

.input-section {
  padding: 16px;
  background: var(--surface-color);
  border-top: 1px solid var(--border-color);
}
</style>