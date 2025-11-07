# 根据RGB像素值计算CbCr值或根据CbCr值计算RGB值

import numpy as np
import argparse


def rgb_to_cbcr(rgb):
    """
    将RGB像素值转换为CbCr值
    
    参数:
        rgb: 包含R, G, B值的元组或列表，取值范围为0-255
    
    返回:
        包含Y, Cb, Cr值的元组
    """
    r, g, b = rgb
    
    # 标准的RGB到YCbCr转换公式
    y = 0.299 * r + 0.587 * g + 0.114 * b
    cb = -0.1687 * r - 0.3313 * g + 0.5 * b + 128
    cr = 0.5 * r - 0.4187 * g - 0.0813 * b + 128
    
    # 确保值在有效范围内
    y = max(0, min(255, y))
    cb = max(0, min(255, cb))
    cr = max(0, min(255, cr))
    
    return (int(round(y)), int(round(cb)), int(round(cr)))

def ycbcr_to_rgb(ycbcr):
    """
    将YCbCr像素值转换为RGB值
    
    参数:
        ycbcr: 包含Y, Cb, Cr值的元组或列表，取值范围为0-255
    
    返回:
        包含R, G, B值的元组
    """
    y, cb, cr = ycbcr
    
    # 标准的YCbCr到RGB转换公式
    r = y + 1.402 * (cr - 128)
    g = y - 0.34414 * (cb - 128) - 0.71414 * (cr - 128)
    b = y + 1.772 * (cb - 128)
    
    # 确保值在有效范围内
    r = max(0, min(255, r))
    g = max(0, min(255, g))
    b = max(0, min(255, b))
    
    return (int(round(r)), int(round(g)), int(round(b)))


if __name__ == "__main__":
    # 创建参数解析器
    parser = argparse.ArgumentParser(description='RGB和YCbCr颜色空间转换工具')
    
    # 添加转换方向参数
    parser.add_argument('--direction', '-d', required=True, choices=['rgb2ycbcr', 'ycbcr2rgb'],
                        help='转换方向: rgb2ycbcr (RGB转YCbCr) 或 ycbcr2rgb (YCbCr转RGB)')
    
    # RGB值参数组
    rgb_group = parser.add_argument_group('RGB值参数', '当direction为rgb2ycbcr时使用')
    rgb_group.add_argument('--r', type=int, help='R值 (0-255)')
    rgb_group.add_argument('--g', type=int, help='G值 (0-255)')
    rgb_group.add_argument('--b', type=int, help='B值 (0-255)')
    
    # YCbCr值参数组
    ycbcr_group = parser.add_argument_group('YCbCr值参数', '当direction为ycbcr2rgb时使用')
    ycbcr_group.add_argument('--y', type=int, help='Y值 (0-255)')
    ycbcr_group.add_argument('--cb', type=int, help='Cb值 (0-255)')
    ycbcr_group.add_argument('--cr', type=int, help='Cr值 (0-255)')
    
    # 解析参数
    args = parser.parse_args()
    
    try:
        if args.direction == 'rgb2ycbcr':
            # 检查RGB参数是否完整
            if args.r is None or args.g is None or args.b is None:
                parser.error('当direction为rgb2ycbcr时，必须提供--r、--g和--b参数')
            
            # 检查RGB值范围
            if not (0 <= args.r <= 255 and 0 <= args.g <= 255 and 0 <= args.b <= 255):
                parser.error('RGB值必须在0-255范围内')
            
            # 执行RGB到YCbCr转换
            ycbcr = rgb_to_cbcr((args.r, args.g, args.b))
            print("转换结果:")
            print(f"RGB = ({args.r}, {args.g}, {args.b})")
            print(f"Y = {ycbcr[0]}, Cb = {ycbcr[1]}, Cr = {ycbcr[2]}")
            
        elif args.direction == 'ycbcr2rgb':
            # 检查YCbCr参数是否完整
            if args.y is None or args.cb is None or args.cr is None:
                parser.error('当direction为ycbcr2rgb时，必须提供--y、--cb和--cr参数')
            
            # 检查YCbCr值范围
            if not (0 <= args.y <= 255 and 0 <= args.cb <= 255 and 0 <= args.cr <= 255):
                parser.error('YCbCr值必须在0-255范围内')
            
            # 执行YCbCr到RGB转换
            rgb = ycbcr_to_rgb((args.y, args.cb, args.cr))
            print("转换结果:")
            print(f"YCbCr = ({args.y}, {args.cb}, {args.cr})")
            print(f"R = {rgb[0]}, G = {rgb[1]}, B = {rgb[2]}")
    
    except ValueError as e:
        print(f"错误: {e}")
        parser.print_help()