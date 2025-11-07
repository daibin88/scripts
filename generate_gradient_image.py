"""
生成水平方向B通道渐变图像工具
功能: 创建1920*1080分辨率的图像，水平方向B值从0-255再从255-0均匀排列，R和G值均为0
用法: python generate_gradient_image.py 输出图像文件名.bmp
"""

import sys
import argparse
from PIL import Image
import numpy as np


def generate_gradient_image(output_file):
    """
    生成1920*1080分辨率的图像，其中水平方向B值从0-255再从255-0均匀排列，R和G值均为0
    
    参数:
        output_file: 输出图像的文件路径
        
    返回:
        bool: 处理成功返回True，失败返回False
    """
    try:
        # 定义图像尺寸
        width = 1920
        height = 1080
        
        # 创建一个高度为1的渐变行，然后垂直复制到整个图像
        gradient_row = np.zeros((1, width, 3), dtype=np.uint8)
        
        # 计算B通道的值：前960像素从0到255，后960像素从255到0
        # 确保总共有1920像素
        half_width = width // 2
        
        # 前半部分：0到255
        for x in range(half_width):
            # 线性映射x值到0-255
            b_value = int(255 * x / (half_width - 1)) if half_width > 1 else 0
            gradient_row[0, x, 2] = b_value  # B通道
            # R和G通道保持为0
        
        # 后半部分：255到0
        for x in range(half_width, width):
            # 线性映射x值到255-0
            normalized_x = x - half_width
            b_value = int(255 - 255 * normalized_x / (width - half_width - 1)) if width - half_width > 1 else 255
            gradient_row[0, x, 2] = b_value  # B通道
            # R和G通道保持为0
        
        # 垂直复制渐变行到整个图像高度
        gradient_image = np.repeat(gradient_row, height, axis=0)
        
        # 转换为PIL图像
        img = Image.fromarray(gradient_image)
        
        # 保存图像
        img.save(output_file, 'BMP')
        print(f"成功生成图像: {output_file}")
        print(f"图像尺寸: {width}x{height}")
        print("图像特点: 水平方向B值从0-255再从255-0均匀排列，R=0，G=0，垂直方向像素值相同")
        return True
    
    except Exception as e:
        print(f"错误: 生成图像时发生异常: {str(e)}")
        return False


def main():
    # Python 2编码设置
    if sys.version_info[0] == 2:
        reload(sys)
        sys.setdefaultencoding('utf-8')
    
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='生成水平方向B通道渐变图像')
    parser.add_argument('output_file', help='输出图像的文件路径（建议使用.bmp扩展名）')
    
    args = parser.parse_args()
    
    # 执行图像生成
    success = generate_gradient_image(args.output_file)
    if not success:
        sys.exit(1)


if __name__ == '__main__':
    main()