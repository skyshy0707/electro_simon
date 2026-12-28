<template>
  <div
    class="profile-panel"
    :class="{ open: isOpen }"
  >
    <button class="close-btn" @click="toggle">×</button>
    <div class="profile-header">
      <h2>Профиль пользователя</h2>
    </div>
    <div v-if="isLoading" class="loading">Загрузка профиля...</div>
    <div v-else-if="!profile" class="empty">Профиль не загружен</div>
    <div v-else class="profile-content">
      <div class="avatar-wrapper" v-if="profile.avatar">
        <img :src="profile.avatar" :alt="profile.username" class="avatar" />
      </div>
      <div class="profile-fields">
        <div class="field">
          <label>Имя пользователя</label>
          <input type="text" :value="profile.username" readonly />
        </div>
        <div class="field">
          <label>Имя</label>
          <input type="text" :value="profile.name || ''" readonly />
        </div>
        <div class="field">
          <label>Фамилия</label>
          <input type="text" :value="profile.sourname || ''" readonly />
        </div>
        <div class="field">
          <label>Провайдер</label>
          <input type="text" :value="profile.provider" readonly class="readonly" />
        </div>
        <div class="field">
          <label>Настроение</label>
          <input type="text" :value="profile.cheer || ''" readonly />
        </div>
        <div class="field">
          <label>Биография</label>
          <textarea readonly :value="profile.bio || ''" />
        </div>
        <div class="field">
          <label>Дата регистрации</label>
          <input type="text" :value="profile.date" readonly class="readonly" />
        </div>
        <div class="field status-field">
          <label>Статус в сети</label>
          <OnlineIndicator :status="profile.status" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useProfileStore } from '@/entities/profile/store'
import OnlineIndicator from '@/features/online-indicator/OnlineIndicator.vue'

const store = useProfileStore()

const profile = computed(() => store.profile)
const isLoading = computed(() => store.isLoading)
const isOpen = computed(() => !!store.profile)

const toggle = () => {
  if (store.profile) {
    store.clearProfile()
  } else {
    store.fetchProfile()
  }
}
</script>

<style scoped>
.profile-panel {
  position: fixed;
  top: 0;
  right: 0;
  bottom: 0;
  width: 360px;
  max-width: 90vw;
  background: var(--surface-color);
  border-left: 1px solid var(--border-color);
  box-shadow: -4px 0 12px rgba(0, 0, 0, 0.4);
  z-index: 1000;
  display: flex;
  flex-direction: column;
  transform: translateX(100%);
  transition: transform 0.35s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.profile-panel.open {
  transform: translateX(0);
}

.close-btn {
  position: absolute;
  top: 12px;
  right: 12px;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--bg-color);
  border: 1px solid var(--border-color);
  color: var(--text-primary);
  font-size: 20px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.close-btn:hover {
  background: var(--border-color);
}

.profile-header {
  padding: 20px 16px;
  border-bottom: 1px solid var(--border-color);
}

.profile-header h2 {
  font-size: 18px;
  color: var(--text-primary);
}

.profile-content {
  flex: 1;
  padding: 16px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.avatar-wrapper {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: var(--bg-color);
  overflow: hidden;
  margin: 0 auto 12px;
}

.avatar {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.profile-fields {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.field label {
  font-size: 11px;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.field input,
.field textarea {
  background: var(--bg-color);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  color: var(--text-primary);
  padding: 8px 12px;
  font-size: 14px;
  font-family: inherit;
}

.field input:disabled,
.field input.readonly,
.field textarea:disabled,
.field textarea.readonly {
  opacity: 0.6;
  cursor: not-allowed;
}

.status-field {
  flex-direction: row;
  align-items: center;
  gap: 10px;
}

.status-field label {
  margin: 0;
}

.loading,
.empty {
  padding: 24px;
  text-align: center;
  color: var(--text-secondary);
  font-size: 14px;
}
</style>