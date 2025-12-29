"""
YOLOv8 水果检测系统 - 训练脚本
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
    
    # 查找最新的训练文件夹
    project_path = Path(project)
    latest_checkpoint = None
    latest_epochs = 0
    
    # 搜索所有可能的训练文件夹
    if project_path.exists():
        for folder in project_path.glob(f'{name}*'):
            checkpoint_path = folder / 'weights' / 'last.pt'
            if checkpoint_path.exists():
                try:
                    ckpt = torch.load(checkpoint_path, map_location='cpu', weights_only=False)
                    completed_epochs = ckpt.get('epoch', -1) + 1
                    if completed_epochs > latest_epochs:
                        latest_epochs = completed_epochs
                        latest_checkpoint = checkpoint_path
                except:
                    continue
    
    if latest_checkpoint and latest_epochs > 0 and latest_epochs < epochs:
        print("\n检测到未完成的训练")
        print("=" * 50)
        print(f"✓ 找到断点文件: {latest_checkpoint}")
        print(f"✓ 已完成: {latest_epochs} 轮")
        print(f"✓ 将继续训练到第 {epochs} 轮...")
        print("=" * 50)
        
        # 使用 resume 模式继续训练
        model = YOLO(str(latest_checkpoint))
        resume_training = True
    elif latest_checkpoint and latest_epochs >= epochs:
        print("\n训练已完成")
        print("=" * 50)
        print(f"✓ 找到训练文件: {latest_checkpoint}")
        print(f"✓ 已完成 {latest_epochs} 轮，目标是 {epochs} 轮")
        print(f"✓ 如需继续训练，请增加 epochs 参数")
        print("=" * 50)
        return None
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
        
        # 数据增强参数
        hsv_h=0.015,      # 色调增强
        hsv_s=0.7,        # 饱和度增强
        hsv_v=0.4,        # 亮度增强
        degrees=15.0,     # 旋转角度 ±15°
        translate=0.1,    # 平移
        scale=0.5,        # 缩放
        shear=0.0,        # 剪切
        perspective=0.0,  # 透视
        flipud=0.2,       # 垂直翻转概率
        fliplr=0.5,       # 水平翻转概率
        mosaic=1.0,       # Mosaic 增强
        mixup=0.0,        # Mixup 增强
        
        # 训练设置
        patience=50,      # 早停耐心值
        save=True,        # 保存检查点
        save_period=-1,   # 每 N 轮保存一次（-1 表示仅保存最后和最佳）
        cache=cache,      # 缓存图像到内存（提高GPU利用率）
        device='',        # 自动选择设备
        workers=workers,  # 数据加载线程数（增加可提高GPU利用率）
        optimizer='auto', # 优化器
        verbose=True,     # 详细输出
        seed=0,           # 随机种子
        deterministic=True, # 确定性训练
        amp=True,         # 自动混合精度训练（提高GPU利用率）
        
        # 验证设置
        val=True,         # 训练时验证
        plots=True,       # 保存训练图表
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
        
        # 3. 训练模型 - 高精度配置
        # ==========================================
        # 训练参数说明：
        # - model_size: 模型大小 (n/s/m/l/x，越大精度越高)
        # - epochs: 训练轮次（自定义）
        # - batch_size: 批次大小（根据GPU显存调整）
        # - img_size: 图像尺寸（640标准，1280高精度）
        # - cache: 缓存到内存（True需要16GB+ RAM）
        # - workers: 数据加载线程数（根据CPU核心数）
        # ==========================================
        
        results = train_model(
            data_yaml=data_yaml,
            model_size='m',      # 高精度模型：m (可选: s/m/l/x)
            epochs=140,            # 训练轮次：自定义修改这里
            batch_size=8,        # 批次大小：降低以适应8GB显存
            img_size=640,        # 图像尺寸：640或1280
            cache=False,         # 缓存：关闭以节省内存
            workers=4,           # 数据线程：降低以减少内存占用
        )
        
        print("\n✓ 训练完成！")
        
    except Exception as e:
        print(f"\n✗ 错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
