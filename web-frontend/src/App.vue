<template>
  <div class="container">
    <Header />
    <MainCard>
      <UploadArea 
        @file-selected="handleFileSelected"
        :selected-file="selectedFile"
      />
      
      <DetectionSettings 
        v-model:confidence="confidenceThreshold"
      />
      
      <ActionButton 
        @click="recognizeFruit"
        :disabled="!selectedFile || isLoading"
        :loading="isLoading"
      />
      
      <LoadingSpinner v-if="isLoading" />
      
      <ImagePreview 
        v-if="previewUrl && resultImage"
        :preview-url="previewUrl"
        :result-image="resultImage"
      />
      
      <ResultsDisplay 
        v-if="results.length > 0"
        :results="results"
      />
      
      <NoResults v-if="showNoResults" />
    </MainCard>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import Header from './components/Header.vue'
import MainCard from './components/MainCard.vue'
import UploadArea from './components/UploadArea.vue'
import DetectionSettings from './components/DetectionSettings.vue'
import ActionButton from './components/ActionButton.vue'
import LoadingSpinner from './components/LoadingSpinner.vue'
import ImagePreview from './components/ImagePreview.vue'
import ResultsDisplay from './components/ResultsDisplay.vue'
import NoResults from './components/NoResults.vue'

const selectedFile = ref(null)
const previewUrl = ref(null)
const resultImage = ref(null)
const results = ref([])
const isLoading = ref(false)
const showNoResults = ref(false)
const confidenceThreshold = ref(0.25)  // 降低默认置信度到25%，检测更多目标

const handleFileSelected = (file) => {
  selectedFile.value = file
  previewUrl.value = URL.createObjectURL(file)
  results.value = []
  resultImage.value = null
  showNoResults.value = false
}

const recognizeFruit = async () => {
  if (!selectedFile.value) return

  isLoading.value = true
  results.value = []
  showNoResults.value = false

  const formData = new FormData()
  formData.append('image', selectedFile.value)
  formData.append('confidence', confidenceThreshold.value)

  try {
    const response = await axios.post('/predict', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })

    if (response.data.success) {
      results.value = response.data.detections
      resultImage.value = response.data.annotated_image
      
      if (results.value.length === 0) {
        showNoResults.value = true
      }
    }
  } catch (error) {
    console.error('识别失败:', error)
    alert('识别失败，请确保后端服务正在运行！')
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.container {
  max-width: 1200px;
  margin: 0 auto;
}
</style>
