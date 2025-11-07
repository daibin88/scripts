# -*- coding: utf-8 -*-

import argparse
import random
from PIL import Image
import os


def convert_rgb_to_10bit(rgb):
    """
    将8位RGB值转换为10位，高2位添加0-2的随机值
    
    参数:
        rgb: 包含R, G, B值的元组，取值范围为0-255
        
    返回:
        包含10位R, G, B值的元组
    """
    r, g, b = rgb
    
    # 为每个分量生成0-2的随机高位值
    r_high = random.randint(0, 2)
    g_high = random.randint(0, 2)
    b_high = random.randint(0, 2)
    
    # 构建10位值：高2位是随机值，低8位是原始值
    r_10bit = (r_high << 8) | r
    g_10bit = (g_high << 8) | g
    b_10bit = (b_high << 8) | b
    
    return (r_10bit, g_10bit, b_10bit)


def bmp_to_txt(input_file, output_file, rgb_order='RGB'):
    """
    将BMP图像转换为TXT文件
    
    参数:
        input_file: 输入的BMP文件路径
        output_file: 输出的TXT文件路径
        rgb_order: RGB分量的排列顺序，可选'RGB'或'BGR'
                  'RGB'表示R在低位，G在中间，B在高位
                  'BGR'表示B在低位，G在中间，R在高位
    """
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
                    
                    # 转换为10位值
                    r_10bit, g_10bit, b_10bit = convert_rgb_to_10bit((r, g, b))
                    
                    # 根据rgb_order参数决定分量排列顺序
                    if rgb_order.upper() == 'RGB':
                        # R在低位，G在中间，B在高位
                        # 30位值: B(10位) | G(10位) | R(10位)
                        combined_value = (b_10bit << 20) | (g_10bit << 10) | r_10bit
                    elif rgb_order.upper() == 'BGR':
                        # B在低位，G在中间，R在高位
                        # 30位值: R(10位) | G(10位) | B(10位)
                        combined_value = (r_10bit << 20) | (g_10bit << 10) | b_10bit
                    else:
                        print(f"错误: 不支持的RGB顺序 '{rgb_order}'，请使用'RGB'或'BGR'")
                        return
                    
                    # 以十六进制格式写入，需要8位十六进制字符（32位）
                    # 前2位是填充，后6位是实际的30位值
                    f.write(f"{combined_value:08X}\n")

        print(f"成功: 图像已转换并保存到 '{output_file}'")
    except Exception as e:
        print(f"写入文件时出错: {e}")


def bmp_folder_to_txt(input_folder, output_folder, rgb_order='RGB'):
    """
    批量处理文件夹中的BMP文件
    
    参数:
        input_folder: 输入的文件夹路径
        output_folder: 输出的文件夹路径
        rgb_order: RGB分量的排列顺序，可选'RGB'或'BGR'
    """
    # 检查输入文件夹是否存在
    if not os.path.exists(input_folder):
        print(f"错误: 输入文件夹 '{input_folder}' 不存在")
        return
    
    # 创建输出文件夹（如果不存在）
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # 获取所有BMP文件
    image_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.bmp')]
    
    if not image_files:
        print(f"警告: 在文件夹 '{input_folder}' 中没有找到BMP文件")
        return
    
    # 处理每个图像文件
    for image_file in image_files:
        input_path = os.path.join(input_folder, image_file)
        
        # 生成输出文件名（与BMP文件名相同，只是扩展名改为txt）
        base_name = os.path.splitext(image_file)[0]
        txt_file = f"{base_name}.txt"
        output_path = os.path.join(output_folder, txt_file)
        
        print(f"正在处理: {image_file}")
        bmp_to_txt(input_path, output_path, rgb_order)
    
    print(f"成功: 文件夹 '{input_folder}' 中的所有BMP文件已转换并保存到 '{output_folder}'")


if __name__ == "__main__":
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='将BMP图像转换为TXT文件（支持RGB分量顺序配置和10bit处理）')
    parser.add_argument('input', help='输入的BMP文件名或文件夹名')
    parser.add_argument('--output', help='输出的TXT文件名或文件夹名，如果不指定，则默认为与输入文件同名的txt文件')
    parser.add_argument('--order', choices=['RGB', 'BGR'], default='RGB',
                        help='RGB分量的排列顺序: RGB表示R在低位，B在高位；BGR表示B在低位，R在高位（默认: RGB）')

    args = parser.parse_args()

    # 检查输入是文件还是文件夹
    if os.path.isfile(args.input):
        # 输入是文件
        base_name = os.path.splitext(os.path.basename(args.input))[0]
        
        # 确定输出文件名
        if args.output:
            # 如果指定了输出文件名
            output_file = args.output
        else:
            # 如果未指定输出文件名，则默认为与输入文件同名的txt文件
            # 保持与输入文件在同一目录下
            input_dir = os.path.dirname(args.input)
            if input_dir:
                output_file = os.path.join(input_dir, f"{base_name}.txt")
            else:
                output_file = f"{base_name}.txt"
        
        # 调用单文件处理函数
        bmp_to_txt(args.input, output_file, args.order)
    elif os.path.isdir(args.input):
        # 输入是文件夹
        if not args.output:
            print("错误: 处理文件夹时必须指定输出文件夹")
            parser.print_help()
        else:
            bmp_folder_to_txt(args.input, args.output, args.order)
    else:
        print(f"错误: 输入 '{args.input}' 既不是文件也不是文件夹")