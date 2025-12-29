"""
对比两个训练模型的检测效果
"""
from ultralytics import YOLO
import cv2
import os
import sys

# 测试图片路径
if len(sys.argv) > 1:
    test_image = sys.argv[1]
else:
    test_image = '1.png'

if not os.path.exists(test_image):
    print(f"❌ 测试图片不存在: {test_image}")
    print(f"用法: python compare_models.py <图片路径>")
    exit(1)

print("=" * 80)
print("🔍 模型对比测试")
print("=" * 80)
print(f"测试图片: {test_image}\n")

# 模型路径
models = {
    "第一次训练 (YOLOv8m)": "runs/train/fruit_detector3/weights/best.pt",
    "第二次训练 (YOLOv8l)": "runs/train/fruit_detector_improved2/weights/best.pt"
}

# 测试不同的置信度阈值
confidence_thresholds = [0.1, 0.25, 0.5, 0.7]

for model_name, model_path in models.items():
    if not os.path.exists(model_path):
        print(f"⚠️  {model_name} 模型不存在: {model_path}")
        continue
    
    print(f"\n{'='*80}")
    print(f"📊 {model_name}")
    print(f"{'='*80}")
    
    model = YOLO(model_path)
    
    for conf in confidence_thresholds:
        print(f"\n置信度阈值: {conf*100:.0f}%")
        print("-" * 40)
        
        # 进行推理
        results = model(test_image, conf=conf, iou=0.45, verbose=False)
        
        detections = results[0].boxes
        
        if len(detections) > 0:
            # 统计每个类别的检测数量
            class_counts = {}
            for box in detections:
                class_id = int(box.cls[0])
                class_name = results[0].names[class_id]
                confidence = float(box.conf[0])
                
                if class_name not in class_counts:
                    class_counts[class_name] = []
                class_counts[class_name].append(confidence)
            
            # 显示结果
            print(f"✅ 检测到 {len(detections)} 个目标")
            for class_name, confidences in sorted(class_counts.items()):
                avg_conf = sum(confidences) / len(confidences)
                print(f"   - {class_name}: {len(confidences)} 个 (平均置信度: {avg_conf:.2%})")
        else:
            print(f"❌ 未检测到任何目标")
        
        # 保存标注图片（仅保存置信度0.25的结果）
        if conf == 0.25:
            annotated = results[0].plot()
            output_name = f"compare_{model_name.replace(' ', '_').replace('(', '').replace(')', '')}_conf{int(conf*100)}.jpg"
            cv2.imwrite(output_name, annotated)
            print(f"   💾 标注图片已保存: {output_name}")

print("\n" + "=" * 80)
print("✅ 对比测试完成！")
print("=" * 80)
print("\n💡 建议:")
print("1. 查看生成的标注图片，对比两个模型的检测效果")
print("2. 选择检测效果更好的模型")
print("3. 如果两个模型都不理想，需要重新训练")
