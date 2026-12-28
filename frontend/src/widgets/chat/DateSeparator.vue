<template>
  <div class="date-separator">
    <span class="date-text">{{ formattedDate }}</span>
    <div class="line"></div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { formatDate } from '@/shared/lib/formatDate'

const props = defineProps<{
  date: string
}>()

const formattedDate = computed(() => formatDate(props.date, 'chat'))
</script>

<style scoped>
.date-separator {
  display: flex;
  align-items: center;
  width: 100%;
  margin: 20px 0;
  text-align: center;
}

.date-separator::before,
.date-separator::after {
  content: '';
  flex: 1;
  height: 1px;
  background: var(--border-color);
}

.date-text {
  padding: 0 12px;
  font-size: 12px;
  color: var(--text-secondary);
  background: var(--bg-color);
}
</style>