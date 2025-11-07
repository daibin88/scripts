#!/usr/bin/env python
# -*- coding: utf-8 -*-

import argparse
import os
import csv
import numpy as np
from PIL import Image
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
import warnings
warnings.filterwarnings("ignore")


def calculate_psnr_ssim(img1_path, img2_path, multichannel=False):
    """
    使用scipy/skimage库计算两个图像之间的PSNR和SSIM
    
    :param img1_path: 第一幅图像的路径
    :param img2_path: 第二幅图像的路径
    :param multichannel: 是否处理多通道图像（彩色图像）
    :return: PSNR和SSIM值
    """
    # 打开图像
    img1 = Image.open(img1_path)
    img2 = Image.open(img2_path)
    
    # 确保图像尺寸相同
    if img1.size != img2.size:
        # 调整图像尺寸以匹配
        img2 = img2.resize(img1.size)
        print(f"警告: 图像尺寸不匹配，已调整{os.path.basename(img2_path)}的尺寸")
    
    # 转换为numpy数组
    img1_array = np.array(img1)
    img2_array = np.array(img2)
    
    # 确保图像数据类型一致
    if img1_array.dtype != img2_array.dtype:
        # 转换为float64以避免精度问题
        img1_array = img1_array.astype(np.float64)
        img2_array = img2_array.astype(np.float64)
    
    # 判断是否为彩色图像
    is_color = len(img1_array.shape) == 3 and img1_array.shape[2] in (3, 4)  # RGB或RGBA
    
    # 计算PSNR
    # 对于彩色图像，使用multichannel=True
    if is_color and multichannel:
        # 对于彩色图像，skimage的psnr函数会自动处理多通道
        psnr_value = psnr(img1_array, img2_array, data_range=img1_array.max() - img1_array.min())
    else:
        # 如果是彩色图像但multichannel=False，或者是灰度图像，转换为灰度
        if is_color:
            # 转换为灰度
            img1_gray = np.mean(img1_array, axis=2).astype(np.float64)
            img2_gray = np.mean(img2_array, axis=2).astype(np.float64)
        else:
            img1_gray = img1_array
            img2_gray = img2_array
        
        psnr_value = psnr(img1_gray, img2_gray, data_range=img1_gray.max() - img1_gray.min())
    
    # 计算SSIM
    if is_color and multichannel:
        # 对于彩色图像，使用multichannel=True
        ssim_value = ssim(img1_array, img2_array, data_range=img1_array.max() - img1_array.min(), multichannel=True)
    else:
        # 如果是彩色图像但multichannel=False，或者是灰度图像，转换为灰度
        if is_color:
            img1_gray = np.mean(img1_array, axis=2).astype(np.float64)
            img2_gray = np.mean(img2_array, axis=2).astype(np.float64)
        else:
            img1_gray = img1_array
            img2_gray = img2_array
        
        ssim_value = ssim(img1_gray, img2_gray, data_range=img1_gray.max() - img1_gray.min())
    
    return psnr_value, ssim_value


def find_matching_image(source_name, target_folder):
    """
    根据源图像名称在目标文件夹中查找匹配的图像
    
    :param source_name: 源图像的名称
    :param target_folder: 要搜索匹配图像的文件夹
    :return: 匹配图像的路径，如果未找到则返回None
    """
    source_base = os.path.splitext(source_name)[0]
    
    for file in os.listdir(target_folder):
        if (file.lower().endswith(('.bmp', '.png', '.jpg', '.jpeg')) and \
            source_base in file):
            return os.path.join(target_folder, file)
    
    return None


def evaluate_images(source_folder, target_folder, output_csv, multichannel=False):
    """
    评估源文件夹中的图像与目标文件夹中的图像之间的PSNR和SSIM
    
    :param source_folder: 包含源图像的文件夹（bmp、png、jpg等）
    :param target_folder: 包含目标图像的文件夹
    :param output_csv: 输出CSV文件路径
    :param multichannel: 是否以多通道方式处理彩色图像
    """
    results = []
    psnr_values = []  # 存储有效PSNR值用于计算平均值
    ssim_values = []  # 存储有效SSIM值用于计算平均值
    
    # 获取源文件夹中所有支持的图像文件
    image_extensions = ['.bmp', '.png', '.jpg', '.jpeg', '.gif', '.tiff']
    source_images = [f for f in os.listdir(source_folder) 
                     if any(f.lower().endswith(ext) for ext in image_extensions)]
    
    if not source_images:
        print(f"在{source_folder}中未找到图像文件")
        return
    
    total_images = len(source_images)
    print(f"找到{total_images}个图像文件，开始处理...")
    
    for i, source_image in enumerate(source_images, 1):
        source_path = os.path.join(source_folder, source_image)
        
        # 在目标文件夹中查找匹配的图像
        target_path = find_matching_image(source_image, target_folder)
        
        if target_path:
            try:
                psnr_value, ssim_value = calculate_psnr_ssim(source_path, target_path, multichannel)
                results.append({
                    'filename': source_image,
                    'psnr': psnr_value,
                    'ssim': ssim_value
                })
                print(f"处理进度: {i}/{total_images} - {source_image} - PSNR: {psnr_value:.4f}, SSIM: {ssim_value:.4f}")
                
                # 只将有效的数值添加到计算平均值的列表中
                if isinstance(psnr_value, (int, float)) and not np.isinf(psnr_value):
                    psnr_values.append(psnr_value)
                if isinstance(ssim_value, (int, float)):
                    ssim_values.append(ssim_value)
            except Exception as e:
                print(f"处理{source_image}时出错: {e}")
                results.append({
                    'filename': source_image,
                    'psnr': 'Error',
                    'ssim': 'Error'
                })
        else:
            print(f"未找到{source_image}的匹配图像")
            results.append({
                'filename': source_image,
                'psnr': 'Not found',
                'ssim': 'Not found'
            })
    
    # 计算平均值
    avg_psnr = np.mean(psnr_values) if psnr_values else 'N/A'
    avg_ssim = np.mean(ssim_values) if ssim_values else 'N/A'
    
    # 将结果写入CSV文件
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['filename', 'psnr', 'ssim']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for result in results:
            # 格式化PSNR和SSIM值为4位小数
            formatted_result = {
                'filename': result['filename'],
                'psnr': f"{result['psnr']:.4f}" if isinstance(result['psnr'], (int, float)) else result['psnr'],
                'ssim': f"{result['ssim']:.4f}" if isinstance(result['ssim'], (int, float)) else result['ssim']
            }
            writer.writerow(formatted_result)
        
        # 在CSV文件末尾添加平均值行
        if avg_psnr != 'N/A':
            writer.writerow({
                'filename': 'Average',
                'psnr': f"{avg_psnr:.4f}",
                'ssim': f"{avg_ssim:.4f}"
            })
        else:
            writer.writerow({
                'filename': 'Average',
                'psnr': 'N/A',
                'ssim': 'N/A'
            })
    
    # 打印平均值
    if avg_psnr != 'N/A':
        print(f"\n平均PSNR: {avg_psnr:.4f}, 平均SSIM: {avg_ssim:.4f}")
    else:
        print("\n未找到有效图像来计算平均值")
    
    print(f"结果已写入{output_csv}")


def main():
    parser = argparse.ArgumentParser(description='使用scipy库评估两个文件夹中图像的PSNR和SSIM')
    parser.add_argument('source_folder', help='包含源图像的文件夹')
    parser.add_argument('target_folder', help='包含目标图像的文件夹')
    parser.add_argument('output_csv', help='输出CSV文件路径')
    parser.add_argument('-c', '--color', action='store_true', help='以多通道方式处理彩色图像')
    
    args = parser.parse_args()
    
    # 检查文件夹是否存在
    if not os.path.exists(args.source_folder):
        print(f"错误: 源文件夹'{args.source_folder}'不存在")
        return
    
    if not os.path.exists(args.target_folder):
        print(f"错误: 目标文件夹'{args.target_folder}'不存在")
        return
    
    # 评估图像
    evaluate_images(args.source_folder, args.target_folder, args.output_csv, multichannel=args.color)


if __name__ == '__main__':
    main()