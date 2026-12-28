<template>
  <div class="chat-page">
    <HeaderWidget />
    <div class="chat-page-main">
      <ChatWidget />
    </div>
    <RightSidebar />
  </div>
</template>

<script setup lang="ts">
import ChatWidget from '@/widgets/chat/ChatWidget.vue'
import HeaderWidget from '@/widgets/header/HeaderWidget.vue'
import RightSidebar from '@/widgets/sidebar-right/RightSidebar.vue'
</script>

<style scoped>
.chat-page {
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.chat-page-main {
  flex: 1;
  display: flex;
  flex-direction: column;
}
</style>