<template>
  <div class="sidebar-right">
    <ProfileButton label="Профиль" @click="toggleProfile" />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useProfileStore } from '@/entities/profile/store'
import ProfileButton from '@/features/buttons/ProfileButton.vue'

const profileStore = useProfileStore()
const profileVisible = ref(false)

const toggleProfile = () => {
  profileVisible.value = !profileVisible.value
  if (profileVisible.value && !profileStore.profile) {
    profileStore.fetchProfile()
  }
}
</script>

<style scoped>
.sidebar-right {
  position: fixed;
  top: 0;
  right: 0;
  bottom: 0;
  width: 60px;
  background: var(--surface-color);
  border-left: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-top: 24px;
  gap: 16px;
  flex-shrink: 0;
  z-index: 100;
}
</style>