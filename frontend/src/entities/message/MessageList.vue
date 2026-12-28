<template>
  <div class="message-list" ref="listRef">
    <template v-for="(message, idx) in messages" :key="idx">
      <DateSeparator
        v-if="shouldShowDateSeparator(message)"
        :date="message.date"
      />
      <MessageItem
        :message="message"
        :is-own="isOwn(message)"
      />
    </template>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue'
import MessageItem from './MessageItem.vue'
import DateSeparator from '@/widgets/chat/DateSeparator.vue'

const props = defineProps<{
  messages: any[]
  userId: number
}>()

const emit = defineEmits(['scrollToBottom'])

const listRef = ref<HTMLDivElement | null>(null)
const currentDate = ref<string | null>(null)

const isOwn = (message: any) => message.user_id === props.userId

const shouldShowDateSeparator = (message: any) => {
  const messageDate = new Date(message.date).toDateString()
  if (currentDate.value === null || currentDate.value !== messageDate) {
    currentDate.value = messageDate
    return true
  }
  return false
}

onMounted(() => {
  currentDate.value = null
  nextTick(() => emit('scrollToBottom'))
})
</script>

<style scoped>
.message-list {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
</style>