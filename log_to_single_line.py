#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日志文件数据格式转换工具
功能: 将log文件中的所有数据转换为一行一个数据的格式
用法: python log_to_single_line.py 输入文件.log 输出文件.txt
"""

import os
import sys
import argparse


def convert_log_format(input_file, output_file):
    """
    将log文件中的所有数据转换为一行一个数据的格式
    
    参数:
        input_file: 输入log文件路径
        output_file: 输出文件路径
    
    返回:
        bool: 转换成功返回True，失败返回False
    """
    # 检查输入文件是否存在
    if not os.path.exists(input_file):
        print(f"错误: 输入文件不存在: {input_file}")
        return False
    
    try:
        # 读取输入文件内容
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 将所有空白字符（空格、制表符、换行符等）替换为换行符
        # 这会将所有数据项分开，每个数据项单独占一行
        converted_content = '\n'.join(content.split())
        
        # 写入输出文件
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(converted_content + '\n')  # 确保文件以换行符结尾
        
        print(f"转换完成! 结果已保存到: {output_file}")
        # 统计数据项数量
        data_count = len(converted_content.split('\n'))
        print(f"统计信息: 共转换 {data_count} 个数据项")
        return True
    
    except Exception as e:
        print(f"错误: 处理文件时发生异常: {str(e)}")
        return False


def main():
    # Python 2编码设置
    if sys.version_info[0] == 2:
        reload(sys)
        sys.setdefaultencoding('utf-8')
    
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='日志文件数据格式转换工具')
    parser.add_argument('input_file', help='输入log文件路径')
    parser.add_argument('output_file', help='输出文件路径')
    
    args = parser.parse_args()
    
    # 执行转换
    success = convert_log_format(args.input_file, args.output_file)
    if not success:
        sys.exit(1)


if __name__ == '__main__':
    main()