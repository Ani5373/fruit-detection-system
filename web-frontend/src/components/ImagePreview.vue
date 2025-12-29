<template>
  <div class="preview-section">
    <div class="image-box">
      <div class="image-title">原始图片</div>
      <img :src="previewUrl" alt="原始图片">
    </div>
    <div class="image-box">
      <div class="image-title">识别结果</div>
      <img :src="resultImage" alt="识别结果">
    </div>
  </div>
</template>

<script setup>
defineProps({
  previewUrl: String,
  resultImage: String
})
</script>

<style scoped>
.preview-section {
  margin-top: 30px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
}

.image-box {
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.image-box img {
  width: 100%;
  height: auto;
  display: block;
}

.image-title {
  background: #667eea;
  color: white;
  padding: 15px;
  font-size: 1.1em;
  font-weight: bold;
  text-align: center;
}

@media (max-width: 768px) {
  .preview-section {
    grid-template-columns: 1fr;
  }
}
</style>
