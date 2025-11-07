#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
图像扩展工具：将文件夹下所有360*1230尺寸的BMP图像在水平方向右侧添加180列黑色像素，
使图像变为540*1230尺寸，并保存为数字命名的BMP图像到新文件夹。
"""
from __future__ import print_function
import os
import sys
import argparse
from PIL import Image


def expand_images_horizontally(input_folder, output_folder):
    """
    水平方向扩展图像尺寸
    
    :param input_folder: 输入文件夹路径
    :param output_folder: 输出文件夹路径
    """
    # 创建输出文件夹
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print("创建输出文件夹: {}".format(output_folder))
    
    # 获取所有BMP文件
    bmp_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.bmp')]
    
    if not bmp_files:
        print("输入文件夹中没有找到BMP文件")
        return
    
    # 处理每个BMP文件
    for idx, filename in enumerate(bmp_files):
        try:
            # 构建文件路径
            input_path = os.path.join(input_folder, filename)
            
            # 打开图像
            with Image.open(input_path) as img:
                # 检查图像尺寸
                if img.size != (360, 1230):
                    print("警告: {} 尺寸为{}，不是预期的360*1230，跳过处理".format(filename, img.size))
                    continue
                
                # 创建新的540*1230黑色背景图像
                new_img = Image.new('RGB', (540, 1230), (0, 0, 0))  # 黑色背景
                
                # 将原图粘贴到新图像的左侧
                new_img.paste(img, (0, 0))
                
                # 保存为数字命名的BMP文件
                output_filename = "{:04d}.bmp".format(idx + 1)
                output_path = os.path.join(output_folder, output_filename)
                new_img.save(output_path, 'BMP')
                
                print("已处理: {} -> {}".format(filename, output_filename))
        
        except Exception as e:
            print("处理 {} 时出错: {}".format(filename, str(e)))
    
    print("图像水平扩展完成，共处理 {} 个文件".format(len(bmp_files)))


def main():
    parser = argparse.ArgumentParser(description='将BMP图像水平方向右侧添加180列黑色像素')
    parser.add_argument('input_folder', help='输入文件夹路径')
    parser.add_argument('output_folder', help='输出文件夹路径')
    
    # 如果没有提供参数，则使用默认值
    if len(sys.argv) == 1:
        # 尝试使用相对路径
        input_folder = 'src_img'
        output_folder = 'expanded_img'
        print("使用默认路径: 输入文件夹={}, 输出文件夹={}".format(input_folder, output_folder))
    else:
        args = parser.parse_args()
        input_folder = args.input_folder
        output_folder = args.output_folder
    
    # 检查输入文件夹是否存在
    if not os.path.exists(input_folder):
        print("错误: 输入文件夹 '{}' 不存在".format(input_folder))
        sys.exit(1)
    
    # 执行图像扩展
    expand_images_horizontally(input_folder, output_folder)


if __name__ == '__main__':
    main()