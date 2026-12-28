<template>
  <header class="header">
    <div class="header-left">
      <h1 class="header-title">Чат с Саймоном Джарретом</h1>
    </div>
    <div class="header-right">
      <LogoutButton label="Выйти" @click="handleLogout" />
    </div>
  </header>
</template>

<script setup lang="ts">
import LogoutButton from '@/features/buttons/LogoutButton.vue'

const handleLogout = () => {
  if (confirm('Вы действительно хотите выйти?')) {
    localStorage.removeItem('token')
    window.location.href = '/auth'
  }
}
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 24px;
  background: var(--surface-color);
  border-bottom: 1px solid var(--border-color);
  z-index: 100;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.header-title {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: 0.5px;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}
</style>