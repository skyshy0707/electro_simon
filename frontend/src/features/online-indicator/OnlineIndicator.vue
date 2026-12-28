<template>
  <div class="indicator" :class="`status-${status}`">
    <div class="dot"></div>
    <img
      src="@/features/online-indicator/assets/images/online-status.svg"
      alt="online-status"
      class="lock"
    />
  </div>
</template>

<script setup lang="ts">
const props = defineProps<{
  status: 'online' | 'recent' | 'offline'
}>()
</script>

<style scoped>
.indicator {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background-color: #16213e;
  border: 2px solid var(--border-color);
  position: relative;
}

.dot {
  width: 14px;
  height: 14px;
  border-radius: 50%;
  position: absolute;
  top: 2px;
  right: 2px;
}

.status-online .dot {
  background-color: var(--success);
  box-shadow: 0 0 8px var(--success);
}

.status-recent .dot {
  background-color: var(--warning);
  box-shadow: 0 0 8px var(--warning);
}

.status-offline .dot {
  background-color: var(--error);
  box-shadow: 0 0 8px var(--error);
}

.lock {
  width: 16px;
  height: 16px;
  filter: drop-shadow(0 0 4px currentColor);
}

.status-online .lock {
  color: var(--success);
}

.status-recent .lock {
  color: var(--warning);
}

.status-offline .lock {
  color: var(--error);
}
</style>