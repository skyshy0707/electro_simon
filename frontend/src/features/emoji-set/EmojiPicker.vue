<template>
  <div class="emoji-picker" v-if="isOpen">
    <div class="emoji-picker-header">
      <span class="emoji-picker-title">Эмодзи</span>
      <button class="emoji-picker-close" @click="close">×</button>
    </div>
    <div class="emoji-grid">
      <button
        v-for="emoji in emojis"
        :key="emoji"
        class="emoji-btn"
        @click="select(emoji)"
      >
        {{ emoji }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { EMOJI_SET } from './index'

const props = defineProps<{
  isOpen: boolean
  onSelect: (emoji: string) => void
}>()

const emit = defineEmits(['select', 'close'])

const emojis = EMOJI_SET

const select = (emoji: string) => {
  emit('select', emoji)
}

const close = () => {
  emit('close')
}
</script>

<style scoped>
.emoji-picker {
  position: absolute;
  bottom: 50px;
  right: 0;
  width: 280px;
  background: var(--surface-color);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
  z-index: 100;
  display: flex;
  flex-direction: column;
}

.emoji-picker-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border-color);
}

.emoji-picker-title {
  font-size: 16px;
  font-weight: 700;
  color: var(--text-primary);
}

.emoji-picker-close {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--bg-color);
  border: none;
  color: var(--text-primary);
  font-size: 18px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.emoji-picker-close:hover {
  background: var(--border-color);
}

.emoji-grid {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 6px;
  padding: 12px;
  max-height: 200px;
  overflow-y: auto;
}

.emoji-btn {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  border: none;
  background: transparent;
  color: inherit;
  font-size: 20px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.emoji-btn:hover {
  background: var(--border-color);
}
</style>