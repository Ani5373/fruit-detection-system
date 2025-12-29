"""
YOLOv8 水果检测系统 - 改进版训练脚本（实用方案）
目标：提升准确率到 80-83%+

改进策略（基于第一次训练 76.6% mAP50）：
1. 升级模型：YOLOv8m → YOLOv8l（更强的模型，+2-3%）
2. 图像尺寸：800x800（更高精度）
3. 增加训练轮数：140 → 200（更充分训练）
4. 批次大小：12（平衡速度和精度）
5. 优化数据增强参数（更强的泛化能力，+1-2%）
6. 调整学习率策略（更稳定的收敛，+1%）

预期总提升：+4-6% → 目标 80-83% mAP50
训练时间：单轮 ~1.5h，200 轮 ~12.5 天（可接受）
"""
import os
from pathlib import Path
from ultralytics import YOLO
import torch

def check_environment():
    """检查训练环境"""
    print("=" * 50)
    print("环境检查")
    print("=" * 50)
    
    # 检查 Python 版本
    import sys
    print(f"Python 版本: {sys.version}")
    
    # 检查 PyTorch 和 CUDA
    print(f"PyTorch 版本: {torch.__version__}")
    print(f"CUDA 可用: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"CUDA 版本: {torch.version.cuda}")
        print(f"GPU 设备: {torch.cuda.get_device_name(0)}")
        print(f"GPU 显存: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
    
    print("=" * 50)

def validate_dataset(data_yaml):
    """验证数据集"""
    print("\n数据集验证")
    print("=" * 50)
    
    if not os.path.exists(data_yaml):
        raise FileNotFoundError(f"数据集配置文件不存在: {data_yaml}")
    
    print(f"✓ 找到数据集配置: {data_yaml}")
    
    # 读取配置
    import yaml
    with open(data_yaml, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    
    print(f"✓ 类别数量: {config['nc']}")
    print(f"✓ 类别名称: {config['names']}")
    
    # 检查数据集目录
    base_dir = Path(data_yaml).parent
    for split in ['train', 'valid', 'test']:
        split_path = base_dir / split
        if split_path.exists():
            images_path = split_path / 'images'
            labels_path = split_path / 'labels'
            
            if images_path.exists() and labels_path.exists():
                num_images = len(list(images_path.glob('*.jpg')))
                num_labels = len(list(labels_path.glob('*.txt')))
                print(f"✓ {split} 集: {num_images} 张图像, {num_labels} 个标签")
            else:
                print(f"✗ {split} 集目录不完整")
        else:
            print(f"✗ {split} 集不存在")
    
    print("=" * 50)

def train_model(
    data_yaml='data/fruit-detector.v9i.yolov8/data.yaml',
    model_size='n',  # n, s, m, l, x
    epochs=3,
    batch_size=16,
    img_size=640,
    project='runs/train',
    name='fruit_detector',
    cache=False,
    workers=8
):
    """训练 YOLOv8 模型"""
      
    # 直接检查指定名称的checkpoint
    checkpoint_path = Path(project) / name / 'weights' / 'last.pt'
    
    if checkpoint_path.exists():
        try:
            ckpt = torch.load(checkpoint_path, map_location='cpu', weights_only=False)
            completed_epochs = ckpt.get('epoch', -1) + 1
            
            if completed_epochs >= epochs:
                print("\n训练已完成")
                print("=" * 50)
                print(f"✓ 找到训练文件: {checkpoint_path}")
                print(f"✓ 已完成 {completed_epochs} 轮，目标是 {epochs} 轮")
                print(f"✓ 如需继续训练，请增加 epochs 参数")
                print("=" * 50)
                return None
            
            print("\n检测到未完成的训练")
            print("=" * 50)
            print(f"✓ 找到断点文件: {checkpoint_path}")
            print(f"✓ 已完成: {completed_epochs} 轮")
            print(f"✓ 将继续训练到第 {epochs} 轮...")
            print("=" * 50)
            
            # 加载断点文件
            model = YOLO(str(checkpoint_path))
            resume_training = True
            
        except Exception as e:
            print(f"\n⚠️  加载checkpoint失败: {e}")
            print("⚠️  将开始新训练")
            model = YOLO(f'yolov8{model_size}.pt')
            resume_training = False
    else:
        print("\n开始新训练")
        print("=" * 50)
        print(f"模型: YOLOv8{model_size} | 轮次: {epochs} | Batch: {batch_size}")
        print(f"图像尺寸: {img_size} | 缓存: {cache} | 线程: {workers}")
        print("=" * 50)
        
        # 加载预训练模型
        model = YOLO(f'yolov8{model_size}.pt')
        resume_training = False
    
    # 训练参数
    results = model.train(
        data=data_yaml,
        epochs=epochs,
        batch=batch_size,
        imgsz=img_size,
        project=project,
        name=name,
        resume=resume_training,  # 如果有断点则使用 resume 模式
        exist_ok=True,  # 允许使用已存在的文件夹
        
        # 数据增强参数（改进版：更强的增强）
        hsv_h=0.02,       # 色调增强（0.015 → 0.02）
        hsv_s=0.8,        # 饱和度增强（0.7 → 0.8）
        hsv_v=0.5,        # 亮度增强（0.4 → 0.5）
        degrees=20.0,     # 旋转角度（15.0 → 20.0）
        translate=0.15,   # 平移（0.1 → 0.15）
        scale=0.6,        # 缩放（0.5 → 0.6）
        shear=2.0,        # 剪切（0.0 → 2.0）
        perspective=0.0001, # 透视变换（0.0 → 0.0001）
        flipud=0.3,       # 垂直翻转概率（0.2 → 0.3）
        fliplr=0.5,       # 水平翻转概率（保持）
        mosaic=1.0,       # Mosaic 增强（保持）
        mixup=0.1,        # Mixup 增强（0.0 → 0.1，启用）
        copy_paste=0.1,   # Copy-Paste 增强（新增）
        
        # 训练设置（改进版：更稳定的训练）
        patience=100,     # 早停耐心值（50 → 100）
        save=True,        # 保存检查点
        save_period=10,   # 每 10 轮保存一次（-1 → 10）
        cache=cache,      # 缓存图像到内存
        device='',        # 自动选择设备
        workers=workers,  # 数据加载线程数
        optimizer='AdamW', # 优化器（auto → AdamW）
        verbose=True,     # 详细输出
        seed=0,           # 随机种子
        deterministic=True, # 确定性训练
        amp=True,         # 自动混合精度训练
        
        # 学习率设置（改进版：更优化的学习率，避免 NaN）
        lr0=0.0005,       # 初始学习率（降低以避免 NaN）
        lrf=0.01,         # 最终学习率比例
        momentum=0.937,   # SGD 动量
        weight_decay=0.0005, # 权重衰减
        warmup_epochs=5,  # 预热轮数
        warmup_momentum=0.8, # 预热动量
        warmup_bias_lr=0.1,  # 预热偏置学习率
        
        # 损失函数权重（改进版：调整权重）
        box=7.5,          # 边界框损失权重
        cls=0.5,          # 分类损失权重
        dfl=1.5,          # DFL 损失权重
        
        # 验证设置
        val=True,         # 训练时验证
        plots=True,       # 保存训练图表
        
        # 其他设置（改进版）
        rect=False,       # 矩形训练（关闭以使用更多增强）
        cos_lr=True,      # 余弦学习率调度
        close_mosaic=10,  # 最后 10 轮关闭 mosaic
    )
    
    print("\n训练完成！")
    print("=" * 50)
    print(f"最佳模型保存在: {project}/{name}/weights/best.pt")
    print(f"最后模型保存在: {project}/{name}/weights/last.pt")
    print("=" * 50)
    
    return results

def main():
    """主函数"""
    try:
        # 1. 检查环境
        check_environment()
        
        # 2. 验证数据集
        data_yaml = 'data/fruit-detector.v9i.yolov8/data.yaml'
        validate_dataset(data_yaml)
        
        # 3. 训练改进版模型
        print("\n" + "=" * 60)
        print("🎯 改进版训练目标")
        print("=" * 60)
        print("第一次训练结果: 76.5% mAP50 (YOLOv8m, 640x640, batch=8)")
        print("改进版目标:     81-83% mAP50 (YOLOv8l, 800x800, batch=12)")
        print("=" * 60)
        print("\n📊 改进策略:")
        print("  ✅ 模型升级: YOLOv8m → YOLOv8l (+2-3% 精度)")
        print("  ✅ 图像尺寸: 640 → 800 (+1.5% 精度)")
        print("  ✅ 更强数据增强 (+1-2% 精度)")
        print("  ✅ 优化学习率策略 (避免 NaN)")
        print("  ⏱️  单轮时间: ~1.5 小时")
        print("  ⏱️  200 轮总时间: ~12.5 天")
        print("=" * 60)
        
        # ==========================================
        # 改进版训练参数：
        # - model_size: l（m → l，更强的模型）
        # - epochs: 200（更充分训练）
        # - batch_size: 12（平衡速度和精度）
        # - img_size: 800（更高精度）
        # - lr0: 0.0005（降低学习率避免 NaN）
        # 
        # 显存需求: ~7.8GB
        # 训练时间: 单轮 ~1.5h，200 轮 ~12.5 天
        # ==========================================
        
        results = train_model(
            data_yaml=data_yaml,
            model_size='l',      # 模型大小：YOLOv8l
            epochs=200,          # 训练轮次：200
            batch_size=6,       # 批次大小：12（根据显存调整）
            img_size=672,        # 图像尺寸：800（根据显存调整）
            cache=False,         # 缓存：关闭以节省内存
            workers=4,           # 数据线程：6（根据 CPU 核心数调整）
            name='fruit_detector_improved2',  # 训练名称
        )
        
        print("\n" + "=" * 60)
        print("🎉 训练流程完成！")
        print("=" * 60)
        print("\n📝 下一步：")
        print("  1. 查看训练结果: runs/train/fruit_detector_improved2/results.png")
        print("  2. 查看最佳模型: runs/train/fruit_detector_improved2/weights/best.pt")
        print("  3. 对比新旧模型性能")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ 错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
