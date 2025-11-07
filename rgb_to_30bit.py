#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
RGB分量转换工具：将三个10bit的RGB分量转换成一个30bit的数据，
并以16进制形式输出到txt文件。
"""
from __future__ import print_function
import argparse
import sys


def convert_rgb_to_30bit(r, g, b, r_low=False):
    """
    将三个10bit的RGB分量转换成一个30bit的数据
    
    :param r: 红色分量 (0-1023)
    :param g: 绿色分量 (0-1023)
    :param b: 蓝色分量 (0-1023)
    :param r_low: R分量是否在低位 (默认: False，R在高位)
    :return: 30bit的整数值
    """
    # 确保输入值在有效范围内
    r = max(0, min(1023, r))
    g = max(0, min(1023, g))
    b = max(0, min(1023, b))
    
    if r_low:
        # R在低位: B(19-29) G(10-18) R(0-9)
        value = (b << 20) | (g << 10) | r
    else:
        # R在高位: R(20-29) G(10-19) B(0-9)
        value = (r << 20) | (g << 10) | b
    
    return value


def main():
    parser = argparse.ArgumentParser(description='将三个10bit的RGB分量转换成一个30bit的数据')
    parser.add_argument('r', type=int, help='红色分量 (0-1023)')
    parser.add_argument('g', type=int, help='绿色分量 (0-1023)')
    parser.add_argument('b', type=int, help='蓝色分量 (0-1023)')
    parser.add_argument('output_file', help='输出文件名')
    parser.add_argument('--r-low', action='store_true', 
                        help='R分量在低位 (默认: R在高位)')
    
    # 解析参数
    args = parser.parse_args()
    
    # 检查参数范围
    if not (0 <= args.r <= 1023):
        print("错误: R分量必须在0-1023范围内")
        sys.exit(1)
    
    if not (0 <= args.g <= 1023):
        print("错误: G分量必须在0-1023范围内")
        sys.exit(1)
    
    if not (0 <= args.b <= 1023):
        print("错误: B分量必须在0-1023范围内")
        sys.exit(1)
    
    # 转换RGB分量
    value = convert_rgb_to_30bit(args.r, args.g, args.b, args.r_low)
    
    # 以16进制形式输出到文件
    try:
        with open(args.output_file, 'w') as f:
            f.write("0x{:08X}\n".format(value))
        print("转换完成，结果已保存到 {}".format(args.output_file))
        print("R={}, G={}, B={}, R在低位={} -> 30bit值=0x{:08X}".format(
            args.r, args.g, args.b, args.r_low, value))
    except Exception as e:
        print("写入文件时出错: {}".format(str(e)))
        sys.exit(1)


if __name__ == '__main__':
    main()