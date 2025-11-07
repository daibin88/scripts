#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import os
from PIL import Image

def convert_jpg_to_bmp(input_folder, output_folder, width=None, height=None):
    """
    将文件夹下的所有JPG图像转换为BMP格式，并按照指定规则重命名
    
    :param input_folder: 输入文件夹路径
    :param output_folder: 输出文件夹路径
    :param width: 水平分辨率，如果指定，则只转换该宽度的图像
    :param height: 垂直分辨率，如果指定，则只转换该高度的图像
    """
    # 确保输出文件夹存在
    os.makedirs(output_folder, exist_ok=True)
    
    # 获取输入文件夹中所有的JPG文件
    jpg_files = [f for f in os.listdir(input_folder) 
                 if f.lower().endswith('.jpg') or f.lower().endswith('.jpeg')]
    
    if not jpg_files:
        print(f"在 {input_folder} 中未找到JPG文件")
        return
    
    print(f"在 {input_folder} 中找到 {len(jpg_files)} 个JPG文件")
    
    # 转换并保存每个JPG文件
    for i, jpg_file in enumerate(jpg_files, 1):
        try:
            # 构建完整的输入文件路径
            input_path = os.path.join(input_folder, jpg_file)
            
            # 打开图像
            img = Image.open(input_path)
            
            # 检查图像分辨率是否符合要求
            img_width, img_height = img.size
            if width is not None and height is not None:
                if img_width != width or img_height != height:
                    print(f"跳过 {jpg_file}: 分辨率 {img_width}x{img_height} 不符合要求 {width}x{height}")
                    continue
            
            # 构建输出文件名和路径
            output_filename = f"sfcs_{i:04d}.bmp"  # 使用4位数字编号
            output_path = os.path.join(output_folder, output_filename)
            
            # 保存为BMP格式
            img.save(output_path, 'BMP')
            
            print(f"已转换: {jpg_file} -> {output_filename}")
        except Exception as e:
            print(f"处理 {jpg_file} 时出错: {e}")
    
    print(f"\n转换完成，共处理 {len(jpg_files)} 个文件。结果保存在 {output_folder}")

def main():
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description='将文件夹中的JPG图像转换为BMP格式')
    parser.add_argument('input_folder', help='包含JPG图像的输入文件夹路径')
    parser.add_argument('output_folder', help='保存BMP图像的输出文件夹路径')
    parser.add_argument('--width', type=int, help='水平分辨率，只有该宽度的图像才会被转换')
    parser.add_argument('--height', type=int, help='垂直分辨率，只有该高度的图像才会被转换')
    
    # 解析命令行参数
    args = parser.parse_args()
    
    # 检查输入文件夹是否存在
    if not os.path.exists(args.input_folder):
        print(f"错误: 输入文件夹 '{args.input_folder}' 不存在")
        return
    
    # 调用转换函数
    convert_jpg_to_bmp(args.input_folder, args.output_folder, args.width, args.height)

if __name__ == '__main__':
    main()