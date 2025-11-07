# -*- coding: utf-8 -*-
"""
图像垂直拆分与整合工具
功能:
1. 将一幅BMP图像在垂直方向上拆分成多个高度为4的子图像
2. 将多个高度为4的子图像整合成一幅完整的图像
用法:
  拆分模式: python split_image_vertical.py split 输入图像.bmp 输出文件夹路径
  整合模式: python split_image_vertical.py stitch 输入文件夹路径 输出图像.bmp
要求:
  拆分模式: 输入图像的垂直长度必须为4的倍数
  整合模式: 输入文件夹中的子图像必须为BMP格式且高度为4
"""

import os
import sys
import argparse
from PIL import Image


def split_image_vertically(input_image_path, output_folder):
    """
    将BMP图像在垂直方向上拆分成多个高度为4的子图像，并保存到指定文件夹
    
    参数:
        input_image_path: 输入BMP图像的路径
        output_folder: 输出文件夹路径
        
    返回:
        bool: 处理成功返回True，失败返回False
    """
    # 检查输入文件是否存在
    if not os.path.exists(input_image_path):
        print(f"错误: 输入文件不存在: {input_image_path}")
        return False
    
    # 创建输出文件夹（如果不存在）
    if not os.path.exists(output_folder):
        try:
            os.makedirs(output_folder, exist_ok=True)
            print(f"已创建输出文件夹: {output_folder}")
        except Exception as e:
            print(f"创建输出文件夹时出错: {str(e)}")
            return False
    
    try:
        # 打开图像
        img = Image.open(input_image_path)
        
        # 获取图像宽度和高度
        width, height = img.size
        
        # 检查图像高度是否为4的倍数
        if height % 4 != 0:
            print(f"错误: 输入图像的高度({height})不是4的倍数")
            return False
        
        # 计算可以拆分的子图像数量
        num_splits = height // 4
        print(f"图像尺寸: {width}x{height}")
        print(f"将拆分为 {num_splits} 个高度为4的子图像")
        
        # 拆分图像并保存
        for i in range(num_splits):
            # 计算当前子图像的垂直起始和结束位置
            start_y = i * 4
            end_y = start_y + 4
            
            # 定义裁剪区域 (左, 上, 右, 下)
            crop_box = (0, start_y, width, end_y)
            
            # 裁剪图像
            split_img = img.crop(crop_box)
            
            # 生成输出文件名和路径
            output_filename = f"{i}.bmp"
            output_path = os.path.join(output_folder, output_filename)
            
            # 保存子图像
            split_img.save(output_path, 'BMP')
            print(f"已保存子图像 {i}: {output_path}")
        
        print(f"图像垂直拆分完成！共生成 {num_splits} 个子图像")
        return True
    
    except Exception as e:
        print(f"错误: 处理图像时发生异常: {str(e)}")
        return False


def stitch_images_vertically(input_folder, output_image_path):
    """
    将多个高度为4的子图像在垂直方向上整合成一幅完整的图像
    
    参数:
        input_folder: 包含子图像的输入文件夹路径
        output_image_path: 输出完整图像的路径
        
    返回:
        bool: 处理成功返回True，失败返回False
    """
    # 检查输入文件夹是否存在
    if not os.path.exists(input_folder):
        print(f"错误: 输入文件夹不存在: {input_folder}")
        return False
    
    # 创建输出文件的目录（如果不存在）
    output_dir = os.path.dirname(output_image_path)
    if output_dir and not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir, exist_ok=True)
            print(f"已创建输出文件夹: {output_dir}")
        except Exception as e:
            print(f"创建输出文件夹时出错: {str(e)}")
            return False
    
    try:
        # 收集所有子图像文件（按数字顺序）
        sub_images = []
        i = 0
        while True:
            img_path = os.path.join(input_folder, f"{i}.bmp")
            if not os.path.exists(img_path):
                break
            
            try:
                img = Image.open(img_path)
                width, height = img.size
                
                # 检查图像高度是否为4
                if height != 4:
                    print(f"警告: 图像 {i}.bmp 的高度({height})不是4，将跳过此图像")
                    i += 1
                    continue
                
                # 确保所有图像宽度一致
                if sub_images and width != sub_images[0].size[0]:
                    print(f"警告: 图像 {i}.bmp 的宽度({width})与第一个图像不一致，将跳过此图像")
                    i += 1
                    continue
                
                sub_images.append(img)
                print(f"已加载子图像 {i}: {img_path}")
            except Exception as e:
                print(f"加载子图像 {i}.bmp 时出错: {str(e)}")
            
            i += 1
        
        # 检查是否有有效的子图像
        if not sub_images:
            print("错误: 没有找到有效的子图像")
            return False
        
        # 计算完整图像的尺寸
        width = sub_images[0].size[0]
        total_height = len(sub_images) * 4
        print(f"将整合 {len(sub_images)} 个子图像为 {width}x{total_height} 的完整图像")
        
        # 创建新的空白图像
        result_img = Image.new('RGB', (width, total_height))
        
        # 将子图像粘贴到结果图像中
        for i, sub_img in enumerate(sub_images):
            # 计算粘贴位置
            paste_y = i * 4
            result_img.paste(sub_img, (0, paste_y))
            print(f"已粘贴子图像 {i}")
        
        # 保存结果图像
        result_img.save(output_image_path, 'BMP')
        print(f"图像整合完成！已保存完整图像: {output_image_path}")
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
    parser = argparse.ArgumentParser(description='图像垂直拆分与整合工具')
    
    # 添加子命令
    subparsers = parser.add_subparsers(dest='mode', help='操作模式: split(拆分图像) 或 stitch(整合图像)')
    
    # 拆分模式的参数
    split_parser = subparsers.add_parser('split', help='将BMP图像拆分为多个高度为4的子图像')
    split_parser.add_argument('input_image', help='输入BMP图像的路径')
    split_parser.add_argument('output_folder', help='保存拆分后子图像的输出文件夹路径')
    
    # 整合模式的参数
    stitch_parser = subparsers.add_parser('stitch', help='将多个高度为4的子图像整合成一幅完整的图像')
    stitch_parser.add_argument('input_folder', help='包含子图像的输入文件夹路径')
    stitch_parser.add_argument('output_image', help='输出完整图像的路径')
    
    args = parser.parse_args()
    
    # 根据操作模式执行相应的功能
    if args.mode == 'split':
        success = split_image_vertically(args.input_image, args.output_folder)
    elif args.mode == 'stitch':
        success = stitch_images_vertically(args.input_folder, args.output_image)
    else:
        print("错误: 请指定操作模式: split 或 stitch")
        parser.print_help()
        sys.exit(1)
    
    if not success:
        sys.exit(1)


if __name__ == '__main__':
    main()