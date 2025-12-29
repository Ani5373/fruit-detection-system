<template>
  <div class="header">
    <h1>🍎 AI水果识别系统</h1>
    <p>基于 YOLOv8m 深度学习模型</p>
  </div>
</template>

<style scoped>
.header {
  text-align: center;
  color: white;
  margin-bottom: 30px;
}

.header h1 {
  font-size: 3em;
  margin-bottom: 10px;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

.header p {
  font-size: 1.2em;
  opacity: 0.9;
}

@media (max-width: 768px) {
  .header h1 {
    font-size: 2em;
  }
}
</style>
