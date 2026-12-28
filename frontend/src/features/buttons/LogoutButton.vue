<template>
  <button
    class="btn btn-logout"
    :disabled="disabled"
    @click="handleClick"
  >
    Выйти
  </button>
</template>

<script setup lang="ts">
const props = defineProps<{
  label?: string
  onClick?: () => void
  variant?: 'send' | 'logout' | 'profile'
  disabled?: boolean
}>()

const handleClick = () => {
  if (!props.disabled && props.onClick) {
    props.onClick()
  }
}
</script>

<style scoped>
.btn {
  padding: 10px 24px;
  font-size: 16px;
  font-weight: 700;
  color: #ffffff;
  background-color: #4a90e2;
  border-radius: 0 8px 8px 0;
  transition: background 0.2s;
}

.btn:hover:not(:disabled) {
  background-color: #357abd;
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-logout {
  letter-spacing: 0.5px;
}
</style>