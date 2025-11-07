# -*- coding: utf-8 -*-

import argparse
import random
from PIL import Image
import os

def bmp_to_txt(input_file, output_file, add_alpha=False):
    # 检查输入文件是否存在
    if not os.path.exists(input_file):
        print(f"错误: 输入文件 '{input_file}' 不存在")
        return

    # 打开BMP图像
    try:
        img = Image.open(input_file)
        # 确保图像是RGB模式
        if img.mode != 'RGB':
            img = img.convert('RGB')
    except Exception as e:
        print(f"打开图像时出错: {e}")
        return

    # 获取图像尺寸
    width, height = img.size
    pixels = img.load()

    # 准备写入TXT文件
    try:
        with open(output_file, 'w') as f:

            # 遍历每个像素
            for y in range(height):
                for x in range(width):
                    r, g, b = pixels[x, y]

                    if add_alpha:
                        # 生成随机alpha值(0-255)
                        a = random.randint(0, 255)
                        # alpha在r前面，格式为ARGB
                        hex_value = f"{a:02X}{r:02X}{g:02X}{b:02X}"
                    else:
                        # 没有alpha，格式为RGB (r在高位，b在低位)
                        hex_value = f"{r:02X}{g:02X}{b:02X}"

                    # 写入16进制值
                    f.write(hex_value)
                    f.write("\n")

        print(f"成功: 图像已转换并保存到 '{output_file}'")
    except Exception as e:
        print(f"写入文件时出错: {e}")

def bmp_folder_to_txt(input_folder, output_folder, add_alpha=False):
    # 检查输入文件夹是否存在
    if not os.path.exists(input_folder):
        print(f"错误: 输入文件夹 '{input_folder}' 不存在")
        return
    
    # 创建输出文件夹（如果不存在）
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # 获取所有BMP和PNG文件
    image_files = [f for f in os.listdir(input_folder) if f.lower().endswith(('.bmp', '.png'))]
    
    if not image_files:
        print(f"警告: 在文件夹 '{input_folder}' 中没有找到BMP或PNG文件")
        return
    
    # 处理每个图像文件
    for image_file in image_files:
        input_path = os.path.join(input_folder, image_file)
        # 打开图像以获取尺寸
        try:
            img = Image.open(input_path)
            img_width, img_height = img.size
        except Exception as e:
            print(f"获取图像尺寸时出错: {e}")
            continue
        
        # 生成输出文件名（格式: filename_height_width.txt）
        base_name = os.path.splitext(image_file)[0]
        txt_file = f"{base_name}_{img_height}_{img_width}.txt"
        output_path = os.path.join(output_folder, txt_file)
        
        print(f"正在处理: {image_file}")
        bmp_to_txt(input_path, output_path, add_alpha)
    
    print(f"成功: 文件夹 '{input_folder}' 中的所有图像已转换并保存到 '{output_folder}'")

if __name__ == "__main__":
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='将BMP图像转换为TXT文件')
    parser.add_argument('input', help='输入的BMP文件名或文件夹名')
    parser.add_argument('output', help='输出的TXT文件名或文件夹名')
    parser.add_argument('--add-alpha', action='store_true', help='添加随机alpha通道值')

    args = parser.parse_args()

    # 检查输入是文件还是文件夹
    if os.path.isfile(args.input):
        # 输入是文件，生成带尺寸的输出文件名
        try:
            img = Image.open(args.input)
            img_width, img_height = img.size
            base_name = os.path.splitext(os.path.basename(args.input))[0]
            output_file = f"{base_name}_{img_height}_{img_width}.txt"
            # 如果输出是文件夹，则将文件保存在该文件夹中
            if os.path.isdir(args.output):
                output_file = os.path.join(args.output, output_file)
            else:
                # 如果输出不是文件夹，则使用指定的文件名
                output_file = args.output
        except Exception as e:
            print(f"获取图像尺寸时出错: {e}")
            output_file = args.output
        
        # 调用单文件处理函数
        bmp_to_txt(args.input, output_file, args.add_alpha)
    elif os.path.isdir(args.input):
        # 输入是文件夹，调用文件夹处理函数
        bmp_folder_to_txt(args.input, args.output, args.add_alpha)
    else:
        print(f"错误: 输入 '{args.input}' 既不是文件也不是文件夹")