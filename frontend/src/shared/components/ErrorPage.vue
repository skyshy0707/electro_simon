<template>
  <div class="error-page">
    <div class="error-content">
      <h1 class="error-code">{{ code }}</h1>
      <h2 class="error-title">{{ title }}</h2>
      <p class="error-description">{{ description }}</p>
      <button class="error-btn" @click="goHome">На главную</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { computed } from 'vue'

const props = defineProps<{
  code: number | string
  title: string
  description: string
}>()

const router = useRouter()

const goHome = () => {
  router.push('/')
}
</script>

<style scoped>
.error-page {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: var(--bg-color);
  padding: 24px;
}

.error-content {
  text-align: center;
  max-width: 480px;
}

.error-code {
  font-size: 96px;
  font-weight: 700;
  color: var(--accent-color);
  margin: 0 0 16px;
  letter-spacing: -2px;
  font-family: 'Sansation', sans-serif;
}

.error-title {
  font-size: 24px;
  font-weight: 700;
  color: var(--text-primary);
  margin: 0 0 12px;
}

.error-description {
  font-size: 16px;
  color: var(--text-secondary);
  margin: 0 0 28px;
  line-height: 1.5;
}

.error-btn {
  padding: 12px 32px;
  font-size: 16px;
  font-weight: 700;
  color: #ffffff;
  background-color: var(--accent-color);
  border: none;
  border-radius: 0 8px 8px 0;
  cursor: pointer;
  transition: background 0.2s;
}

.error-btn:hover {
  background-color: #357abd;
}
</style>