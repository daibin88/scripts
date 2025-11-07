#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import numpy as np
from PIL import Image

# 当前代码中的PSNR实现
def calculate_psnr_numpy(img1, img2, max_pixel=255.0):
    """基于numpy的PSNR计算"""
    mse = np.mean((img1 - img2) ** 2)
    if mse == 0:
        return float('inf')
    psnr_value = 20 * np.log10(max_pixel / np.sqrt(mse))
    return psnr_value, mse

# 尝试使用scipy的PSNR计算方法（如果有）
def calculate_psnr_scipy(img1, img2, data_range=255):
    """尝试使用scipy的PSNR计算方法"""
    try:
        # 不同版本的scipy可能有不同的PSNR实现位置
        try:
            from skimage.metrics import peak_signal_noise_ratio as psnr_scipy
        except ImportError:
            # 尝试旧版skimage的导入方式
            try:
                from skimage.measure import compare_psnr as psnr_scipy
            except ImportError:
                # 如果都导入失败，尝试自己实现一个接近scipy的版本
                def psnr_scipy(img1, img2, data_range=None):
                    """模拟scipy的PSNR实现"""
                    if data_range is None:
                        data_range = max(np.max(img1), np.max(img2)) - min(np.min(img1), np.min(img2))
                    mse = np.mean((img1 - img2) ** 2)
                    if mse == 0:
                        return float('inf'), mse
                    return 10 * np.log10((data_range ** 2) / mse), mse
    
        # 确保输入是numpy数组
        img1_np = np.array(img1)
        img2_np = np.array(img2)
        
        # 使用scipy计算PSNR
        # 计算MSE用于比较
        mse = np.mean((img1_np - img2_np) ** 2)
        try:
            # 尝试获取scipy的PSNR结果
            psnr_value = psnr_scipy(img1_np, img2_np, data_range=data_range)
            # 有些版本的scipy可能只返回一个值
            return psnr_value, mse
        except:
            # 如果出错，返回我们模拟的scipy实现
            if data_range is None:
                data_range = max(np.max(img1_np), np.max(img2_np)) - min(np.min(img1_np), np.min(img2_np))
            psnr_value = 10 * np.log10((data_range ** 2) / mse)
            return psnr_value, mse
    except Exception as e:
        print(f"Error using scipy's PSNR: {e}")
        return None, None

# 检查图像数据类型和范围
def check_image_data(img, name):
    """检查图像数据类型和范围"""
    print(f"\n{name} 图像信息:")
    print(f"  形状: {img.shape}")
    print(f"  数据类型: {img.dtype}")
    print(f"  最小值: {np.min(img)}")
    print(f"  最大值: {np.max(img)}")
    print(f"  平均值: {np.mean(img):.2f}")
    print(f"  数据范围: {np.max(img) - np.min(img)}")

# 测试函数
def compare_psnr_methods(image_path1, image_path2):
    """比较两种PSNR计算方法的差异"""
    print(f"比较图像: {image_path1} 和 {image_path2}")
    
    # 打开图像
    img1 = Image.open(image_path1)
    img2 = Image.open(image_path2)
    
    # 1. 测试当前代码的方法（转换为灰度图后计算）
    print("\n1. 当前实现方法（转换为灰度图后计算）:")
    if img1.mode != 'L':
        img1_gray = img1.convert('L')
    else:
        img1_gray = img1
    
    if img2.mode != 'L':
        img2_gray = img2.convert('L')
    else:
        img2_gray = img2
    
    img1_gray_array = np.array(img1_gray)
    img2_gray_array = np.array(img2_gray)
    
    # 检查图像数据
    check_image_data(img1_gray_array, "img1_gray")
    check_image_data(img2_gray_array, "img2_gray")
    
    # 计算numpy的PSNR
    psnr_numpy_gray, mse_numpy_gray = calculate_psnr_numpy(img1_gray_array, img2_gray_array)
    print(f"  numpy MSE (灰度图): {mse_numpy_gray:.6f}")
    print(f"  numpy PSNR (灰度图): {psnr_numpy_gray:.4f} dB")
    
    # 2. 直接计算彩色图像（不转换为灰度图）
    print("\n2. 直接计算彩色图像（不转换为灰度图）:")
    # 转换为RGB模式
    if img1.mode != 'RGB':
        img1_rgb = img1.convert('RGB')
    else:
        img1_rgb = img1
    
    if img2.mode != 'RGB':
        img2_rgb = img2.convert('RGB')
    else:
        img2_rgb = img2
    
    img1_rgb_array = np.array(img1_rgb)
    img2_rgb_array = np.array(img2_rgb)
    
    # 检查RGB图像数据
    check_image_data(img1_rgb_array, "img1_rgb")
    check_image_data(img2_rgb_array, "img2_rgb")
    
    # 对每个通道单独计算PSNR，然后取平均
    psnr_r, mse_r = calculate_psnr_numpy(img1_rgb_array[:,:,0], img2_rgb_array[:,:,0])
    psnr_g, mse_g = calculate_psnr_numpy(img1_rgb_array[:,:,1], img2_rgb_array[:,:,1])
    psnr_b, mse_b = calculate_psnr_numpy(img1_rgb_array[:,:,2], img2_rgb_array[:,:,2])
    psnr_avg = (psnr_r + psnr_g + psnr_b) / 3
    mse_avg = (mse_r + mse_g + mse_b) / 3
    print(f"  numpy MSE (R通道): {mse_r:.6f}")
    print(f"  numpy MSE (G通道): {mse_g:.6f}")
    print(f"  numpy MSE (B通道): {mse_b:.6f}")
    print(f"  numpy MSE (平均): {mse_avg:.6f}")
    print(f"  numpy PSNR (R通道): {psnr_r:.4f} dB")
    print(f"  numpy PSNR (G通道): {psnr_g:.4f} dB")
    print(f"  numpy PSNR (B通道): {psnr_b:.4f} dB")
    print(f"  numpy PSNR (平均): {psnr_avg:.4f} dB")
    
    # 3. 使用scipy计算（如果可用）
    print("\n3. 使用scipy计算:")
    # 灰度图计算
    psnr_scipy_gray, mse_scipy_gray = calculate_psnr_scipy(img1_gray_array, img2_gray_array, data_range=255)
    if psnr_scipy_gray is not None:
        print(f"  scipy MSE (灰度图): {mse_scipy_gray:.6f}")
        print(f"  scipy PSNR (灰度图): {psnr_scipy_gray:.4f} dB")
    
    # 彩色图计算
    psnr_scipy_rgb, mse_scipy_rgb = calculate_psnr_scipy(img1_rgb_array, img2_rgb_array, data_range=255)
    if psnr_scipy_rgb is not None:
        print(f"  scipy MSE (彩色图): {mse_scipy_rgb:.6f}")
        print(f"  scipy PSNR (彩色图): {psnr_scipy_rgb:.4f} dB")
    
    # 4. 详细分析差异原因
    print("\n4. 详细差异原因分析:")
    
    # 检查公式差异
    print("\n公式差异:")
    print("  当前numpy实现公式: 20 * log10(max_pixel / sqrt(MSE))")
    print("  scipy实现公式: 10 * log10((data_range^2) / MSE)")
    
    # 计算两种公式的理论差异
    if mse_numpy_gray > 0:
        # 使用numpy的MSE值，应用两种公式
        psnr_numpy_style = 20 * np.log10(255 / np.sqrt(mse_numpy_gray))
        psnr_scipy_style = 10 * np.log10((255**2) / mse_numpy_gray)
        print(f"\n使用相同MSE值的公式比较:")
        print(f"  numpy风格公式结果: {psnr_numpy_style:.4f} dB")
        print(f"  scipy风格公式结果: {psnr_scipy_style:.4f} dB")
        print(f"  公式差异: {abs(psnr_numpy_style - psnr_scipy_style):.4f} dB")
    
    # 显示关键结论
    print("\n结论:")
    print("  1. 主要差异来自于PSNR计算公式的不同")
    print("  2. 当前实现使用 20*log10(max_pixel/sqrt(MSE))")
    print("  3. scipy使用 10*log10((data_range^2)/MSE)")
    print("  4. 这两个公式在数学上是等价的，但实际计算中可能存在浮点精度差异")
    print("  5. 其他因素包括图像预处理、通道处理方式等")

# 主函数
def main():
    # 查找项目中的测试图像
    test_images = []
    # 搜索data文件夹中的bmp和png图像
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
    if os.path.exists(data_dir):
        for root, _, files in os.walk(data_dir):
            for file in files:
                if file.lower().endswith(('.bmp', '.png')):
                    test_images.append(os.path.join(root, file))
                    if len(test_images) >= 2:
                        break
            if len(test_images) >= 2:
                break
    
    if len(test_images) >= 2:
        print(f"找到测试图像: {test_images[0]} 和 {test_images[1]}")
        compare_psnr_methods(test_images[0], test_images[1])
    else:
        print("请提供两张图像的路径来比较PSNR计算方法")
        print("使用方法: python compare_psnr_methods.py 图像1路径 图像2路径")

if __name__ == '__main__':
    import sys
    if len(sys.argv) == 3:
        compare_psnr_methods(sys.argv[1], sys.argv[2])
    else:
        main()