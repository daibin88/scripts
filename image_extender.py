# -*- coding: utf-8 -*-
"""
图像扩展工具：将1080*2400的JPG图像在垂直方向底部添加60行白色像素，调整为1080*2460尺寸并保存为BMP格式
用法: python image_extender.py 输入文件夹 输出文件夹
"""

# 兼容Python 2和Python 3
from __future__ import print_function
import os
import sys
import argparse
try:
    from PIL import Image
except ImportError:
    print("错误: 未安装PIL/Pillow库，请先安装: pip install pillow")
    sys.exit(1)


def extend_image(input_path, output_path):
    """
    扩展单个图像，在垂直方向底部添加60行白色像素
    
    参数:
        input_path: 输入图像路径
        output_path: 输出图像路径
    """
    try:
        # 打开图像
        with Image.open(input_path) as img:
            # 检查图像尺寸
            if img.size != (1080, 2400):
                print("警告: 图像 {} 尺寸为{}，不是期望的1080*2400".format(
                    os.path.basename(input_path), img.size))
            
            # 转换为RGB模式（如果需要）
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # 创建新的图像(1080, 2460)并填充白色
            new_img = Image.new('RGB', (1080, 2400), (255, 255, 255))
            
            # 将原图像粘贴到新图像的顶部
            new_img.paste(img, (0, 0))
            
            # 保存为BMP格式
            new_img.save(output_path, 'BMP')
            
        return True
    except Exception as e:
        print("错误: 处理图像 {} 时发生异常: {}".format(os.path.basename(input_path), str(e)))
        return False


def extend_images_in_folder(input_folder, output_folder):
    """
    批量处理文件夹中的所有JPG图像
    
    参数:
        input_folder: 输入文件夹路径
        output_folder: 输出文件夹路径
    """
    # 确保输出文件夹存在
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # 获取输入文件夹中的所有JPG文件
    jpg_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.jpg')]
    
    if not jpg_files:
        print("警告: 未在输入文件夹中找到JPG文件")
        return
    
    print("发现 {} 个JPG文件待处理...".format(len(jpg_files)))
    
    success_count = 0
    for i, filename in enumerate(jpg_files):
        input_path = os.path.join(input_folder, filename)
        # 输出文件名使用数字编号
        output_filename = "{:04d}.bmp".format(i + 1)
        output_path = os.path.join(output_folder, output_filename)
        
        print("正在处理 ({}/{}): {}".format(i + 1, len(jpg_files), filename))
        
        if extend_image(input_path, output_path):
            success_count += 1
    
    print("\n处理完成! 成功处理 {} 个图像，结果已保存到: {}".format(success_count, output_folder))


def main():
    # Python 2编码设置
    if sys.version_info[0] == 2:
        reload(sys)
        sys.setdefaultencoding('utf-8')
    
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='图像扩展工具：将1080*2400的JPG图像扩展为1080*2460并保存为BMP')
    parser.add_argument('input_folder', help='输入文件夹路径')
    parser.add_argument('output_folder', help='输出文件夹路径')
    
    args = parser.parse_args()
    
    # 检查输入文件夹是否存在
    if not os.path.exists(args.input_folder):
        print("错误: 输入文件夹不存在: {}".format(args.input_folder))
        sys.exit(1)
    
    # 执行批量处理
    extend_images_in_folder(args.input_folder, args.output_folder)


if __name__ == '__main__':
    main()