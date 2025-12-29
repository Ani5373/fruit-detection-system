<template>
  <div class="settings">
    <h3>⚙️ 检测设置</h3>
    <div class="setting-item">
      <label>
        置信度阈值: 
        <span class="value">{{ (confidence * 100).toFixed(0) }}%</span>
      </label>
      <input 
        type="range" 
        :value="confidence" 
        @input="$emit('update:confidence', parseFloat($event.target.value))"
        min="0.1" 
        max="0.95" 
        step="0.05"
      >
      <p class="hint">💡 提高阈值可减少误检（推荐50-70%）</p>
    </div>
  </div>
</template>

<script setup>
defineProps({
  confidence: Number
})

defineEmits(['update:confidence'])
</script>

<style scoped>
.settings {
  margin-top: 20px;
  padding: 20px;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  border-radius: 15px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.settings h3 {
  color: #2c3e50;
  margin-bottom: 15px;
  font-size: 18px;
}

.setting-item {
  margin-bottom: 10px;
}

.setting-item label {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  color: #2c3e50;
  font-weight: 600;
  font-size: 16px;
}

.value {
  background: #667eea;
  color: white;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: bold;
}

.setting-item input[type="range"] {
  width: 100%;
  height: 8px;
  border-radius: 5px;
  background: #ddd;
  outline: none;
  -webkit-appearance: none;
}

.setting-item input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #667eea;
  cursor: pointer;
  transition: all 0.3s;
}

.setting-item input[type="range"]::-webkit-slider-thumb:hover {
  background: #764ba2;
  transform: scale(1.2);
}

.setting-item input[type="range"]::-moz-range-thumb {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #667eea;
  cursor: pointer;
  border: none;
  transition: all 0.3s;
}

.setting-item input[type="range"]::-moz-range-thumb:hover {
  background: #764ba2;
  transform: scale(1.2);
}

.hint {
  font-size: 13px;
  color: #666;
  font-style: italic;
  margin-top: 8px;
  margin-bottom: 0;
}
</style>
