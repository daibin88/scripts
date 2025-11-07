import cv2
import numpy as np
import os
import argparse
from glob import glob


def resize_and_pad_image(image_path, output_size=380, pad_color=(0, 0, 0)):
    """
    将图像调整为指定大小，不足部分用指定颜色填充
    
    :param image_path: 输入图像路径
    :param output_size: 输出图像大小（边长）
    :param pad_color: 填充颜色，格式为RGB元组
    :return: 处理后的图像
    """
    # 读取图像
    img = cv2.imread(image_path)
    if img is None:
        print(f"无法读取图像: {image_path}")
        return None
    
    # 获取原始图像尺寸
    h, w = img.shape[:2]
    
    # 计算缩放比例
    scale = min(output_size / w, output_size / h)
    new_w = int(w * scale)
    new_h = int(h * scale)
    
    # 调整图像大小
    resized_img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
    
    # 创建目标图像（黑色背景）
    padded_img = np.full((output_size, output_size, 3), pad_color, dtype=np.uint8)
    
    # 计算放置位置（居中）
    x_offset = (output_size - new_w) // 2
    y_offset = (output_size - new_h) // 2
    
    # 将调整大小后的图像放置在目标图像的中心
    padded_img[y_offset:y_offset + new_h, x_offset:x_offset + new_w] = resized_img
    
    return padded_img

def process_folder(input_folder, output_folder, output_size=380, pad_color=(0, 0, 0)):
    """
    处理文件夹中的所有图像
    
    :param input_folder: 输入文件夹路径
    :param output_folder: 输出文件夹路径
    :param output_size: 输出图像大小
    :param pad_color: 填充颜色，格式为RGB元组
    """
    # 确保输出文件夹存在
    os.makedirs(output_folder, exist_ok=True)
    
    # 获取文件夹中的所有图像文件
    image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.gif', '*.tiff']
    image_paths = []
    
    for ext in image_extensions:
        image_paths.extend(glob(os.path.join(input_folder, '**', ext), recursive=True))
    
    if not image_paths:
        print(f"在{input_folder}中未找到图像文件")
        return
    
    total_images = len(image_paths)
    print(f"找到{total_images}个图像文件，开始处理...")
    
    # 初始化计数器，用于生成数字文件名
    file_counter = 1
    
    # 处理每个图像
    for i, image_path in enumerate(image_paths):
        # 获取相对路径，保持目录结构
        rel_path = os.path.relpath(os.path.dirname(image_path), input_folder)
        output_subfolder = os.path.join(output_folder, rel_path)
        os.makedirs(output_subfolder, exist_ok=True)
        
        # 处理图像
        processed_img = resize_and_pad_image(image_path, output_size, pad_color)
        
        if processed_img is not None:
            # 保存处理后的图像为BMP格式，使用四位数格式的数字文件名
            numeric_name = f"{file_counter:04d}.bmp"
            output_path = os.path.join(output_subfolder, numeric_name)
            cv2.imwrite(output_path, processed_img)
            print(f"已处理 {i+1}/{total_images}: {image_path} -> {output_path}")
            file_counter += 1
    
    print(f"所有图像处理完成！结果保存在: {output_folder}")


def main():
    """
    主函数，处理命令行参数并开始处理图像
    """
    parser = argparse.ArgumentParser(description='将图像调整为指定大小，不足部分用指定颜色背景填充')
    parser.add_argument('input_folder', help='输入文件夹路径')
    parser.add_argument('-o', '--output_folder', help='输出文件夹路径，默认为input_folder_resized')
    parser.add_argument('-s', '--size', type=int, default=380, help='输出图像大小，默认为380')
    parser.add_argument('-c', '--color', default='0,0,0', help='填充背景颜色，格式为R,G,B，默认为0,0,0（黑色）')
    
    args = parser.parse_args()
    
    # 解析颜色参数
    try:
        # 将逗号分隔的字符串转换为RGB元组
        color_values = list(map(int, args.color.split(',')))
        if len(color_values) != 3:
            raise ValueError("颜色参数格式错误")
        # 确保颜色值在0-255范围内
        for value in color_values:
            if value < 0 or value > 255:
                raise ValueError("颜色值必须在0-255范围内")
        pad_color = tuple(color_values)
    except ValueError as e:
        print(f"错误: {e}")
        print("使用默认颜色值(0,0,0)")
        pad_color = (0, 0, 0)
    
    # 如果未指定输出文件夹，则使用默认名称
    if not args.output_folder:
        args.output_folder = f"{args.input_folder}_resized"
    
    # 确保输入文件夹存在
    if not os.path.isdir(args.input_folder):
        print(f"错误: 输入文件夹{args.input_folder}不存在")
        return
    
    # 开始处理图像
    process_folder(args.input_folder, args.output_folder, args.size, pad_color)


if __name__ == "__main__":
    main()