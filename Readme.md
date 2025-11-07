# 图像与文本处理工具集

本项目包含多个Python脚本，用于处理图像和文本文件。以下是每个文件的详细说明：

## bmp_to_txt.py

### 功能
将BMP和PNG图像转换为TXT文件，支持以下特性：
- 读取BMP和PNG图像并提取像素数据
- 可选择添加随机生成的alpha通道值(0-255)
- 以16进制格式保存像素数据到TXT文件
  - 无alpha时：RGB格式(高位到低位)
  - 有alpha时：ARGB格式(alpha在R前面)

### 参数
- `input_file`：输入BMP或PNG文件名
- `output_file`：输出TXT文件名
- `--add-alpha`：可选参数，添加随机alpha通道值

### 调用说明
```
python bmp_to_txt.py 输入.bmp 输出.txt [--add-alpha]
```
或处理整个文件夹：
```
python bmp_to_txt.py 输入文件夹 输出文件夹 [--add-alpha]
```

### 依赖
- Pillow库：用于图像处理

## modify_config_txt.py

### 功能
修改TXT文件中的特定配置值，支持以下特性：
- 修改所有包含FRAME_H的配置项中的第一个值
- 修改所有包含FRAME_V的配置项中的第一个值
- 修改所有包含CM_MTD的配置项中的第一个值(限定在0-4范围内)
- 保留未修改的值
- 将所有值写回原始TXT文件

### 参数
- `file_path`：要修改的TXT文件路径
- `--frame-h`：FRAME_H配置项的新值
- `--frame-v`：FRAME_V配置项的新值
- `--cm-mtd`：CM_MTD配置项的新值(0-4)

### 调用说明
```
python modify_config_txt.py 文件路径 [--frame-h 值] [--frame-v 值] [--cm-mtd 值]
```

### 依赖
- Python 3.x

## image_resizer.py

### 功能
批量缩放BMP图像到指定尺寸，支持以下特性：
- 批量处理输入文件夹中的所有BMP图像
- 使用LANCZOS高质量缩放方法
- 自动创建输出文件夹(如不存在)
- 支持自定义输出图像尺寸

### 参数
- `input_folder`：输入文件夹路径
- `output_folder`：输出文件夹路径
- `--width`：可选参数，输出图像宽度(默认：810)
- `--height`：可选参数，输出图像高度(默认：1200)

### 调用说明
```
python image_resizer.py 输入文件夹 输出文件夹 [--width 宽度] [--height 高度]
```

### 依赖
- Pillow库：用于图像处理

## txt_sorter.py

### 功能
整理TXT文件内容，将包含特定关键词的行分类，支持以下特性：
- 将包含'LEN'的行整理到一起
- 将包含'ALPHA'的行整理到一起
- 其余行放在最后
- 输出统计信息(各类行的数量)

### 参数
- `input_file`：输入TXT文件名
- `output_file`：输出TXT文件名

### 调用说明
```
python txt_sorter.py 输入文件.txt 输出文件.txt
```

## 批处理文件

项目还包含以下批处理文件，提供更便捷的执行方式：

### sort_txt.bat
- 功能：便捷执行txt_sorter.py
- 调用说明：`sort_txt.bat 输入文件.txt 输出文件.txt`

### resize_images.bat
- 功能：便捷执行image_resizer.py，包含环境检查和依赖安装
- 调用说明：`resize_images.bat 输入文件夹 输出文件夹 [--width 宽度] [--height 高度]`

### extend_images.bat
- 功能：便捷执行image_extender.py，包含环境检查和依赖安装
- 调用说明：`extend_images.bat 输入文件夹 输出文件夹`

### expand_images.bat
- 功能：便捷执行image_expander.py，包含环境检查和依赖安装
- 调用说明：`expand_images.bat 输入文件夹 输出文件夹`

### expand_images_h.bat
- 功能：便捷执行image_externder_h.py，包含环境检查和依赖安装
- 调用说明：`expand_images_h.bat 输入文件夹 输出文件夹`

### run_converter.bat (如存在)
- 功能：便捷执行bmp_to_txt.py，包含环境检查和依赖安装
- 调用说明：`run_converter.bat 输入.bmp 输出.txt [--add-alpha]`

### convert_rgb.bat
- 功能：便捷执行rgb_to_30bit.py，包含参数说明
- 调用说明：`convert_rgb.bat R G B 输出文件 [--r-low]`

### modify_config.bat
- 功能：便捷执行modify_config_txt.py，用于修改TXT文件中的配置值
- 调用说明：`modify_config.bat 文件路径 [--frame-h 值] [--frame-v 值] [--cm-mtd 值]`

## 环境要求
- Python 2.7 或 Python 3.x
- 依赖库：Pillow (可通过 `pip install pillow` 安装)

## 使用示例

1. 转换单个BMP或PNG到TXT：
   ```
python bmp_to_txt.py 01.bmp 01.txt --add-alpha
   ```
   或
   ```
python bmp_to_txt.py image.png output.txt --add-alpha
   ```

2. 转换文件夹中的所有BMP和PNG到TXT：
   ```
python bmp_to_txt.py src_img txt_output [--add-alpha]
   ```

2. 批量缩放图像：
   ```
python image_resizer.py src_img resize_img --width 800 --height 1200
   ```

3. 扩展图像尺寸(垂直方向)：
   ```
python image_extender.py src_img extended_img
   ```

4. 扩展图像尺寸(水平方向-右侧添加)：
   ```
python image_expander.py src_img expanded_img
   ```

5. 扩展图像尺寸(水平方向-左侧添加)：
   ```
python image_externder_h.py src_img expanded_img_h
   ```

6. RGB分量转换：
   ```
python rgb_to_30bit.py 1023 512 255 result.txt
   ```

7. 整理TXT文件：
   ```
python txt_sorter.py input.txt output.txt
   ```

8. 修改TXT配置文件：
   ```
python modify_config_txt.py config.txt --frame-h 800 --frame-v 600 --cm-mtd 2
   ```

## crop_images.py

### 功能
批量截取文件夹下所有BMP图像的指定区域并保存为新的BMP图像，支持以下特性：
- 批量处理输入文件夹中的所有BMP图像
- 可配置截取起点坐标、宽度和高度
- 自动创建输出文件夹(如不存在)

### 参数
- `input_folder`：输入文件夹路径(包含BMP图像)
- `output_folder`：输出文件夹路径(保存截取后的图像)
- `x`：截取区域左上角X坐标
- `y`：截取区域左上角Y坐标
- `width`：截取区域宽度
- `height`：截取区域高度

### 调用说明
```
python crop_images.py 输入文件夹 输出文件夹 X坐标 Y坐标 宽度 高度
```

### 依赖
- Pillow库：用于图像处理

### 使用示例
1. 截取图像区域：
   ```
python crop_images.py src_img cropped_img 10 20 100 150
    ```
    这将从src_img文件夹中的所有BMP图像中截取从(10,20)开始的100x150区域，并保存到cropped_img文件夹中。

## jpg_to_bmp_converter.py

### 功能
将文件夹下的所有JPG图像转换为BMP格式，并按照指定规则重命名，支持以下特性：
- 批量处理输入文件夹中的所有JPG/JPEG图像
- 自动创建输出文件夹(如不存在)
- 输出文件命名规则：sfcs_加上4位数字编号

### 参数
- `input_folder`：输入文件夹路径(包含JPG图像)
- `output_folder`：输出文件夹路径(保存转换后的BMP图像)
- `--width`：可选参数，水平分辨率，只有符合该宽度的图像才会被转换
- `--height`：可选参数，垂直分辨率，只有符合该高度的图像才会被转换

### 调用说明
```
python jpg_to_bmp_converter.py 输入文件夹 输出文件夹 [--width 宽度] [--height 高度]
```

**注意：** 分辨率参数必须使用`--width`和`--height`前缀，不能直接作为位置参数传递。

### 依赖
- Pillow库：用于图像处理

### 使用示例
1. 转换所有JPG图像到BMP格式：
   ```
python jpg_to_bmp_converter.py data/Godel_ceshi bmp_output
   ```
   这将把data/Godel_ceshi文件夹中的所有JPG图像转换为BMP格式，并以sfcs_0001.bmp、sfcs_0002.bmp等命名方式保存到bmp_output文件夹中。

2. 只转换特定分辨率的JPG图像到BMP格式：
   ```
python jpg_to_bmp_converter.py data/Godel_ceshi bmp_output --width 1920 --height 1080
```

**示例 - 转换分辨率为1260x2800的JPG图像：**
```
python jpg_to_bmp_converter.py .\data\Godel_ceshi2\ .\data\Godel_1260_2800\ --width 1260 --height 2800
```
这将只把`data/Godel_ceshi2`文件夹中分辨率为1260x2800的JPG图像转换为BMP格式，并以sfcs_0001.bmp、sfcs_0002.bmp等命名方式保存到`data/Godel_1260_2800`文件夹中。

## extract_watch_faces.py

### 功能
从表盘库图像中自动识别并提取完整的圆形表盘区域，支持以下特性：
- 批量处理输入文件夹中的所有常见格式图像（JPG、PNG、BMP等）
- 使用OpenCV进行图像处理和圆形表盘识别
- 自动过滤出最大的圆形区域作为表盘
- 所有提取的表盘图像统一保存为BMP格式
- 自动创建输出文件夹(如不存在)
- 支持调试模式，便于排查识别问题

### 参数
- `input_folder`：输入文件夹路径(包含表盘库图像)
- `output_folder`：输出文件夹路径(保存提取后的表盘图像)
- `--debug`：可选参数，启用调试模式，帮助排查识别问题

### 调用说明
```
python extract_watch_faces.py 输入文件夹 输出文件夹 [--debug]```

### 依赖
- OpenCV库：用于图像处理和形状识别
- NumPy库：用于数学计算
- PIL库：用于图像操作

### 使用示例
```
python extract_watch_faces.py .\data\biaopan\gaochi\ .\data\extracted_watch_faces\
```
这将从`data/biaopan/gaochi`文件夹中的所有图像中自动识别并提取圆形表盘区域，并将提取的表盘图像保存到`data/extracted_watch_faces`文件夹中。