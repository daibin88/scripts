# -*- coding: utf-8 -*-

import argparse
import os
from PIL import Image
import sys


def validate_parameters(image_width, image_height, start_x, start_y, crop_width, crop_height, block_size):
    """
    验证输入参数是否合理
    
    参数:
        image_width: 原始图像的宽度
        image_height: 原始图像的高度
        start_x: 截取起点的X坐标
        start_y: 截取起点的Y坐标
        crop_width: 截取的图像宽度
        crop_height: 截取的图像高度
        block_size: 图像块的大小 (width, height)
        
    返回:
        bool: 参数是否合理
    """
    block_width, block_height = block_size
    
    # 检查截取区域是否在原始图像范围内
    if start_x < 0 or start_y < 0 or \
       start_x + crop_width > image_width or start_y + crop_height > image_height:
        print(f"错误: 截取区域超出原始图像范围")
        print(f"原始图像尺寸: {image_width}x{image_height}")
        print(f"截取区域: 起点({start_x},{start_y})，尺寸({crop_width}x{crop_height})")
        return False
    
    # 检查截取的图像尺寸是否能被图像块尺寸整除
    if crop_width % block_width != 0 or crop_height % block_height != 0:
        print(f"错误: 截取的图像尺寸 ({crop_width}x{crop_height}) 必须能被图像块尺寸 ({block_width}x{block_height}) 整除")
        return False
    
    return True


def crop_and_split_image(input_image, output_cropped, output_dir, start_x, start_y, crop_width, crop_height, block_size):
    """
    从BMP图像截取子图像并拆分成4×4图像块
    
    参数:
        input_image: 输入的BMP图像路径
        output_cropped: 输出的截取图像路径
        output_dir: 输出图像块的目录
        start_x: 截取起点的X坐标
        start_y: 截取起点的Y坐标
        crop_width: 截取的图像宽度
        crop_height: 截取的图像高度
        block_size: 图像块的大小 (width, height)
    """
    block_width, block_height = block_size
    
    # 检查输入文件是否存在
    if not os.path.exists(input_image):
        print(f"错误: 输入图像文件 '{input_image}' 不存在")
        return False
    
    # 创建输出目录（如果不存在）
    if not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir)
            print(f"已创建输出目录: {output_dir}")
        except Exception as e:
            print(f"创建输出目录时出错: {e}")
            return False
    
    try:
        # 打开原始图像
        img = Image.open(input_image)
        
        # 获取原始图像尺寸
        image_width, image_height = img.size
        
        # 验证参数
        if not validate_parameters(image_width, image_height, start_x, start_y, crop_width, crop_height, block_size):
            return False
        
        # 定义截取区域
        crop_box = (start_x, start_y, start_x + crop_width, start_y + crop_height)
        
        # 截取子图像
        cropped_img = img.crop(crop_box)
        
        # 保存截取的子图像
        cropped_img.save(output_cropped)
        print(f"已保存截取的图像: {output_cropped}")
        
        # 计算每行每列有多少个图像块
        blocks_per_row = crop_width // block_width
        blocks_per_col = crop_height // block_height
        
        # 拆分并保存图像块
        block_id = 0
        
        for row in range(blocks_per_col):
            for col in range(blocks_per_row):
                # 计算图像块的位置
                block_x = col * block_width
                block_y = row * block_height
                
                # 定义图像块的截取区域
                block_box = (block_x, block_y, block_x + block_width, block_y + block_height)
                
                # 截取图像块
                block_img = cropped_img.crop(block_box)
                
                # 保存图像块
                block_file = os.path.join(output_dir, f'{block_id}.bmp')
                block_img.save(block_file)
                
                block_id += 1
        
        print(f"已成功拆分并保存 {block_id} 个图像块到 {output_dir}")
        return True
        
    except Exception as e:
        print(f"处理图像时出错: {e}")
        return False


def main():
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='从BMP图像截取子图像并拆分成4x4图像块')
    parser.add_argument('input_image', help='输入的BMP图像路径')
    parser.add_argument('--start-x', type=int, default=305, help='截取起点的X坐标 (默认: 4)')
    parser.add_argument('--start-y', type=int, default=348, help='截取起点的Y坐标 (默认: 4)')
    parser.add_argument('--crop-width', type=int, default=16, help='截取的图像宽度 (默认: 64)')
    parser.add_argument('--crop-height', type=int, default=12, help='截取的图像高度 (默认: 64)')
    parser.add_argument('--block-width', type=int, default=4, help='图像块的宽度 (默认: 4)')
    parser.add_argument('--block-height', type=int, default=4, help='图像块的高度 (默认: 4)')
    parser.add_argument('--output-cropped', default='cropped_image.bmp', help='输出的截取图像文件名 (默认: cropped_image.bmp)')
    parser.add_argument('--output-dir', default='image_blocks', help='输出图像块的目录名 (默认: image_blocks)')

    args = parser.parse_args()
    
    # 设置图像块大小
    block_size = (args.block_width, args.block_height)
    
    # 执行截取和拆分操作
    success = crop_and_split_image(
        args.input_image,
        args.output_cropped,
        args.output_dir,
        args.start_x,
        args.start_y,
        args.crop_width,
        args.crop_height,
        block_size
    )
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()