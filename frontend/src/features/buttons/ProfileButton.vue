<template>
  <button
    class="btn-profile-sidebar"
    :disabled="disabled"
    @click="handleClick"
    :aria-label="label"
  >
    <span class="omni-icon">
      <img
        src="@/features/buttons/assets/images/omnitool-icon.svg"
        alt="Omnitool"
        class="omni-img"
      />
    </span>
  </button>
</template>

<script setup lang="ts">
const props = defineProps<{
  label?: string
  onClick?: () => void
  disabled?: boolean
}>()

const handleClick = () => {
  if (!props.disabled && props.onClick) {
    props.onClick()
  }
}
</script>

<style scoped>
.btn-profile-sidebar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: var(--accent-color);
  border: none;
  color: #ffffff;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
  transition: all 0.2s;
}

.btn-profile-sidebar:hover:not(:disabled) {
  background-color: #357abd;
  transform: translateY(-1px);
}

.btn-profile-sidebar:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.omni-icon {
  width: 28px;
  height: 28px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.omni-img {
  width: 28px;
  height: 28px;
  object-fit: cover;
}
</style>