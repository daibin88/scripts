#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
生成幂函数曲线点并导出到CSV文件

使用方法:
    python generate_power_curve.py --exponent 0.9 --output output.csv

功能:
    - 生成y = x^exponent的曲线
    - 在0到1023范围内等间隔取32个点（包含端点）
    - 将结果保存到指定的CSV文件
    - 支持通过命令行参数配置指数和输出文件
"""

import argparse
import csv
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def generate_power_curve(exponent=0.9, num_points=32, x_max=1023):
    """
    生成幂函数曲线的等间隔点
    
    Args:
        exponent (float): 幂函数的指数
        num_points (int): 生成的点数
        x_max (int): x的最大值
        
    Returns:
        list: 包含(x, y)元组的列表
    """
    # 生成等间隔的x值
    x_values = np.linspace(0, x_max, num_points)
    
    # 计算对应的y值 y = x^exponent
    # 对于x=0，直接设置y=0避免浮点数精度问题
    y_values = np.zeros_like(x_values)
    non_zero_x = x_values > 0
    y_values[non_zero_x] = x_values[non_zero_x] ** exponent
    
    # 转换为整数（如果需要）
    y_values = np.round(y_values).astype(int)
    
    # 组合成点列表
    points = list(zip(x_values.astype(int), y_values))
    
    return points

def export_to_csv(points, output_file):
    """
    将点数据导出到CSV文件
    
    Args:
        points (list): 包含(x, y)元组的列表
        output_file (str): 输出CSV文件路径
        
    Returns:
        bool: 导出是否成功
    """
    try:
        # 确保输出目录存在
        output_dir = os.path.dirname(output_file)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
        
        # 写入CSV文件
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            csv_writer = csv.writer(csvfile)
            # 写入表头
            csv_writer.writerow(['x', 'y'])
            # 写入数据
            csv_writer.writerows(points)
        
        print(f"成功导出{len(points)}个点到文件: {output_file}")
        return True
    except Exception as e:
        print(f"导出CSV文件时出错: {str(e)}")
        return False

def plot_curve(points, exponent):
    """
    绘制生成的曲线（可选功能）
    
    Args:
        points (list): 包含(x, y)元组的列表
        exponent (float): 幂函数的指数
    """
    try:
        x_values, y_values = zip(*points)
        plt.figure(figsize=(10, 6))
        plt.plot(x_values, y_values, 'o-', label=f'y = x^{exponent}')
        plt.title(f'Power Curve: y = x^{exponent}')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        
        # 保存图像到与CSV相同目录
        output_dir = os.path.dirname(args.output)
        if output_dir:
            img_path = os.path.join(output_dir, f'curve_x^{exponent}.png')
        else:
            img_path = f'curve_x^{exponent}.png'
        
        plt.savefig(img_path)
        print(f"曲线图已保存到: {img_path}")
    except Exception as e:
        print(f"绘制曲线时出错: {str(e)}")
        print("继续执行，跳过绘图步骤")

def main():
    """
    主函数，处理命令行参数
    """
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description='生成幂函数曲线点并导出到CSV文件')
    
    # 添加参数
    parser.add_argument('--exponent', type=float, default=0.9, 
                       help='幂函数的指数，默认为0.9')
    parser.add_argument('--output', type=str, default='power_curve.csv',
                       help='输出CSV文件路径，默认为power_curve.csv')
    parser.add_argument('--num_points', type=int, default=32,
                       help='生成的点数，默认为32')
    parser.add_argument('--x_max', type=int, default=1023,
                       help='x的最大值，默认为1023')
    parser.add_argument('--plot', action='store_true',
                       help='是否绘制曲线图（需要matplotlib）')
    
    # 解析参数
    global args
    args = parser.parse_args()
    
    # 验证参数
    if args.num_points < 2:
        print("错误: 点数必须大于等于2")
        return 1
    
    if args.x_max <= 0:
        print("错误: x最大值必须大于0")
        return 1
    
    # 生成曲线点
    print(f"正在生成y = x^{args.exponent}的曲线点...")
    points = generate_power_curve(
        exponent=args.exponent, 
        num_points=args.num_points,
        x_max=args.x_max
    )
    
    # 显示部分点数据
    print("前5个点数据:")
    for i, (x, y) in enumerate(points[:5]):
        print(f"  ({x}, {y})")
    
    if len(points) > 5:
        print("...")
        print("最后5个点数据:")
        for i, (x, y) in enumerate(points[-5:]):
            print(f"  ({x}, {y})")
    
    # 导出到CSV
    success = export_to_csv(points, args.output)
    
    # 绘制曲线（如果需要）
    if args.plot and success:
        plot_curve(points, args.exponent)
    
    return 0 if success else 1

if __name__ == '__main__':
    sys.exit(main())