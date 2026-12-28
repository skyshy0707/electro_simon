<template>
  <div class="app-wrapper">
    <main class="main-content">
      <router-view />
    </main>
    <RightSidebar />
    <ProfilePanel v-if="profileVisible" @close="toggleProfile" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useProfileStore } from '@/entities/profile/store'
import ProfilePanel from '@/widgets/profile/ProfilePanel.vue'
import RightSidebar from '@/widgets/sidebar-right/RightSidebar.vue'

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
.app-wrapper {
  position: relative;
  min-height: 100vh;
  display: flex;
}

.main-content {
  flex: 1;
  min-height: 100vh;
}
</style>