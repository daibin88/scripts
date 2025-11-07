# -*- coding: utf-8 -*-
"""
TXT文件内容整理工具
功能: 将TXT文件中包含'LEN'的行和包含'ALPHA'的行分别整理到不同部分
用法: python txt_sorter.py 输入文件.txt 输出文件.txt
"""

# 兼容Python 2和Python 3
from __future__ import print_function
import os
import sys
import argparse


def sort_txt_file(input_file, output_file):
    """
    整理TXT文件内容，将包含'LEN'和'ALPHA'的行分别整理
    
    参数:
        input_file: 输入文件路径
        output_file: 输出文件路径
    """
    # 检查输入文件是否存在
    if not os.path.exists(input_file):
        print("错误: 输入文件不存在: {}".format(input_file))
        return False
    
    len_lines = []
    alpha_lines = []
    other_lines = []
    
    try:
        # 读取输入文件
        with open(input_file, 'r') as f:
            lines = f.readlines()
            
        # 分类每一行
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if 'LEN' in line:
                len_lines.append(line)
            elif 'ALPHA' in line:
                alpha_lines.append(line)
            else:
                other_lines.append(line)
        
        # 写入输出文件
        with open(output_file, 'w') as f:
            # 写入LEN行
            if len_lines:
                f.write("# 包含'LEN'的行\n")
                for line in len_lines:
                    f.write(line + '\n')
                f.write('\n')
            
            # 写入ALPHA行
            if alpha_lines:
                f.write("# 包含'ALPHA'的行\n")
                for line in alpha_lines:
                    f.write(line + '\n')
                f.write('\n')
            
            # 写入其他行
            if other_lines:
                f.write("# 其他行\n")
                for line in other_lines:
                    f.write(line + '\n')
        
        print("整理完成! 结果已保存到: {}".format(output_file))
        print("统计信息:")
        print("- 包含'LEN'的行: {} 行".format(len(len_lines)))
        print("- 包含'ALPHA'的行: {} 行".format(len(alpha_lines)))
        print("- 其他行: {} 行".format(len(other_lines)))
        return True
    
    except Exception as e:
        print("错误: 处理文件时发生异常: {}".format(str(e)))
        return False


def main():
    # Python 2编码设置
    if sys.version_info[0] == 2:
        reload(sys)
        sys.setdefaultencoding('utf-8')
    
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='TXT文件内容整理工具')
    parser.add_argument('input_file', help='输入文件路径')
    parser.add_argument('output_file', help='输出文件路径')
    
    args = parser.parse_args()
    
    # 执行整理
    success = sort_txt_file(args.input_file, args.output_file)
    if not success:
        sys.exit(1)


if __name__ == '__main__':
    main()