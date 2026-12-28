<template>
  <button
    class="oauth-widget"
    :class="`oauth-widget-${provider}`"
    @click="handleClick"
    :aria-label="label"
  >
    <span class="widget-label">{{ label }}</span>
    <div class="logo-circle" :class="`logo-${provider}`">
      <span class="logo-symbol">{{ symbol }}</span>
    </div>
  </button>
</template>

<script setup lang="ts">
const props = defineProps<{
  provider: 'bluesky' | 'google'
  onClick: () => void
}>()

const providerConfig: Record<string, { label: string; symbol: string }> = {
  bluesky: { label: 'Bluesky', symbol: '🦋' },
  google: { label: 'Google', symbol: 'G' }
}

const config = providerConfig[props.provider]
const label = config?.label || ''
const symbol = config?.symbol || ''

const handleClick = () => {
  props.onClick()
}
</script>

<style scoped>
.oauth-widget {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background: var(--surface-color);
  border: 1px solid var(--border-color);
  border-radius: 10px;
  cursor: pointer;
  color: var(--text-primary);
  font-size: 16px;
  font-weight: 500;
  transition: all 0.2s ease;
}

.oauth-widget:hover {
  background: var(--bg-color);
  border-color: var(--accent-color);
  transform: translateY(-1px);
}

.widget-label {
  flex: 1;
}

.logo-circle {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.logo-bluesky {
  border: 2px solid #00d5ff;
  background: rgba(0, 213, 255, 0.15);
}

.logo-google {
  border: none;
  background: conic-gradient(
    from 0deg,
    #4285F4 0deg 60deg,
    #DB4437 60deg 120deg,
    #F4B400 120deg 180deg,
    #0F9D58 180deg 240deg,
    #AB47BC 240deg 300deg,
    #4285F4 300deg 360deg
  );
}

.logo-symbol {
  font-size: 18px;
  line-height: 1;
}

.logo-bluesky .logo-symbol {
  color: #00d5ff;
  filter: drop-shadow(0 0 2px rgba(0, 213, 255, 0.5));
}

.logo-google .logo-symbol {
  color: #ffffff;
  font-weight: 700;
  font-size: 20px;
}
</style>