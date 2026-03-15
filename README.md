# TextureUnpacker

TextureUnpacker 是一个用于# TextureUnpacker

TextureUnpacker 是一个用于解包 Texture Packer 生成的精灵表的工具，它可以从 .plist 文件和对应的 .png 文件中提取出各个独立的精灵图片。

## 功能特点

- 解析 .plist 文件，提取精灵的位置、大小和旋转信息
- 从对应的 .png 文件中裁剪出各个精灵
- 支持批量处理目录中的所有精灵表
- 自动处理旋转的精灵
- 简单易用的命令行界面

## 安装依赖

本工具依赖于 Python 和 Pillow 库：

1. 确保已安装 Python 3.x
2. 安装 Pillow 库：

```bash
pip install Pillow
```

## 使用方法

### 命令格式

```bash
python TextureUnpacker.py <directory or plist file>
```

### 使用示例

1. **处理单个精灵表**：
   ```bash
   python TextureUnpacker.py path/to/spritesheet.plist
   ```
   这会从 `spritesheet.plist` 和 `spritesheet.png` 中提取精灵，并保存到 `spritesheet` 目录中。

2. **批量处理目录**：
   ```bash
   python TextureUnpacker.py path/to/spritesheets/
   ```
   这会处理目录中所有的 .plist 文件，并为每个精灵表创建对应的输出目录。

## 工作原理

1. **解析 .plist 文件**：
   - 读取并解析 XML 格式的 .plist 文件
   - 提取每个精灵的位置、大小和旋转信息

2. **裁剪精灵**：
   - 打开对应的 .png 文件
   - 根据解析出的信息裁剪出每个精灵
   - 处理旋转的精灵（如果有）

3. **保存结果**：
   - 创建输出目录（如果不存在）
   - 将裁剪出的精灵保存到输出目录中

## 注意事项

- 确保 .plist 文件和对应的 .png 文件在同一目录下，且文件名相同（除了扩展名）
- 支持的 .plist 格式为 Texture Packer 生成的 XML 格式
- 输出目录会自动创建，名称与 .plist 文件相同（不含扩展名）
- 处理过程中会在控制台输出保存的精灵文件名

## 示例输出

，它可以从 .plist 文件和对应的 .png 文件中提取出各个独立的精灵图片。

## 功能特点

- 解析 .plist 文件，提取精灵的位置、大小和旋转信息
- 从对应的 .png 文件中裁剪出各个精灵
- 支持批量处理目录中的所有精灵表
- 自动处理旋转的精灵
- 简单易用的命令行界面

## 安装依赖

本工具依赖于 Python 和 Pillow 库：

1. 确保已安装 Python 3.x
2. 安装 Pillow 库：

```bash
pip install Pillow
```

## 使用方法

### 命令格式

```bash
python TextureUnpacker.py <directory or plist file>
```

### 使用示例

1. **处理单个精灵表**：
   ```bash
   python TextureUnpacker.py path/to/spritesheet.plist
   ```
   这会从 `spritesheet.plist` 和 `spritesheet.png` 中提取精灵，并保存到 `spritesheet` 目录中。

2. **批量处理目录**：
   ```bash
   python TextureUnpacker.py path/to/spritesheets/
   ```
   这会处理目录中所有的 .plist 文件，并为每个精灵表创建对应的输出目录。

## 工作原理

1. **解析 .plist 文件**：
   - 读取并解析 XML 格式的 .plist 文件
   - 提取每个精灵的位置、大小和旋转信息

2. **裁剪精灵**：
   - 打开对应的 .png 文件
   - 根据解析出的信息裁剪出每个精灵
   - 处理旋转的精灵（如果有）

3. **保存结果**：
   - 创建输出目录（如果不存在）
   - 将裁剪出的精灵保存到输出目录中

## 注意事项

- 确保 .plist 文件和对应的 .png 文件在同一目录下，且文件名相同（除了扩展名）
- 支持的 .plist 格式为 Texture Packer 生成的 XML 格式
- 输出目录会自动创建，名称与 .plist 文件相同（不含扩展名）
- 处理过程中会在控制台输出保存的精灵文件名

## 示例输出