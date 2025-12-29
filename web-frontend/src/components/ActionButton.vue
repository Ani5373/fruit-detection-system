<template>
  <div style="text-align: center;">
    <button class="btn" :disabled="disabled" @click="$emit('click')">
      {{ loading ? '识别中...' : '开始识别' }}
    </button>
  </div>
</template>

<script setup>
defineProps({
  disabled: Boolean,
  loading: Boolean
})

defineEmits(['click'])
</script>

<style scoped>
.btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 15px 40px;
  font-size: 1.1em;
  border-radius: 50px;
  cursor: pointer;
  transition: all 0.3s;
  margin-top: 20px;
}

.btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
