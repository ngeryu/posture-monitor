#!/usr/bin/env python3
"""
人脸遮盖工具 - 用于处理演示截图
保留检测框,模糊/遮盖人脸区域
"""

import cv2
import numpy as np
import sys
from pathlib import Path

def blur_face_region(image_path, output_path, blur_strength=50):
    """
    给图片中的人脸区域添加模糊效果
    
    Args:
        image_path: 输入图片路径
        output_path: 输出图片路径
        blur_strength: 模糊强度 (奇数,越大越模糊)
    """
    # 读取图片
    img = cv2.imread(image_path)
    if img is None:
        print(f"❌ 无法读取图片: {image_path}")
        return False
    
    height, width = img.shape[:2]
    print(f"📐 图片尺寸: {width}x{height}")
    
    # 加载人脸检测器
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    # 转换为灰度图进行检测
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 检测人脸
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )
    
    if len(faces) == 0:
        print("⚠️  未检测到人脸,请手动指定区域")
        return False
    
    print(f"✅ 检测到 {len(faces)} 个人脸区域")
    
    # 对每个人脸区域进行处理
    for i, (x, y, w, h) in enumerate(faces):
        print(f"处理人脸 {i+1}: x={x}, y={y}, w={w}, h={h}")
        
        # 扩展区域以覆盖脖子 (向下扩展50%)
        extended_h = int(h * 1.5)
        y_end = min(y + extended_h, height)
        
        # 提取人脸区域
        face_region = img[y:y_end, x:x+w]
        
        # 应用高斯模糊
        if blur_strength % 2 == 0:
            blur_strength += 1  # 确保是奇数
        
        blurred = cv2.GaussianBlur(
            face_region, 
            (blur_strength, blur_strength), 
            0
        )
        
        # 将模糊后的区域放回原图
        img[y:y_end, x:x+w] = blurred
    
    # 保存处理后的图片
    cv2.imwrite(output_path, img)
    print(f"✅ 已保存到: {output_path}")
    
    return True


def add_solid_mask(image_path, output_path, mask_color=(128, 128, 128)):
    """
    用纯色遮罩覆盖人脸区域
    
    Args:
        image_path: 输入图片路径
        output_path: 输出图片路径
        mask_color: 遮罩颜色 BGR格式
    """
    # 读取图片
    img = cv2.imread(image_path)
    if img is None:
        print(f"❌ 无法读取图片: {image_path}")
        return False
    
    height, width = img.shape[:2]
    
    # 加载人脸检测器
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    # 检测人脸
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))
    
    if len(faces) == 0:
        print("⚠️  未检测到人脸")
        return False
    
    print(f"✅ 检测到 {len(faces)} 个人脸区域")
    
    # 创建半透明遮罩
    overlay = img.copy()
    
    for i, (x, y, w, h) in enumerate(faces):
        # 扩展区域覆盖脖子
        extended_h = int(h * 1.5)
        y_end = min(y + extended_h, height)
        
        # 绘制纯色矩形
        cv2.rectangle(
            overlay,
            (x, y),
            (x + w, y_end),
            mask_color,
            -1  # 填充
        )
    
    # 混合原图和遮罩 (80%不透明)
    alpha = 0.8
    img = cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0)
    
    # 保存
    cv2.imwrite(output_path, img)
    print(f"✅ 已保存到: {output_path}")
    
    return True


def add_pixelated_mask(image_path, output_path, pixel_size=20):
    """
    给人脸区域添加马赛克效果
    
    Args:
        image_path: 输入图片路径
        output_path: 输出图片路径
        pixel_size: 马赛克块大小
    """
    # 读取图片
    img = cv2.imread(image_path)
    if img is None:
        print(f"❌ 无法读取图片: {image_path}")
        return False
    
    height, width = img.shape[:2]
    
    # 检测人脸
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))
    
    if len(faces) == 0:
        print("⚠️  未检测到人脸")
        return False
    
    print(f"✅ 检测到 {len(faces)} 个人脸区域")
    
    for i, (x, y, w, h) in enumerate(faces):
        # 扩展区域
        extended_h = int(h * 1.5)
        y_end = min(y + extended_h, height)
        
        # 提取人脸区域
        face_region = img[y:y_end, x:x+w]
        
        # 缩小再放大创建马赛克效果
        small = cv2.resize(
            face_region,
            (w // pixel_size, (y_end - y) // pixel_size),
            interpolation=cv2.INTER_LINEAR
        )
        
        pixelated = cv2.resize(
            small,
            (w, y_end - y),
            interpolation=cv2.INTER_NEAREST
        )
        
        # 放回原图
        img[y:y_end, x:x+w] = pixelated
    
    # 保存
    cv2.imwrite(output_path, img)
    print(f"✅ 已保存到: {output_path}")
    
    return True


if __name__ == "__main__":
    print("🎭 人脸遮盖工具")
    print("=" * 50)
    
    # 默认输入文件
    default_input = "截屏2026-03-16 15.52.12_1773647706514.png"
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = default_input
    
    if not Path(input_file).exists():
        print(f"❌ 文件不存在: {input_file}")
        print("\n使用方法:")
        print(f"  python3 {sys.argv[0]} <图片路径>")
        sys.exit(1)
    
    print(f"📁 输入文件: {input_file}")
    print()
    
    # 生成3种效果
    base_name = Path(input_file).stem
    
    print("🔄 处理方式1: 高斯模糊")
    output1 = f"{base_name}_模糊.png"
    blur_face_region(input_file, output1, blur_strength=51)
    print()
    
    print("🔄 处理方式2: 马赛克")
    output2 = f"{base_name}_马赛克.png"
    add_pixelated_mask(input_file, output2, pixel_size=15)
    print()
    
    print("🔄 处理方式3: 灰色遮罩")
    output3 = f"{base_name}_遮罩.png"
    add_solid_mask(input_file, output3, mask_color=(128, 128, 128))
    print()
    
    print("=" * 50)
    print("✅ 处理完成!")
    print()
    print("📁 生成的文件:")
    print(f"  - {output1}  (模糊效果)")
    print(f"  - {output2}  (马赛克效果)")
    print(f"  - {output3}  (灰色遮罩)")
    print()
    print("💡 选择你喜欢的效果,重命名后使用!")
