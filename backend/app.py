"""
水果识别 Web API
使用 Flask + YOLO 提供图像识别服务
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from ultralytics import YOLO
from PIL import Image
import io
import base64
import cv2
import numpy as np

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 加载最佳模型
print("正在加载模型...")
model = YOLO('runs/train/fruit_detector3/weights/best.pt')
print("✅ 模型加载成功！")

# 水果类别（中英文对照）
FRUIT_NAMES = {
    'Apple': '苹果 🍎',
    'Banana': '香蕉 🍌',
    'Grape': '葡萄 🍇',
    'Lemon': '柠檬 🍋',
    'Mango': '芒果 🥭',
    'Orange': '橙子 🍊',
    'Peach': '桃子 🍑',
    'Pear': '梨 🍐',
    'Pomegranate': '石榴 🍒',
    'Strawberry': '草莓 🍓'
}

@app.route('/')
def index():
    """返回主页 HTML"""
    # index.html 在同一目录下
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(current_dir, 'index.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    """提供静态文件"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(os.path.join(current_dir, 'static'), filename)

@app.route('/predict', methods=['POST'])
def predict():
    """
    接收图片并返回识别结果
    """
    try:
        # 检查是否有文件上传
        if 'image' not in request.files:
            return jsonify({'error': '没有上传图片'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': '文件名为空'}), 400
        
        # 获取置信度阈值（默认0.5）
        confidence_threshold = float(request.form.get('confidence', 0.5))
        confidence_threshold = max(0.1, min(0.95, confidence_threshold))  # 限制在0.1-0.95之间
        
        # 读取图片
        image_bytes = file.read()
        image = Image.open(io.BytesIO(image_bytes))
        
        # 转换为OpenCV格式（BGR）
        img_array = np.array(image)
        if len(img_array.shape) == 2:  # 灰度图
            img_array = cv2.cvtColor(img_array, cv2.COLOR_GRAY2BGR)
        elif img_array.shape[2] == 4:  # RGBA
            img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGR)
        else:  # RGB
            img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        
        # 进行预测
        # 使用更宽松的参数来检测更多目标
        results = model(img_array, 
                       conf=confidence_threshold,  # 使用用户设置的置信度
                       iou=0.45,  # NMS的IOU阈值
                       max_det=50,  # 最多检测50个目标
                       agnostic_nms=False,  # 不使用类别无关的NMS
                       verbose=False)
        
        # 解析结果
        detections = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # 获取检测信息
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                xyxy = box.xyxy[0].tolist()
                
                # 获取类别名称
                class_name = result.names[cls_id]
                chinese_name = FRUIT_NAMES.get(class_name, class_name)
                
                detections.append({
                    'class': class_name,
                    'chinese_name': chinese_name,
                    'confidence': round(conf * 100, 2),
                    'bbox': {
                        'x1': int(xyxy[0]),
                        'y1': int(xyxy[1]),
                        'x2': int(xyxy[2]),
                        'y2': int(xyxy[3])
                    }
                })
        
        # 在图片上绘制检测框
        annotated_img = results[0].plot()
        
        # 转换为base64
        _, buffer = cv2.imencode('.jpg', annotated_img)
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        
        return jsonify({
            'success': True,
            'count': len(detections),
            'detections': detections,
            'annotated_image': f'data:image/jpeg;base64,{img_base64}'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({'status': 'healthy', 'model_loaded': True})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🍎 水果识别API服务启动")
    print("="*60)
    print("📡 API地址: http://localhost:5000")
    print("📊 支持的水果类别:")
    for eng, chi in FRUIT_NAMES.items():
        print(f"   - {eng}: {chi}")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
