<template>
  <div class="results">
    <h2>🎯 识别结果</h2>
    
    <div class="stats">
      <div class="stat-item">
        <div class="stat-value">{{ results.length }}</div>
        <div class="stat-label">检测到的水果</div>
      </div>
      <div class="stat-item">
        <div class="stat-value">{{ avgConfidence }}%</div>
        <div class="stat-label">平均置信度</div>
      </div>
    </div>

    <div class="result-card" v-for="(result, index) in results" :key="index">
      <div class="result-header">
        <div class="fruit-name">{{ result.chinese_name }}</div>
        <div class="confidence">{{ result.confidence }}%</div>
      </div>
      <div class="result-details">
        英文名称: {{ result.class }} | 
        位置: ({{ result.bbox.x1 }}, {{ result.bbox.y1 }}) - 
        ({{ result.bbox.x2 }}, {{ result.bbox.y2 }})
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  results: Array
})

const avgConfidence = computed(() => {
  if (props.results.length === 0) return 0
  const sum = props.results.reduce((acc, r) => acc + r.confidence, 0)
  return (sum / props.results.length).toFixed(1)
})
</script>

<style scoped>
.results {
  margin-top: 30px;
}

.results h2 {
  margin-bottom: 20px;
  color: #667eea;
}

.stats {
  display: flex;
  justify-content: space-around;
  margin-top: 20px;
  padding: 20px;
  background: #f8f9ff;
  border-radius: 15px;
}

.stat-item {
  text-align: center;
}

.stat-value {
  font-size: 2em;
  font-weight: bold;
  color: #667eea;
}

.stat-label {
  color: #999;
  margin-top: 5px;
}

.result-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 25px;
  border-radius: 15px;
  margin-bottom: 15px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.fruit-name {
  font-size: 1.8em;
  font-weight: bold;
}

.confidence {
  font-size: 1.5em;
  background: rgba(255,255,255,0.2);
  padding: 5px 15px;
  border-radius: 20px;
}

.result-details {
  font-size: 0.9em;
  opacity: 0.9;
}
</style>
