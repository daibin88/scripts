# -*- coding: utf-8 -*-

import argparse
import os
from PIL import Image
import numpy as np


def process_png_to_bmp(input_folder, output_folder):
    """
    将文件夹下的所有PNG图像转换为BMP格式，并根据要求进行填充
    
    :param input_folder: 输入文件夹路径
    :param output_folder: 输出文件夹路径
    """
    # 确保输出文件夹存在
    os.makedirs(output_folder, exist_ok=True)
    
    # 获取输入文件夹中所有的PNG文件
    png_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.png')]
    
    if not png_files:
        print(f"在 {input_folder} 中未找到PNG文件")
        return
    
    print(f"在 {input_folder} 中找到 {len(png_files)} 个PNG文件")
    
    # 转换并保存每个PNG文件
    for png_file in png_files:
        try:
            # 构建完整的输入文件路径
            input_path = os.path.join(input_folder, png_file)
            
            # 打开图像
            img = Image.open(input_path)
            
            # 获取原始图像尺寸
            width, height = img.size
            
            # 计算需要填充的宽度和高度
            pad_width = 0
            if width % 4 != 0:
                pad_width = 4 - (width % 4)
                new_width = width + pad_width
            else:
                new_width = width
                
            pad_height = 0
            if height % 2 != 0:
                pad_height = 1  # 因为2-1=1
                new_height = height + pad_height
            else:
                new_height = height
            
            # 创建一个新的黑色背景图像
            new_img = Image.new('RGBA', (new_width, new_height), (0, 0, 0, 255))
            
            # 处理透明图像，避免边缘出现彩色边缘
            if img.mode == 'RGBA':
                # 创建一个临时图像用于处理透明度
                temp_img = Image.new('RGBA', (width, height), (0, 0, 0, 255))
                # 分离Alpha通道
                r, g, b, a = img.split()
                # 使用Alpha通道作为掩码
                temp_img.paste(img, (0, 0), mask=a)
                # 将处理好的图像粘贴到新图像上
                new_img.paste(temp_img, (0, 0))
            else:
                # 非透明图像直接粘贴
                new_img.paste(img, (0, 0))
            
            # 转换为RGB模式以保存为BMP
            processed_img = new_img.convert('RGB')
            
            # 构建输出文件名和路径
            output_filename = os.path.splitext(png_file)[0] + '.bmp'
            output_path = os.path.join(output_folder, output_filename)
            
            # 保存为BMP格式
            processed_img.save(output_path, 'BMP')
            
            # 输出处理信息
            if pad_width > 0 or pad_height > 0:
                print(f"已转换并填充: {png_file} ({width}x{height} -> {new_width}x{new_height}) -> {output_filename}")
            else:
                print(f"已转换: {png_file} ({width}x{height}) -> {output_filename}")
                
        except Exception as e:
            print(f"处理 {png_file} 时出错: {e}")
    
    print(f"\n转换完成，共处理 {len(png_files)} 个文件。结果保存在 {output_folder}")


def main():
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description='将文件夹中的PNG图像转换为BMP格式并根据要求进行填充')
    parser.add_argument('input_folder', help='包含PNG图像的输入文件夹路径')
    parser.add_argument('output_folder', help='保存BMP图像的输出文件夹路径')
    
    # 解析命令行参数
    args = parser.parse_args()
    
    # 检查输入文件夹是否存在
    if not os.path.exists(args.input_folder):
        print(f"错误: 输入文件夹 '{args.input_folder}' 不存在")
        return
    
    # 调用转换函数
    process_png_to_bmp(args.input_folder, args.output_folder)


if __name__ == '__main__':
    main()