<template>
  <div 
    class="upload-area" 
    @click="triggerFileInput"
    @dragover.prevent="onDragOver"
    @dragleave.prevent="onDragLeave"
    @drop.prevent="onDrop"
    :class="{ dragover: isDragging, uploaded: selectedFile }"
  >
    <div class="upload-icon">{{ selectedFile ? '✅' : '📸' }}</div>
    <div class="upload-text" :class="{ success: selectedFile }">
      {{ selectedFile ? '图片已上传！' : '点击或拖拽图片到这里' }}
    </div>
    <div class="upload-hint" v-if="!selectedFile">
      支持 JPG、PNG 格式
    </div>
    <div class="paste-hint" v-if="!selectedFile">
      💡 快捷方式：复制图片后按 <kbd>Ctrl</kbd> + <kbd>V</kbd> 直接粘贴
    </div>
    
    <div v-if="selectedFile" class="file-info">
      <div class="file-name">📄 {{ selectedFile.name }}</div>
      <div class="file-size">大小: {{ formatFileSize(selectedFile.size) }}</div>
    </div>
    
    <img v-if="previewUrl" :src="previewUrl" class="preview-thumbnail" alt="预览">
    
    <input 
      type="file" 
      ref="fileInput" 
      @change="onFileSelect" 
      accept="image/*"
      style="display: none;"
    >
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  selectedFile: Object
})

const emit = defineEmits(['file-selected'])

const fileInput = ref(null)
const isDragging = ref(false)

const previewUrl = computed(() => {
  return props.selectedFile ? URL.createObjectURL(props.selectedFile) : null
})

const triggerFileInput = () => {
  fileInput.value.click()
}

const onFileSelect = (event) => {
  const file = event.target.files[0]
  if (file) {
    emit('file-selected', file)
  }
}

const onDragOver = () => {
  isDragging.value = true
}

const onDragLeave = () => {
  isDragging.value = false
}

const onDrop = (event) => {
  isDragging.value = false
  const file = event.dataTransfer.files[0]
  if (file && file.type.startsWith('image/')) {
    emit('file-selected', file)
  }
}

const formatFileSize = (bytes) => {
  if (bytes < 1024) return bytes + ' B'
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB'
  return (bytes / (1024 * 1024)).toFixed(1) + ' MB'
}

// 监听粘贴事件
const handlePaste = (e) => {
  const items = e.clipboardData.items
  
  for (let i = 0; i < items.length; i++) {
    if (items[i].type.indexOf('image') !== -1) {
      e.preventDefault()
      const blob = items[i].getAsFile()
      emit('file-selected', blob)
      break
    }
  }
}

onMounted(() => {
  document.addEventListener('paste', handlePaste)
})

onUnmounted(() => {
  document.removeEventListener('paste', handlePaste)
})
</script>

<style scoped>
.upload-area {
  border: 3px dashed #667eea;
  border-radius: 15px;
  padding: 60px 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s;
  background: #f8f9ff;
}

.upload-area:hover {
  border-color: #764ba2;
  background: #f0f2ff;
  transform: translateY(-2px);
}

.upload-area.dragover {
  border-color: #764ba2;
  background: #e8ebff;
}

.upload-area.uploaded {
  border-color: #4caf50;
  background: #e8f5e9;
}

.upload-icon {
  font-size: 4em;
  margin-bottom: 20px;
}

.upload-text {
  font-size: 1.3em;
  color: #667eea;
  margin-bottom: 10px;
}

.upload-text.success {
  color: #4caf50;
}

.upload-hint {
  color: #999;
  font-size: 0.9em;
  margin-bottom: 10px;
}

.paste-hint {
  color: #667eea;
  font-size: 0.95em;
  margin-top: 15px;
  padding: 12px 20px;
  background: linear-gradient(135deg, #667eea15, #764ba215);
  border-radius: 8px;
  display: inline-block;
  animation: pulse 2s ease-in-out infinite;
}

.paste-hint kbd {
  background: white;
  padding: 3px 8px;
  border-radius: 4px;
  font-family: monospace;
  font-weight: bold;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  border: 1px solid #ddd;
}

@keyframes pulse {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.02);
    opacity: 0.9;
  }
}

.file-info {
  margin-top: 15px;
  padding: 15px;
  background: white;
  border-radius: 10px;
  display: inline-block;
}

.file-name {
  color: #667eea;
  font-weight: bold;
  margin-bottom: 5px;
}

.file-size {
  color: #999;
  font-size: 0.9em;
}

.preview-thumbnail {
  margin-top: 20px;
  max-width: 300px;
  max-height: 200px;
  border-radius: 10px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}
</style>
