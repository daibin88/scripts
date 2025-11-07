#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import os
import cv2
import numpy as np
from PIL import Image


def extract_watch_face(image_path, debug=False):
    """
    从图像中提取表盘区域，结合轮廓检测和霍夫圆变换提高识别精度
    
    :param image_path: 图像文件路径
    :param debug: 是否启用调试模式，保存中间处理结果
    :return: 提取的表盘图像，如果未找到表盘则返回None
    """
    # 读取图像
    img = cv2.imread(image_path)
    if img is None:
        print(f"无法读取图像: {image_path}")
        return None
    
    # 创建图像副本用于处理
    img_copy = img.copy()
    
    # 转换为灰度图
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 高斯模糊，减少噪声
    blurred = cv2.GaussianBlur(gray, (7, 7), 0)
    
    # 方法1: 使用霍夫圆变换专门检测圆形 (更适合表盘识别)
    circles = cv2.HoughCircles(
        blurred, 
        cv2.HOUGH_GRADIENT, 
        dp=1.2, 
        minDist=100, 
        param1=50, 
        param2=30, 
        minRadius=20, 
        maxRadius=200
    )
    
    best_circle = None
    
    # 如果霍夫圆变换找到圆形
    if circles is not None:
        circles = np.uint16(np.around(circles))
        # 选择最大的圆作为表盘
        max_radius = 0
        for i in circles[0, :]:
            if i[2] > max_radius and i[2] > 20:  # 确保最小半径
                max_radius = i[2]
                best_circle = (i[0], i[1], i[2])
    
    # 如果霍夫圆变换没有找到合适的圆形，回退到轮廓检测方法
    if best_circle is None:
        # Canny边缘检测
        edges = cv2.Canny(blurred, 30, 100)
        
        # 寻找轮廓
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        max_area = 0
        for contour in contours:
            # 计算轮廓面积
            area = cv2.contourArea(contour)
            
            # 跳过太小的轮廓
            if area < 300:  # 进一步降低阈值
                continue
            
            # 使用最小外接圆来检测圆形
            (x, y), radius = cv2.minEnclosingCircle(contour)
            
            # 计算圆形度（越接近1越圆）
            perimeter = cv2.arcLength(contour, True)
            circularity = 4 * np.pi * area / (perimeter * perimeter) if perimeter > 0 else 0
            
            # 选择符合条件的圆形轮廓（面积最大的圆形轮廓）
            if circularity > 0.5 and area > max_area and radius > 15:  # 进一步放宽条件
                max_area = area
                best_circle = (int(x), int(y), int(radius))
    
    # 如果找到了合适的圆形轮廓，提取表盘区域
    if best_circle is not None:
        x, y, radius = best_circle
        
        # 扩展半径，确保包含完整表盘
        expand_radius = int(radius * 1.2)  # 增加扩展比例到20%
        
        # 计算裁剪区域
        x1 = max(0, x - expand_radius)
        y1 = max(0, y - expand_radius)
        x2 = min(img.shape[1], x + expand_radius)
        y2 = min(img.shape[0], y + expand_radius)
        
        # 裁剪表盘区域
        watch_face = img[y1:y2, x1:x2]
        
        # 调试模式：保存中间处理结果
        if debug:
            debug_img = img_copy.copy()
            cv2.circle(debug_img, (x, y), radius, (0, 255, 0), 3)
            cv2.circle(debug_img, (x, y), 5, (0, 0, 255), -1)
            cv2.rectangle(debug_img, (x1, y1), (x2, y2), (255, 0, 0), 3)
            
            # 保存调试图像
            debug_path = os.path.join(os.path.dirname(image_path), 
                                     f"debug_{os.path.basename(image_path)}")
            cv2.imwrite(debug_path, debug_img)
            print(f"已保存调试图像: {debug_path}")
    else:
        watch_face = None
    
    return watch_face


def batch_extract_watch_faces(input_folder, output_folder, debug=False):
    """
    批量从输入文件夹中的图像提取表盘区域，并保存到输出文件夹
    
    :param input_folder: 包含表盘图像的输入文件夹路径
    :param output_folder: 保存提取后表盘图像的输出文件夹路径
    """
    # 确保输出文件夹存在
    os.makedirs(output_folder, exist_ok=True)
    
    # 获取输入文件夹中的所有图像文件
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
    image_files = [f for f in os.listdir(input_folder) 
                   if any(f.lower().endswith(ext) for ext in image_extensions)]
    
    if not image_files:
        print(f"在 {input_folder} 中未找到图像文件")
        return
    
    print(f"在 {input_folder} 中找到 {len(image_files)} 个图像文件")
    
    # 处理每个图像文件
    success_count = 0
    
    for image_file in image_files:
        try:
            # 构建完整的输入文件路径
            input_path = os.path.join(input_folder, image_file)
            
            # 提取表盘区域
            watch_face = extract_watch_face(input_path, debug)
            
            if watch_face is not None:
                # 构建输出文件路径（统一保存为BMP格式）
                base_name = os.path.splitext(image_file)[0]  # 获取文件名（不含扩展名）
                output_filename = f"{base_name}.bmp"  # 添加.bmp扩展名
                output_path = os.path.join(output_folder, output_filename)
                
                # 保存提取的表盘图像为BMP格式
                # 移除可能不兼容的参数，只保留基本的imwrite调用
                cv2.imwrite(output_path, watch_face)
                print(f"已提取表盘: {output_filename}")
                success_count += 1
            else:
                print(f"未在 {image_file} 中找到表盘")
        except Exception as e:
            print(f"处理 {image_file} 时出错: {e}")
    
    print(f"\n处理完成，共成功提取 {success_count} 个表盘图像。结果保存在 {output_folder}")


def main():
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description='从表盘库图像中提取完整的表盘区域')
    parser.add_argument('input_folder', help='包含表盘图像的输入文件夹路径')
    parser.add_argument('output_folder', help='保存提取后表盘图像的输出文件夹路径')
    parser.add_argument('--debug', action='store_true', help='启用调试模式，保存中间处理结果')
    
    # 解析命令行参数
    args = parser.parse_args()
    
    # 检查输入文件夹是否存在
    if not os.path.exists(args.input_folder):
        print(f"错误: 输入文件夹 '{args.input_folder}' 不存在")
        return
    
    # 批量提取表盘区域
    batch_extract_watch_faces(args.input_folder, args.output_folder, args.debug)


if __name__ == '__main__':
    main()