#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import os
import csv
from PIL import Image
import numpy as np
import warnings
warnings.filterwarnings("ignore")

def calculate_psnr(img1, img2, max_pixel=255.0, use_scipy_formula=False):
    """
    计算峰值信噪比 (PSNR) 
    
    :param img1: 第一幅图像的 numpy 数组
    :param img2: 第二幅图像的 numpy 数组
    :param max_pixel: 图像的最大像素值
    :param use_scipy_formula: 是否使用与scipy兼容的公式
    :return: PSNR 值
    """
    # 确保图像形状相同
    if img1.shape != img2.shape:
        raise ValueError(f"图像形状不匹配: {img1.shape} vs {img2.shape}")
        
    # 确保数据类型相同
    if img1.dtype != img2.dtype:
        # 转换为float64以避免精度问题
        img1 = img1.astype(np.float64)
        img2 = img2.astype(np.float64)
        
    # 计算均方误差(MSE)
    mse = np.mean((img1 - img2) ** 2)
    
    if mse == 0:
        return float('inf')  # 图像完全相同
    
    if use_scipy_formula:
        # 使用与scipy兼容的公式: 10 * log10((max_pixel^2) / MSE)
        psnr_value = 10 * np.log10((max_pixel ** 2) / mse)
    else:
        # 使用传统公式: 20 * log10(max_pixel / sqrt(MSE))
        psnr_value = 20 * np.log10(max_pixel / np.sqrt(mse))
    
    return psnr_value


def calculate_ssim(img1, img2, window_size=11, sigma=1.5, max_pixel=255.0):
    """
    计算结构相似性指数 (SSIM) 
    
    :param img1: 第一幅图像的 numpy 数组
    :param img2: 第二幅图像的 numpy 数组
    :param window_size: 高斯窗口大小
    :param sigma: 高斯核的标准差
    :param max_pixel: 图像的最大像素值
    :return: SSIM 值
    """
    # 确保图像尺寸足够大以应用窗口
    if min(img1.shape) < window_size:
        # 如果图像尺寸小于窗口大小，调整窗口大小
        window_size = min(img1.shape) // 2 * 2 + 1  # 确保窗口大小为奇数
        print(f"Warning: Image size smaller than window size. Adjusted window size to {window_size}")
    
    # 计算高斯窗口
    gaussian_window = np.zeros((window_size, window_size))
    center = window_size // 2
    for i in range(window_size):
        for j in range(window_size):
            gaussian_window[i, j] = np.exp(-((i - center) ** 2 + (j - center) ** 2) / (2 * sigma ** 2))
    
    # 归一化高斯窗口
    gaussian_window /= np.sum(gaussian_window)
    
    # 计算常数
    C1 = (0.01 * max_pixel) ** 2
    C2 = (0.03 * max_pixel) ** 2
    
    # 计算图像均值（使用高斯窗口进行卷积）
    mu1 = np.zeros_like(img1, dtype=np.float64)
    mu2 = np.zeros_like(img2, dtype=np.float64)
    
    # 计算有效区域（排除边缘）
    pad = window_size // 2
    height, width = img1.shape
    
    # 对每个像素点应用高斯窗口
    for i in range(pad, height - pad):
        for j in range(pad, width - pad):
            # 提取局部区域
            region1 = img1[i - pad:i + pad + 1, j - pad:j + pad + 1]
            region2 = img2[i - pad:i + pad + 1, j - pad:j + pad + 1]
            
            # 计算加权均值
            mu1[i, j] = np.sum(region1 * gaussian_window)
            mu2[i, j] = np.sum(region2 * gaussian_window)
    
    # 计算方差和协方差
    sigma1_sq = np.zeros_like(img1, dtype=np.float64)
    sigma2_sq = np.zeros_like(img2, dtype=np.float64)
    sigma12 = np.zeros_like(img1, dtype=np.float64)
    
    for i in range(pad, height - pad):
        for j in range(pad, width - pad):
            # 提取局部区域
            region1 = img1[i - pad:i + pad + 1, j - pad:j + pad + 1]
            region2 = img2[i - pad:i + pad + 1, j - pad:j + pad + 1]
            
            # 计算加权方差和协方差
            sigma1_sq[i, j] = np.sum((region1 - mu1[i, j]) ** 2 * gaussian_window)
            sigma2_sq[i, j] = np.sum((region2 - mu2[i, j]) ** 2 * gaussian_window)
            sigma12[i, j] = np.sum((region1 - mu1[i, j]) * (region2 - mu2[i, j]) * gaussian_window)
    
    # 计算 SSIM 图
    ssim_map = ((2 * mu1 * mu2 + C1) * (2 * sigma12 + C2)) / ((mu1 ** 2 + mu2 ** 2 + C1) * (sigma1_sq + sigma2_sq + C2))
    
    # 返回有效区域的 SSIM 平均值（排除边缘）
    return np.mean(ssim_map[pad:height - pad, pad:width - pad])


def calculate_psnr_ssim(img1_path, img2_path, use_scipy_formula=False):
    """
    Calculate PSNR and SSIM between two images
    
    :param img1_path: Path to the first image
    :param img2_path: Path to the second image
    :param use_scipy_formula: 是否使用与scipy兼容的PSNR公式
    :return: PSNR and SSIM values
    """
    # Open images
    img1 = Image.open(img1_path)
    img2 = Image.open(img2_path)
    
    # Convert to grayscale if needed
    if img1.mode != 'L':
        img1 = img1.convert('L')
    if img2.mode != 'L':
        img2 = img2.convert('L')
    
    # Convert to numpy arrays
    img1_array = np.array(img1)
    img2_array = np.array(img2)
    
    # Calculate PSNR using our custom function
    psnr_value = calculate_psnr(img1_array, img2_array, use_scipy_formula=use_scipy_formula)
    
    # Calculate SSIM using our custom function
    ssim_value = calculate_ssim(img1_array, img2_array)
    
    return psnr_value, ssim_value

def find_matching_image(source_name, target_folder):
    """
    Find a matching image in the target folder based on the source image name
    
    :param source_name: Name of the source image
    :param target_folder: Folder to search for matching image
    :return: Path to the matching image or None if not found
    """
    source_base = os.path.splitext(source_name)[0]
    
    for file in os.listdir(target_folder):
        if file.endswith('.bmp') and source_base in file:
            return os.path.join(target_folder, file)
    
    return None

def evaluate_images(source_folder, target_folder, output_csv, use_scipy_formula=False):
    """
    Evaluate PSNR and SSIM for images in source folder against target folder
    
    :param source_folder: Folder containing source images (bmp and png)
    :param target_folder: Folder containing target images (bmp)
    :param output_csv: Path to output CSV file
    :param use_scipy_formula: 是否使用与scipy兼容的PSNR公式
    """
    results = []
    psnr_values = []  # 存储有效PSNR值用于计算平均值
    ssim_values = []  # 存储有效SSIM值用于计算平均值
    
    # Get all bmp and png files from source folder
    source_images = [f for f in os.listdir(source_folder) if f.lower().endswith(('.bmp', '.png'))]
    
    for source_image in source_images:
        source_path = os.path.join(source_folder, source_image)
        
        # Find matching image in target folder
        target_path = find_matching_image(source_image, target_folder)
        
        if target_path:
            try:
                psnr_value, ssim_value = calculate_psnr_ssim(source_path, target_path, use_scipy_formula)
                results.append({
                    'filename': source_image,
                    'psnr': psnr_value,
                    'ssim': ssim_value
                })
                print(f"Processed: {source_image} - PSNR: {psnr_value:.4f}, SSIM: {ssim_value:.4f}")
                
                # 只将有效的数值添加到计算平均值的列表中
                if isinstance(psnr_value, (int, float)) and not np.isinf(psnr_value):
                    psnr_values.append(psnr_value)
                if isinstance(ssim_value, (int, float)):
                    ssim_values.append(ssim_value)
            except Exception as e:
                print(f"Error processing {source_image}: {e}")
                results.append({
                    'filename': source_image,
                    'psnr': 'Error',
                    'ssim': 'Error'
                })
        else:
            print(f"No matching image found for: {source_image}")
            results.append({
                'filename': source_image,
                'psnr': 'Not found',
                'ssim': 'Not found'
            })
    
    # 计算平均值
    avg_psnr = np.mean(psnr_values) if psnr_values else 'N/A'
    avg_ssim = np.mean(ssim_values) if ssim_values else 'N/A'
    
    # Write results to CSV
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['filename', 'psnr', 'ssim']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for result in results:
            # Format PSNR and SSIM values to 4 decimal places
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
        print(f"\nAverage PSNR: {avg_psnr:.4f}, Average SSIM: {avg_ssim:.4f}")
    else:
        print("\nNo valid images found to calculate averages.")
    
    print(f"Results written to {output_csv}")

def main():
    parser = argparse.ArgumentParser(description='Evaluate PSNR and SSIM between images in two folders')
    parser.add_argument('source_folder', help='Source folder containing bmp and png images')
    parser.add_argument('target_folder', help='Target folder containing bmp images for comparison')
    parser.add_argument('output_csv', help='Output CSV file path')
    parser.add_argument('--scipy-compatible', '--scipy_compatible', action='store_false', help='使用与scipy库兼容的PSNR计算公式')
    
    args = parser.parse_args()
    
    # Check if folders exist
    if not os.path.exists(args.source_folder):
        print(f"Error: Source folder '{args.source_folder}' does not exist")
        return
    
    if not os.path.exists(args.target_folder):
        print(f"Error: Target folder '{args.target_folder}' does not exist")
        return
    
    # Evaluate images
    evaluate_images(args.source_folder, args.target_folder, args.output_csv, use_scipy_formula=args.scipy_compatible)

if __name__ == '__main__':
    main()