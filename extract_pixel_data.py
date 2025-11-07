#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图像像素数据提取工具
功能: 获取BMP图像上垂直方向的某一行，多个列的像素数据
用法: python extract_pixel_data.py 输入图像.bmp 行号 起始列 终点列 [输出文件.txt]
要求: 输入图像必须为BMP格式，行列号必须在图像范围内
"""

import os
import sys
import argparse
from PIL import Image


def extract_pixel_data(input_image_path, row, start_col, end_col, output_file=None):
    """
    获取BMP图像上指定行和列范围内的像素数据
    
    参数:
        input_image_path: 输入BMP图像的路径
        row: 要提取的行号（从0开始）
        start_col: 起始列号（从0开始，包含）
        end_col: 终点列号（从0开始，包含）
        output_file: 输出文件路径（可选，不指定则只打印到控制台）
        
    返回:
        bool: 处理成功返回True，失败返回False
    """
    # 检查输入文件是否存在
    if not os.path.exists(input_image_path):
        print(f"错误: 输入文件不存在: {input_image_path}")
        return False
    
    try:
        # 打开图像
        img = Image.open(input_image_path)
        # 转换为RGB模式以确保一致性
        img = img.convert('RGB')
        
        # 获取图像宽度和高度
        width, height = img.size
        
        # 检查行号是否在范围内
        if row < 0 or row >= height:
            print(f"错误: 行号({row})超出图像范围(0-{height-1})")
            return False
        
        # 检查列号是否在范围内
        if start_col < 0 or start_col >= width:
            print(f"错误: 起始列号({start_col})超出图像范围(0-{width-1})")
            return False
        if end_col < 0 or end_col >= width:
            print(f"错误: 终点列号({end_col})超出图像范围(0-{width-1})")
            return False
        if start_col > end_col:
            print(f"错误: 起始列号({start_col})大于终点列号({end_col})")
            return False
        
        # 存储结果数据
        results = []
        header = "坐标(x,y)\tR\tG\tB"
        results.append(header)
        
        # 提取指定行和列范围内的像素数据
        print(f"正在提取图像 {input_image_path} 的像素数据...")
        print(f"图像尺寸: {width}x{height}")
        print(f"提取行: {row}, 列范围: {start_col}-{end_col}")
        
        for col in range(start_col, end_col + 1):
            # 获取像素RGB值
            r, g, b = img.getpixel((col, row))
            # 格式化为一行数据
            result_line = f"({col},{row})\t{r}\t{g}\t{b}"
            results.append(result_line)
        
        # 输出结果
        if output_file:
            # 创建输出文件的目录（如果不存在）
            output_dir = os.path.dirname(output_file)
            if output_dir and not os.path.exists(output_dir):
                try:
                    os.makedirs(output_dir, exist_ok=True)
                    print(f"已创建输出文件夹: {output_dir}")
                except Exception as e:
                    print(f"创建输出文件夹时出错: {str(e)}")
                    return False
            
            # 写入文件
            with open(output_file, 'w') as f:
                for line in results:
                    f.write(line + '\n')
            print(f"像素数据已保存到: {output_file}")
        
        # 打印到控制台（无论是否保存文件）
        print("\n" + "="*40)
        print("像素数据详情:")
        print("="*40)
        for line in results:
            print(line)
        print("="*40)
        print(f"成功提取 {end_col - start_col + 1} 个像素的RGB数据")
        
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
    parser = argparse.ArgumentParser(description='图像像素数据提取工具')
    parser.add_argument('input_image', help='输入BMP图像的路径')
    parser.add_argument('row', type=int, help='要提取的行号（从0开始）')
    parser.add_argument('start_col', type=int, help='起始列号（从0开始）')
    parser.add_argument('end_col', type=int, help='终点列号（从0开始）')
    parser.add_argument('output_file', nargs='?', help='输出文件路径（可选）')
    
    args = parser.parse_args()
    
    # 执行像素数据提取
    success = extract_pixel_data(
        args.input_image,
        args.row,
        args.start_col,
        args.end_col,
        args.output_file
    )
    if not success:
        sys.exit(1)


if __name__ == '__main__':
    main()