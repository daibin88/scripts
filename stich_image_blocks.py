# -*- coding: utf-8 -*-

import argparse
import os
from PIL import Image
import sys


def validate_parameters(block_count, block_size, output_size):
    """
    验证输入参数是否合理
    
    参数:
        block_count: 图像块的数量
        block_size: 图像块的大小 (width, height)
        output_size: 输出图像的大小 (width, height)
        
    返回:
        bool: 参数是否合理
    """
    block_width, block_height = block_size
    output_width, output_height = output_size
    
    # 计算需要的图像块数量
    required_blocks = (output_width // block_width) * (output_height // block_height)
    
    # 检查图像块数量是否足够
    if block_count < required_blocks:
        print(f"错误: 提供的图像块数量 ({block_count}) 不足，需要 {required_blocks} 个图像块")
        return False
    
    # 检查输出图像尺寸是否能被图像块尺寸整除
    if output_width % block_width != 0 or output_height % block_height != 0:
        print(f"错误: 输出图像尺寸 ({output_width}x{output_height}) 必须能被图像块尺寸 ({block_width}x{block_height}) 整除")
        return False
    
    return True


def stitch_image_blocks(input_dir, block_count, block_size, output_size, output_file):
    """
    将图像块拼接成大图像
    
    参数:
        input_dir: 包含图像块的输入目录
        block_count: 图像块的数量
        block_size: 图像块的大小 (width, height)
        output_size: 输出图像的大小 (width, height)
        output_file: 输出图像的路径
    """
    block_width, block_height = block_size
    output_width, output_height = output_size
    
    # 验证参数
    if not validate_parameters(block_count, block_size, output_size):
        return False
    
    # 创建输出图像
    output_image = Image.new('RGB', (output_width, output_height))
    
    # 计算每行每列有多少个图像块
    blocks_per_row = output_width // block_width
    blocks_per_col = output_height // block_height
    
    # 需要的图像块总数
    required_blocks = blocks_per_row * blocks_per_col
    
    # 遍历并拼接图像块
    for i in range(required_blocks):
        # 计算当前图像块的行列索引
        row_idx = i // blocks_per_row
        col_idx = i % blocks_per_row
        
        # 图像块ID
        block_id = i
        
        # 构建图像块的文件名
        # 尝试不同的可能的文件扩展名
        extensions = ['.bmp']
        block_file = None
        
        for ext in extensions:
            file_path = os.path.join(input_dir, f'{block_id}{ext}')
            if os.path.exists(file_path):
                block_file = file_path
                break
        
        if block_file is None:
            print(f"错误: 找不到图像块 {block_id}")
            return False
        
        # 打开图像块
        try:
            block_image = Image.open(block_file)
            
            # 检查图像块的大小是否符合要求
            if block_image.size != (block_width, block_height):
                print(f"警告: 图像块 {block_id} 的大小 ({block_image.size[0]}x{block_image.size[1]}) 不符合要求的 {block_width}x{block_height}")
                # 调整图像大小到指定尺寸
                block_image = block_image.resize((block_width, block_height))
                print(f"已自动调整图像块 {block_id} 的大小到 {block_width}x{block_height}")
            
            # 确保图像是RGB模式
            if block_image.mode != 'RGB':
                block_image = block_image.convert('RGB')
            
            # 计算图像块在输出图像中的位置
            x_offset = col_idx * block_width
            y_offset = row_idx * block_height
            
            # 将图像块粘贴到输出图像中
            output_image.paste(block_image, (x_offset, y_offset))
            
        except Exception as e:
            print(f"处理图像块 {block_id} 时出错: {e}")
            return False
    
    # 保存输出图像
    try:
        output_image.save(output_file)
        print(f"成功: 图像已拼接并保存到 '{output_file}'")
        return True
    except Exception as e:
        print(f"保存输出图像时出错: {e}")
        return False


def main():
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='将多个4x4图像块拼接成一个大图像')
    parser.add_argument('input_dir', help='包含图像块的输入目录')
    parser.add_argument('--block-count', type=int, default=12, help='4x4图像块的数量')
    parser.add_argument('--block-width', type=int, default=4, help='每个图像块的宽度 (默认: 4)')
    parser.add_argument('--block-height', type=int, default=4, help='每个图像块的高度 (默认: 4)')
    parser.add_argument('--output-width', type=int, default=16, help='输出图像的宽度 (默认: 4)')
    parser.add_argument('--output-height', type=int, default=12, help='输出图像的高度 (默认: 4)')
    parser.add_argument('--output', default='stitched_image.bmp', help='输出图像的文件名 (默认: stitched_image.bmp)')

    args = parser.parse_args()
    
    # 检查输入目录是否存在
    if not os.path.isdir(args.input_dir):
        print(f"错误: 输入目录 '{args.input_dir}' 不存在")
        parser.print_help()
        sys.exit(1)
    
    # 设置图像块大小和输出图像大小
    block_size = (args.block_width, args.block_height)
    output_size = (args.output_width, args.output_height)
    
    # 拼接图像块
    success = stitch_image_blocks(args.input_dir, args.block_count, block_size, output_size, args.output)
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()