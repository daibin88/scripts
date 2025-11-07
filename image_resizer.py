# -*- coding: utf-8 -*-
from __future__ import print_function

import os
import argparse
from PIL import Image, ImageOps

def resize_images(input_folder, output_folder, target_width=810, target_height=1230):
    # 检查输入文件夹是否存在
    if not os.path.exists(input_folder):
        print("错误: 输入文件夹 '%s' 不存在" % input_folder)
        return False

    # 创建输出文件夹（如果不存在）
    if not os.path.exists(output_folder):
        try:
            os.makedirs(output_folder)
            print("已创建输出文件夹: %s" % output_folder)
        except Exception as e:
            print("创建输出文件夹时出错: %s" % e)
            return False

    # 获取输入文件夹中的所有BMP文件
    bmp_files = []
    for filename in os.listdir(input_folder):
        if filename.lower().endswith('.bmp'):
            bmp_files.append(filename)

    if not bmp_files:
        print("警告: 在输入文件夹中未找到BMP文件")
        return True

    print("找到 %d 个BMP文件待处理..." % len(bmp_files))

    # 遍历并处理每个BMP文件
    for filename in bmp_files:
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        try:
            # 打开图像
            img = Image.open(input_path)

            # 使用高质量缩放方法
            # Image.LANCZOS 是最高质量的重采样方法
            resized_img = img.resize((target_width, target_height), Image.LANCZOS)

            # 保存缩放后的图像
            resized_img.save(output_path)

            print("已缩放并保存: %s" % filename)
        except Exception as e:
            print("处理文件 '%s' 时出错: %s" % (filename, e))

    print("图像处理完成！")
    return True

if __name__ == "__main__":
    # 处理Python 2的编码问题
    try:
        import sys
        if sys.version_info[0] == 2:
            reload(sys)
            sys.setdefaultencoding('utf-8')
    except Exception as e:
        pass

    # 解析命令行参数
    parser = argparse.ArgumentParser(description='批量缩放BMP图像至指定尺寸')
    parser.add_argument('input_folder', help='包含BMP图像的输入文件夹路径')
    parser.add_argument('output_folder', help='保存缩放后图像的输出文件夹路径')
    parser.add_argument('--width', type=int, default=810, help='目标宽度（默认：810）')
    parser.add_argument('--height', type=int, default=1230, help='目标高度（默认：1230）')

    args = parser.parse_args()

    # 调用函数进行图像处理
    success = resize_images(args.input_folder, args.output_folder, args.width, args.height)

    if not success:
        import sys
        sys.exit(1)