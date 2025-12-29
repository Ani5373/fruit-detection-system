# 🍎 AI水果识别系统

基于 YOLOv8 + Vue 3 的智能水果识别系统

## ✨ 功能特性

- 🎯 支持识别 10 种常见水果
- 📤 三种上传方式：点击、拖拽、粘贴 (Ctrl+V)
- ⚙️ 可调节置信度阈值
- 🎨 实时可视化检测结果
- 📱 响应式设计，支持移动端

## 🚀 快速启动

### 方式1：一键启动（推荐）
双击 `启动完整项目.bat` 即可！

### 方式2：手动启动

**后端：**
```bash
cd backend
python app.py
```

**前端：**
```bash
cd web-frontend
npm install
npm run dev
```

然后访问 http://localhost:3000

## 📁 项目结构

```
├── backend/               # 后端服务
│   ├── app.py            # Flask API
│   └── compare_models.py # 模型对比工具
├── web-frontend/         # 前端应用 (Vue 3)
│   ├── src/
│   │   ├── components/   # Vue 组件
│   │   └── App.vue       # 主应用
│   └── package.json
├── training/             # 训练脚本
│   ├── v1_baseline/      # 第一次训练
│   └── v2_improved/      # 第二次训练
├── runs/                 # 训练结果（不上传）
├── data/                 # 数据集（不上传）
└── requirements.txt      # Python依赖
```

## 🔧 技术栈

**后端：**
- Python 3.8+
- Flask + Flask-CORS
- YOLOv8 (Ultralytics)
- OpenCV
- Pillow

**前端：**
- Vue 3
- Vite
- Axios

## 📦 安装依赖

**Python依赖：**
```bash
pip install -r requirements.txt
```

**Node.js依赖：**
```bash
cd web-frontend
npm install
```

## 🎯 支持的水果类别

| 类别 | 中文 | Emoji |
|------|------|-------|
| Apple | 苹果 | 🍎 |
| Banana | 香蕉 | 🍌 |
| Grape | 葡萄 | 🍇 |
| Lemon | 柠檬 | 🍋 |
| Mango | 芒果 | 🥭 |
| Orange | 橙子 | 🍊 |
| Peach | 桃子 | 🍑 |
| Pear | 梨 | 🍐 |
| Pomegranate | 石榴 | 🍒 |
| Strawberry | 草莓 | 🍓 |

## 🔍 模型信息

- **模型架构**: YOLOv8m
- **训练数据**: Roboflow fruit-detector-yahev v9
- **最佳mAP50**: 76.6%
- **输入尺寸**: 640×640

## 🛠️ 使用说明

1. 启动应用
2. 上传水果图片（支持点击、拖拽、粘贴）
3. 调整置信度阈值（推荐25-50%）
4. 点击"开始识别"
5. 查看检测结果

## ⚙️ 配置说明

**置信度阈值：**
- 低阈值（10-30%）：检测更多目标，但可能误检
- 中阈值（30-50%）：平衡准确率和召回率（推荐）
- 高阈值（50-80%）：只显示高置信度结果，可能漏检

## 🆘 常见问题

**Q: 启动失败？**
- 确保已安装 Python 3.8+ 和 Node.js 14+
- 检查虚拟环境：`python -m venv venv`
- 安装依赖：`pip install -r requirements.txt`

**Q: 识别不准确？**
- 调整置信度阈值（推荐25-50%）
- 使用清晰、光线充足的图片
- 确保水果在图片中清晰可见

**Q: 模型文件在哪里？**
- 模型文件较大（~50MB），未上传到GitHub
- 需要自行训练或从Release下载

## 📊 训练说明

如需重新训练模型：

```bash
cd training/v1_baseline
python train.py
```

训练参数可在 `train.py` 中修改。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [Roboflow](https://roboflow.com/) 提供数据集
- [Vue.js](https://vuejs.org/)
- [Flask](https://flask.palletsprojects.com/)
