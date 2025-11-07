import os
import argparse
import os
from glob import glob
import cv2


def rename_images_to_bmp(input_folder, recursive=False, output_folder=None, prefix=''):
    """
    将文件夹中的所有图像文件重命名为带前缀的四位数格式BMP文件（前缀xxxx.bmp）
    
    :param input_folder: 输入文件夹路径
    :param recursive: 是否递归处理子文件夹
    :param output_folder: 输出文件夹路径，None表示保存到原始文件所在目录
    :param prefix: 文件名前缀字符串
    """
    # 确保输入文件夹存在
    if not os.path.isdir(input_folder):
        print(f"错误: 输入文件夹{input_folder}不存在")
        return
    
    # 定义支持的图像文件扩展名
    image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.gif', '*.tiff', '*.JPG', '*.JPEG', '*.PNG', '*.BMP', '*.GIF', '*.TIFF']
    
    # 收集所有图像文件路径
    image_paths = []
    search_pattern = '**/*' if recursive else '*'
    
    for ext in image_extensions:
        if recursive:
            # 递归搜索所有子文件夹
            search_path = os.path.join(input_folder, '**', ext)
        else:
            # 只搜索当前文件夹
            search_path = os.path.join(input_folder, ext)
        
        image_paths.extend(glob(search_path, recursive=recursive))
    
    # 去重，避免同一文件被多次处理
    image_paths = list(set(image_paths))
    
    if not image_paths:
        print(f"在{input_folder}中未找到图像文件")
        return
    
    # 排序文件路径，确保处理顺序一致
    image_paths.sort()
    
    total_images = len(image_paths)
    print(f"找到{total_images}个图像文件，开始重命名...")
    
    # 初始化计数器
    file_counter = 1
    
    # 如果指定了输出文件夹，创建它
    if output_folder:
        os.makedirs(output_folder, exist_ok=True)
    
    # 处理每个图像文件
    for image_path in image_paths:
        # 生成新的文件名，格式为前缀xxxx.bmp
        new_file_name = f"{prefix}{file_counter:04d}.bmp"
        
        # 确定保存路径
        if output_folder:
            new_file_path = os.path.join(output_folder, new_file_name)
        else:
            # 如果没有指定输出文件夹，保存到原始文件所在目录
            dir_path = os.path.dirname(image_path)
            new_file_path = os.path.join(dir_path, new_file_name)
        
        try:
            # 如果是BMP文件，直接重命名
            if image_path.lower().endswith('.bmp'):
                # 检查新文件名是否已存在
                if os.path.exists(new_file_path):
                    print(f"警告: 文件{new_file_path}已存在，跳过重命名")
                    file_counter += 1
                    continue
                
                os.rename(image_path, new_file_path)
                print(f"已重命名 {file_counter}/{total_images}: {os.path.basename(image_path)} -> {new_file_name}")
            else:
                # 如果不是BMP文件，先转换为BMP格式再保存
                # 读取图像
                img = cv2.imread(image_path)
                if img is None:
                    print(f"警告: 无法读取图像{image_path}，跳过")
                    file_counter += 1
                    continue
                
                # 保存为BMP格式
                cv2.imwrite(new_file_path, img)
                print(f"已转换并命名 {file_counter}/{total_images}: {os.path.basename(image_path)} -> {new_file_name}")
                
                # 可选：删除原文件
                # os.remove(image_path)
                
        except Exception as e:
            print(f"错误: 处理文件{image_path}时出错: {str(e)}")
        
        file_counter += 1
    
    print(f"所有图像文件处理完成！共处理{file_counter-1}个文件")


def main():
    """
    主函数，处理命令行参数
    """
    parser = argparse.ArgumentParser(description='将文件夹中的所有图像文件重命名为带前缀的四位数格式BMP文件（前缀xxxx.bmp）')
    parser.add_argument('input_folder', help='输入文件夹路径')
    parser.add_argument('-o', '--output', help='输出文件夹路径，默认保存到原始文件所在目录')
    parser.add_argument('-r', '--recursive', action='store_true', help='是否递归处理子文件夹')
    parser.add_argument('-p', '--prefix', default='', help='文件名前缀，如sf')
    
    args = parser.parse_args()
    
    # 调用重命名函数
    rename_images_to_bmp(args.input_folder, args.recursive, args.output, args.prefix)


if __name__ == "__main__":
    main()