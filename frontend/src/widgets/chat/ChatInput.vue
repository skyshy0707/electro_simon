<template>
  <div class="chat-input">
    <form class="message-form" @submit.prevent="sendMessage">
      <div class="form-controls">
        <button type="button" class="attach-btn" @click="onAttach">+</button>
        <textarea
          v-model="messageText"
          placeholder="Напишите сообщение..."
          @keydown.enter="onKeyDown"
        ></textarea>
        <button type="button" class="emoji-btn" @click="toggleEmojiPicker">𘀀</button>
        <EmojiPicker
          v-if="emojiPickerOpen"
          :is-open="emojiPickerOpen"
          @select="insertEmoji"
          @close="toggleEmojiPicker"
        />
        <SendButton label="Send" @click="sendMessage" />
      </div>
    </form>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import EmojiPicker from '@/features/emoji-set/EmojiPicker.vue'
import SendButton from '@/features/buttons/SendButton.vue'

const props = defineProps<{
  onSend: (text: string) => void
  onAttach: () => void
  onEmoji: (emoji: string) => void
}>()

const messageText = ref('')
const emojiPickerOpen = ref(false)

const sendMessage = () => {
  if (messageText.value.trim()) {
    props.onSend(messageText.value)
    messageText.value = ''
  }
}

const onKeyDown = (e: KeyboardEvent) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault()
    sendMessage()
  }
}

const toggleEmojiPicker = () => {
  emojiPickerOpen.value = !emojiPickerOpen.value
}

const insertEmoji = (emoji: string) => {
  messageText.value += emoji
  props.onEmoji(emoji)
  emojiPickerOpen.value = false
}
</script>

<style scoped>
.chat-input {
  padding: 16px;
  background: var(--surface-color);
  border-top: 1px solid var(--border-color);
}

.message-form {
  display: flex;
  align-items: flex-end;
  gap: 8px;
  position: relative;
}

.form-controls {
  display: flex;
  align-items: flex-end;
  gap: 8px;
  flex: 1;
  max-width: calc(2/3 * 100vw);
}

.attach-btn,
.emoji-btn {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: var(--bg-color);
  color: var(--text-primary);
  font-size: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.attach-btn:hover,
.emoji-btn:hover {
  background: var(--border-color);
}

textarea {
  flex: 1;
  min-height: 40px;
  max-height: 120px;
  resize: none;
  padding: 10px 14px;
  border-radius: 8px;
}

@media (max-width: 799px) {
  .form-controls {
    max-width: 100vw;
  }
}
</style>