#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图像行提取工具
功能: 从一个BMP图像中任意取出4行数据，只保留一行，其余行使用0填充，并可从第二个图像提取多行数据填充对应行
用法: python extract_4lines_from_bmp.py 输入图像.bmp 输出图像.bmp 起始行号 保留行号 [第二个图像.bmp]
"""

import os
import sys
import argparse
from PIL import Image
import numpy as np


def extract_4lines(input_image_path, output_image_path, start_line, keep_line, b_image_path=None):
    """
    从BMP图像中提取4行数据，只保留一行，其余行使用0填充，并可从第二个图像提取多行数据填充对应行
    
    参数:
        input_image_path: 输入BMP图像的路径
        output_image_path: 输出BMP图像的路径
        start_line: 起始行号（从0开始计数）
        keep_line: 要保留的行号（相对于提取区域，0-3）
        b_image_path: 第二个BMP图像的路径（可选）
    
    返回:
        bool: 提取成功返回True，失败返回False
    """
    # 检查输入文件是否存在
    if not os.path.exists(input_image_path):
        print(f"错误: 输入文件不存在: {input_image_path}")
        return False
    
    # 检查第二个图像文件是否存在（如果提供了）
    if b_image_path and not os.path.exists(b_image_path):
        print(f"错误: 第二个图像文件不存在: {b_image_path}")
        # return False
    
    try:
        # 打开第一个图像
        img = Image.open(input_image_path)
        
        # 获取图像宽度和高度
        width, height = img.size
        
        # 验证起始行号是否有效
        if start_line < 0 or start_line + 3 >= height:
            print(f"错误: 起始行号无效。图像高度为{height}，有效起始行号范围为0到{height-4}")
            return False
        
        # 验证保留行号是否有效
        if keep_line < 0 or keep_line > 3:
            print(f"错误: 保留行号无效。有效范围为0到3")
            return False
        
        # 定义裁剪区域 (左, 上, 右, 下)
        crop_box = (0, start_line, width, start_line + 4)
        
        # 裁剪图像
        cropped_img = img.crop(crop_box)
        
        # 将PIL图像转换为numpy数组以便进行行操作
        img_array = np.array(cropped_img)
        
        # 创建一个全0的数组，尺寸与裁剪后的图像相同
        result_array = np.zeros_like(img_array)
        
        # 保留指定的行，其余行保持为0
        result_array[keep_line, :, :] = img_array[keep_line, :, :]
        
        # 处理第二个图像（如果提供了并且keep_line > 0）
        if b_image_path and keep_line > 0:
            # 打开第二个图像
            b_img = Image.open(b_image_path)
            
            # 检查第二个图像的分辨率是否与截取的图像相同（宽度相同，高度为4）
            b_width, b_height = b_img.size
            cropped_width, cropped_height = cropped_img.size
            if b_width != cropped_width or b_height != cropped_height:
                print(f"错误: 第二个图像的分辨率 ({b_width}x{b_height}) 与截取的图像分辨率 ({cropped_width}x{cropped_height}) 不匹配")
                return False
            
            # 转换为numpy数组以便进行行操作
            b_img_array = np.array(b_img)
            
            # 根据keep_line的值从第二个图像中提取对应数量的行
            # keep_line = 1: 提取第0行，填充到结果图像的第0行
            # keep_line = 2: 提取第0-1行，填充到结果图像的第0-1行
            # keep_line = 3: 提取第0-2行，填充到结果图像的第0-2行
            rows_to_extract = min(keep_line, 3)  # 确保不超过3行
            
            # 验证要从第二个图像中提取的行号范围是否有效
            if rows_to_extract - 1 >= b_height:
                print(f"错误: 要从第二个图像中提取的行号范围无效。图像高度为{b_height}，有效行号范围为0到{b_height-1}")
                return False
            
            # 从第二个图像中提取指定范围的行并填充到结果图像
            if rows_to_extract > 0:
                for i in range(rows_to_extract):
                    result_array[i, :, :] = b_img_array[i, :, :]
                
                print(f"从第二个图像提取第0-{rows_to_extract-1}行数据并填充到结果图像的第0-{rows_to_extract-1}行")
        
        # 将numpy数组转换回PIL图像
        result_img = Image.fromarray(result_array)
        
        # 创建输出目录（如果不存在）
        output_dir = os.path.dirname(output_image_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        
        # 保存处理后的图像
        result_img.save(output_image_path, 'BMP')
        
        print(f"成功提取并处理4行数据！")
        print(f"输入图像: {input_image_path}")
        print(f"输出图像: {output_image_path}")
        print(f"提取行范围: 第{start_line}行到第{start_line+3}行")
        print(f"保留行: 提取区域内的第{keep_line}行（对应原图像第{start_line + keep_line}行）")
        if b_image_path:
            print(f"第二个图像: {b_image_path}")
        return True
    
    except Exception as e:
        print(f"错误: 处理图像时发生异常: {str(e)}")
        return False


def main():
    # Python 2编码设置
    if sys.version_info[0] == 2:
        reload(sys)
        sys.setdefaultencoding('utf-8')
    
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='图像行提取工具 - 从BMP图像中提取任意4行数据并只保留指定行')
    parser.add_argument('input_image', help='输入BMP图像的路径')
    parser.add_argument('output_image', help='输出BMP图像的路径')
    parser.add_argument('start_line', type=int, help='起始行号（从0开始计数）')
    parser.add_argument('keep_line', type=int, help='要保留的行号（相对于提取区域，0-3）')
    parser.add_argument('b_image', nargs='?', help='第二个BMP图像的路径（可选）')
    
    args = parser.parse_args()
    
    # 执行提取
    success = extract_4lines(args.input_image, args.output_image, args.start_line, args.keep_line, args.b_image)
    if not success:
        sys.exit(1)


if __name__ == '__main__':
    main()