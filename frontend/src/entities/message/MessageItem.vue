<template>
  <div class="message-wrapper" :class="`message-${isOwn ? 'own' : 'other'}`">
    <div v-if="!isOwn" class="message-avatar">
      <img v-if="message.user_avatar" :src="message.user_avatar" :alt="message.username" class="avatar-img" />
      <span v-else class="avatar-emoji">👤</span>
    </div>
    <div class="message-bubble" :class="`bubble-${isOwn ? 'own' : 'other'}`">
      <div class="message-header">
        <span v-if="!isOwn" class="user-name">{{ message.username || message.user_id }}</span>
        <span class="message-date">{{ formattedDate }}</span>
      </div>
      <div class="message-text">{{ message.text }}</div>
      <div class="message-status">
        <span
          class="check"
          :class="{ double: isSeen }"
        >✓</span>
      </div>
    </div>
    <div v-if="isOwn" class="message-avatar">
      <img v-if="message.user_avatar" :src="message.user_avatar" :alt="message.username" class="avatar-img" />
      <span v-else class="avatar-emoji">👤</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { formatDate } from '@/shared/lib/formatDate'
import { createWsClient } from '@/shared/api'

interface Message {
  id: number
  text: string
  date: string
  user_id: number
  username?: string
  user_avatar?: string
  reply_to: number | null
  when_seen: string | null
}

const props = defineProps<{
  message: Message
  isOwn: boolean
}>()

const formattedDate = computed(() => formatDate(props.message.date, 'chat_user'))

const isSeen = computed(() => props.message.when_seen !== null)

const handleMarkSeen = async () => {
  if (isOwn || isSeen.value) return

  createWsClient({
    stream: 'app:messages',
    auth: true,
    data: JSON.stringify({
      method: 'PATCH',
      path: `/messages/${props.message.id}/seen`,
      body: {
        when_seen: new Date().toISOString()
      }
    })
  })
}

onMounted(() => {
  if (!isOwn && !isSeen.value) {
    handleMarkSeen()
  }
})
</script>

<style scoped>
.message-wrapper {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  padding: 8px 16px;
  animation: fadeIn 0.3s ease;
}

.message-other {
  flex-direction: row;
}

.message-own {
  flex-direction: row-reverse;
}

.message-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--surface-color);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  overflow: hidden;
}

.avatar-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-emoji {
  line-height: 1;
}

.message-bubble {
  max-width: 70%;
  padding: 10px 14px;
  border-radius: 12px;
  font-size: 14px;
  line-height: 1.4;
}

.bubble-other {
  background: var(--surface-color);
  border-bottom-left-radius: 4px;
}

.bubble-own {
  background: var(--accent-color);
  color: #ffffff;
  border-bottom-right-radius: 4px;
}

.message-header {
  display: flex;
  justify-content: space-between;
  font-size: 11px;
  margin-bottom: 4px;
  color: var(--text-secondary);
}

.user-name {
  font-weight: 700;
  color: var(--text-primary);
}

.message-date {
  white-space: nowrap;
}

.message-text {
  white-space: pre-wrap;
  word-wrap: break-word;
}

.message-status {
  display: flex;
  align-items: flex-end;
  font-size: 11px;
  margin-top: 4px;
  cursor: pointer;
}

.check {
  margin-left: 2px;
}

.check.double {
  margin-left: 0;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>