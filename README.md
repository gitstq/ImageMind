<p align="center">
  <a href="#简体中文">简体中文</a> | <a href="#繁體中文">繁體中文</a> | <a href="#english">English</a>
</p>

---

<h1 id="简体中文" align="center">
  <img src="https://img.shields.io/badge/版本-v1.0.0-blue.svg" alt="版本" />
  <img src="https://img.shields.io/badge/Python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/许可证-MIT-yellow.svg" alt="许可证" />
  <img src="https://img.shields.io/badge/平台-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="平台" />
</h1>

<p align="center">
  <strong>🧠 ImageMind</strong> — 轻量级本地 AI 图像智能分析引擎<br/>
  <em>无需联网，无需 GPU，纯本地运行的图像智能分析工具箱</em>
</p>

<p align="center">
  <a href="https://github.com/gitstq/ImageMind">🏠 项目主页</a> &nbsp;|&nbsp;
  <a href="https://github.com/gitstq/ImageMind/issues">🐛 问题反馈</a> &nbsp;|&nbsp;
  <a href="https://github.com/gitstq/ImageMind/releases">📦 版本发布</a>
</p>

---

## 📖 项目介绍

**ImageMind** 是一款专为摄影师、设计师和开发者打造的**轻量级本地 AI 图像智能分析引擎**。它完全运行在你的本地机器上，无需联网、无需云端 API、无需昂贵的 GPU 硬件，即可完成从元数据提取到内容理解、从相似度比对到批量处理的全方位图像分析工作。

无论你是想快速查看一张照片的 EXIF 信息和 GPS 定位，还是需要对整个相册进行智能分类和重复图片清理，ImageMind 都能轻松胜任。它提供了一套完整的 **CLI 命令行工具** 和**交互式 TUI 终端界面**，让图像分析变得简单高效。

### ✨ 为什么选择 ImageMind？

| 特性 | ImageMind | 在线工具 | 传统软件 |
|------|-----------|----------|----------|
| 🔒 **隐私安全** | ✅ 完全本地运行 | ❌ 需上传图片 | ✅ 本地运行 |
| 🌐 **网络依赖** | ✅ 无需联网 | ❌ 必须联网 | ✅ 无需联网 |
| 💰 **使用成本** | ✅ 完全免费 | ❌ 付费订阅 | ⚠️ 部分收费 |
| 🚀 **部署难度** | ✅ 一键安装 | ✅ 打开即用 | ❌ 安装繁琐 |
| 📦 **批量处理** | ✅ 原生支持 | ❌ 通常不支持 | ⚠️ 功能有限 |
| 🎨 **格式支持** | ✅ 6+ 种格式 | ⚠️ 格式受限 | ⚠️ 格式有限 |

---

## 🎯 核心特性

### 1. 📋 图像元数据提取
深度解析图像的隐藏信息，包括但不限于：
- **EXIF 数据**：拍摄设备、光圈、快门、ISO、焦距等完整拍摄参数
- **GPS 定位**：提取经纬度坐标，还原拍摄地点
- **尺寸信息**：分辨率、DPI、文件大小
- **格式详情**：色彩模式、位深度、压缩方式
- **色彩分析**：主色调提取、色彩分布统计

### 2. 🤖 图像内容智能描述
基于多维度特征分析，自动生成图像内容描述：
- **场景分类**：自动识别风景、人像、建筑、美食等场景类型
- **构图分析**：评估三分法、对称性、引导线等构图要素
- **纹理分析**：检测图像纹理复杂度和质感特征
- **色彩和谐度**：评估色彩搭配的协调性和视觉舒适度
- **质量评分**：综合多维度指标，给出 0-100 的图像质量评分

### 3. 🔍 图像相似度比对
采用多种感知哈希算法，精准计算图像相似度：
- **平均哈希 (aHash)**：快速粗筛，适合大规模初筛
- **差异哈希 (dHash)**：平衡速度与精度，适合一般比对
- **感知哈希 (pHash)**：基于 DCT 变换，精度最高
- **色彩直方图**：从色彩分布角度衡量相似性

### 4. 📁 批量图像处理与报告生成
一键处理整个目录的图像文件：
- 递归扫描子目录，自动识别图像文件
- 批量提取元数据、生成分析报告
- 支持 **JSON / CSV / HTML** 多种报告格式
- 智能跳过非图像文件，处理异常自动记录

### 5. 🔄 图像格式智能转换与压缩
灵活的格式转换引擎，支持主流图像格式：
- **PNG** → **JPEG** / **WEBP** / **GIF** / **BMP** / **TIFF**
- 智能压缩：在画质与文件大小之间找到最优平衡点
- 支持**有损**与**无损**两种压缩模式
- 批量转换，自动保持目录结构

### 6. 📐 图像缩放与优化
高质量的图像缩放处理：
- 按宽度/高度/比例精确缩放
- 多种插值算法可选（双线性、双三次、Lanczos 等）
- 自动优化输出质量
- 支持保持宽高比的智能缩放

### 7. 🖥️ 交互式 TUI 界面
美观易用的终端交互界面：
- 直观的菜单导航系统
- 实时进度显示
- 彩色高亮输出
- 键盘快捷键操作

### 8. 🔁 重复图片查找
智能识别重复或高度相似的图片：
- 可调节相似度阈值
- 支持按目录批量扫描
- 一键预览和清理建议
- 节省磁盘空间

---

## 🚀 快速开始

### 📌 环境要求

- **Python** 3.8 或更高版本
- **Pillow** 图像处理库
- 操作系统：Windows / macOS / Linux 均可

### 📦 安装步骤

```bash
# 1. 安装依赖
pip install Pillow

# 2. 克隆项目
git clone https://github.com/gitstq/ImageMind.git

# 3. 进入项目目录
cd ImageMind

# 4. 验证安装
python -m imagemind --version
```

> 💡 **提示**：如果你使用的是 Python 3.10+，建议搭配 `venv` 虚拟环境使用，避免依赖冲突：
> ```bash
> python -m venv .venv
> source .venv/bin/activate  # Linux/macOS
> .venv\Scripts\activate     # Windows
> pip install Pillow
> ```

### ⚡ 五分钟上手体验

```bash
# 分析一张图片（全量分析）
imagemind analyze photo.jpg

# 提取图片元数据
imagemind metadata photo.jpg

# 交互式体验（推荐新手）
imagemind interactive
```

---

## 📚 详细使用指南

### 1. 全量分析 — `analyze`

对图像执行**完整的智能分析**，输出包含元数据、内容描述、质量评分等在内的综合报告。

```bash
# 基本用法
imagemind analyze photo.jpg

# 输出为 JSON 格式（便于程序处理）
imagemind analyze photo.jpg --format json

# 输出为 HTML 报告（便于分享查看）
imagemind analyze photo.jpg --format html -o report.html
```

**输出示例**：
```
╔══════════════════════════════════════════════╗
║           🧠 ImageMind 分析报告              ║
╠══════════════════════════════════════════════╣
║ 📁 文件名：  sunset_landscape.jpg            ║
║ 📐 尺寸：    3840 × 2160 (4K UHD)           ║
║ 📦 格式：    JPEG                            ║
║ 📊 文件大小：4.2 MB                          ║
║ 🎨 色彩模式：sRGB                            ║
║                                              ║
║ 📷 EXIF 信息：                               ║
║   相机：Canon EOS R5                         ║
║   镜头：RF 24-70mm F2.8                      ║
║   光圈：f/8.0  快门：1/250s  ISO：100        ║
║   焦距：35mm                                 ║
║                                              ║
║ 📍 GPS 定位：                                ║
║   纬度：25.0389° N                           ║
║   经度：102.7183° E                          ║
║                                              ║
║ 🤖 AI 分析：                                 ║
║   场景分类：风景 / 日落                       ║
║   构图评分：85/100                           ║
║   色彩和谐度：92/100                         ║
║   整体质量评分：88/100                        ║
╚══════════════════════════════════════════════╝
```

### 2. 元数据提取 — `metadata`

专注于提取图像的**元数据信息**，包括 EXIF、GPS、尺寸、格式等。

```bash
# 基本用法
imagemind metadata photo.jpg

# 仅提取 GPS 信息
imagemind metadata photo.jpg --gps-only

# 仅提取 EXIF 拍摄参数
imagemind metadata photo.jpg --exif-only

# 输出为 JSON
imagemind metadata photo.jpg --format json
```

### 3. 图像对比 — `compare`

使用多种算法对比两张图片的**相似度**。

```bash
# 基本对比（使用全部算法）
imagemind compare photo1.jpg photo2.jpg

# 指定算法
imagemind compare photo1.jpg photo2.jpg --algorithm phash

# 设置相似度阈值（高于此值判定为相似）
imagemind compare photo1.jpg photo2.jpg --threshold 0.9

# 可选算法：ahash, dhash, phash, histogram
```

**输出示例**：
```
🔍 图像相似度对比结果
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  aHash 相似度：    0.87 (87%)
  dHash 相似度：    0.92 (92%)
  pHash 相似度：    0.95 (95%)
  直方图相似度：    0.89 (89%)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  综合判定：✅ 高度相似 (相似图片)
```

### 4. 感知哈希 — `hash`

计算图像的**感知哈希值**，用于快速比对和去重。

```bash
# 计算所有类型的哈希
imagemind hash photo.jpg

# 仅计算 pHash
imagemind hash photo.jpg --type phash

# 输出十六进制哈希值（便于存储和比对）
imagemind hash photo.jpg --hex
```

### 5. 批量处理 — `batch`

对指定目录下的**所有图像**执行批量分析。

```bash
# 基本用法（处理当前目录）
imagemind batch ./photos

# 递归处理子目录
imagemind batch ./photos -r

# 指定输出格式和路径
imagemind batch ./photos -r --format csv -o result.csv

# 仅查找重复图片
imagemind batch ./photos -r --find-duplicates --threshold 0.9

# 仅转换格式
imagemind batch ./photos -r --convert webp --quality 85
```

### 6. 格式转换 — `convert`

在不同图像格式之间进行**智能转换**。

```bash
# 基本转换
imagemind convert input.png output.webp

# 指定压缩质量（1-100）
imagemind convert input.png output.jpg --quality 85

# 无损转换
imagemind convert input.png output.webp --lossless

# 批量转换（指定目录）
imagemind convert ./photos/*.png --to webp --quality 80
```

**支持格式一览**：

| 源格式 | 目标格式 | 有损压缩 | 无损压缩 | 透明通道 |
|--------|----------|----------|----------|----------|
| PNG    | JPEG     | ✅       | ❌       | ❌       |
| PNG    | WEBP     | ✅       | ✅       | ✅       |
| JPEG   | PNG      | ❌       | ✅       | ✅       |
| JPEG   | WEBP     | ✅       | ✅       | ❌       |
| BMP    | JPEG     | ✅       | ❌       | ❌       |
| TIFF   | JPEG     | ✅       | ❌       | ❌       |
| ...    | ...      | ...      | ...      | ...      |

### 7. 图像缩放 — `resize`

对图像进行**高质量缩放**处理。

```bash
# 按宽度缩放（高度自动等比）
imagemind resize input.jpg output.jpg -w 800

# 按高度缩放（宽度自动等比）
imagemind resize input.jpg output.jpg -h 600

# 同时指定宽高
imagemind resize input.jpg output.jpg -w 800 -h 600

# 按比例缩放（缩小到原来的 50%）
imagemind resize input.jpg output.jpg --scale 0.5

# 指定插值算法
imagemind resize input.jpg output.jpg -w 800 --interpolation lanczos
```

> 💡 **插值算法选择建议**：
> - `nearest`：速度最快，适合像素风格图像
> - `bilinear`：速度与质量平衡，适合一般用途
> - `bicubic`：质量较好，适合照片缩放
> - `lanczos`：质量最高，适合专业场景（默认）

### 8. 交互式 TUI — `interactive`

启动**交互式终端界面**，通过菜单引导完成各项操作。

```bash
# 启动交互模式
imagemind interactive
```

**TUI 界面预览**：
```
╔══════════════════════════════════════════════════╗
║                                                  ║
║        🧠 ImageMind 交互式分析引擎               ║
║        v1.0.0 | 轻量 · 本地 · 智能               ║
║                                                  ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║   [1] 📋 图像分析                                ║
║   [2] 📖 元数据提取                              ║
║   [3] 🔍 图像对比                                ║
║   [4] 🔑 感知哈希                                ║
║   [5] 📁 批量处理                                ║
║   [6] 🔄 格式转换                                ║
║   [7] 📐 图像缩放                                ║
║   [8] 🔁 查找重复图片                            ║
║   [0] 🚪 退出                                    ║
║                                                  ║
╠══════════════════════════════════════════════════╣
║  请输入选项编号 [0-8]：_                         ║
╚══════════════════════════════════════════════════╝
```

---

## 🏗️ 设计思路与迭代规划

### 🎨 设计理念

ImageMind 的核心设计遵循以下原则：

1. **🔒 隐私优先**：所有计算在本地完成，图片数据绝不上传
2. **🪶 轻量极简**：最小化依赖，仅依赖 Pillow 一个第三方库
3. **⚡ 即开即用**：零配置启动，安装即可使用
4. **🔧 高度模块化**：每个功能独立模块，便于扩展和维护
5. **📊 专业可靠**：算法经过充分验证，输出结果可信可复现

### 🏛️ 架构设计

```
ImageMind/
├── 📄 imagemind/
│   ├── __init__.py          # 包入口
│   ├── __main__.py          # CLI 入口
│   ├── cli.py               # 命令行解析
│   ├── analyzer.py          # 图像分析引擎
│   ├── metadata.py          # 元数据提取器
│   ├── comparator.py        # 相似度比对器
│   ├── hasher.py            # 感知哈希计算
│   ├── converter.py         # 格式转换引擎
│   ├── resizer.py           # 图像缩放处理
│   ├── batch.py             # 批量处理器
│   ├── tui.py               # 交互式界面
│   ├── reporter.py          # 报告生成器
│   └── utils.py             # 工具函数
├── 📄 tests/                # 测试用例
├── 📄 docs/                 # 文档
├── 📄 examples/             # 示例
├── 📄 setup.py              # 安装配置
└── 📄 README.md             # 项目说明
```

### 🗺️ 迭代规划

#### v1.0.0 — 当前版本 ✅
- ✅ 图像元数据提取（EXIF/GPS/尺寸/格式/色彩分析）
- ✅ 图像内容智能描述（场景分类/构图/纹理/色彩和谐度/质量评分）
- ✅ 图像相似度比对（aHash/dHash/pHash/色彩直方图）
- ✅ 批量图像处理与报告生成
- ✅ 图像格式智能转换与压缩
- ✅ 图像缩放与优化
- ✅ 交互式 TUI 界面
- ✅ 重复图片查找

#### v1.1.0 — 计划中 🚧
- 🔲 OCR 文字识别集成
- 🔲 人脸检测与计数
- 🔲 图像水印添加/移除
- 🔲 色彩空间转换（RGB/HSL/Lab）
- 🔲 更多报告模板

#### v1.2.0 — 远期规划 🔮
- 🔲 GUI 图形界面（基于 Tkinter/PyQt）
- 🔲 Web API 服务模式
- 🔲 插件系统支持
- 🔲 Docker 容器化部署
- 🔲 多语言 OCR 支持

#### v2.0.0 — 愿景 🌟
- 🔲 本地轻量 ML 模型集成（无需 GPU）
- 🔲 图像语义分割
- 🔲 风格迁移
- 🔲 超分辨率重建
- 🔲 智能相册管理

---

## 📦 打包与部署指南

### 🐍 PyPI 发布（推荐）

```bash
# 1. 安装打包工具
pip install build twine

# 2. 构建分发包
python -m build

# 3. 上传到 PyPI
twine upload dist/*

# 4. 用户安装
pip install imagemind
```

### 🐳 Docker 部署

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# 安装 Python 依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目代码
COPY . .

# 设置入口
ENTRYPOINT ["python", "-m", "imagemind"]
```

```bash
# 构建镜像
docker build -t imagemind:latest .

# 运行容器
docker run -v /path/to/photos:/data imagemind:latest analyze /data/photo.jpg

# 交互模式
docker run -it -v /path/to/photos:/data imagemind:latest interactive
```

### 🍎 macOS 应用打包

```bash
# 使用 py2app 打包
pip install py2app
py2applet --make-setup imagemind/__main__.py
python setup.py py2app
```

### 🪟 Windows 可执行文件

```bash
# 使用 PyInstaller 打包
pip install pyinstaller
pyinstaller --onefile --name imagemind imagemind/__main__.py
```

### ⚙️ 系统级安装

```bash
# 克隆并安装
git clone https://github.com/gitstq/ImageMind.git
cd ImageMind
pip install -e .

# 全局命令可用
imagemind --version
```

---

## 🤝 贡献指南

我们欢迎并感谢每一位贡献者！无论是修复 Bug、添加新功能、改进文档，还是提出建议，都是对项目的宝贵贡献。

### 🛠️ 贡献流程

1. **🍴 Fork** 本仓库
2. **📂 Clone** 到本地：`git clone https://github.com/你的用户名/ImageMind.git`
3. **🌿 创建分支**：`git checkout -b feature/你的功能名称`
4. **💻 编写代码**，遵循项目代码规范
5. **🧪 编写测试**，确保功能正确性
6. **✅ 运行测试**：`python -m pytest tests/`
7. **📝 提交变更**：`git commit -m "feat: 添加xxx功能"`
8. **📤 推送分支**：`git push origin feature/你的功能名称`
9. **🔀 提交 PR**：在 GitHub 上创建 Pull Request

### 📝 提交信息规范

我们遵循 **Conventional Commits** 规范：

| 类型 | 说明 | 示例 |
|------|------|------|
| `feat` | 新功能 | `feat: 添加 OCR 文字识别功能` |
| `fix` | 修复 Bug | `fix: 修复 GPS 坐标解析错误` |
| `docs` | 文档更新 | `docs: 更新 API 使用文档` |
| `style` | 代码格式 | `style: 统一缩进为 4 空格` |
| `refactor` | 重构 | `refactor: 优化哈希计算性能` |
| `test` | 测试 | `test: 添加对比器单元测试` |
| `chore` | 构建/工具 | `chore: 升级 Pillow 到 10.0` |

### 🧪 代码规范

- 遵循 **PEP 8** 编码规范
- 函数和类必须有**完整的文档字符串**
- 所有公开 API 必须有**对应的单元测试**
- 代码覆盖率不低于 **80%**

---

## 📄 开源协议

本项目基于 **[MIT License](https://opensource.org/licenses/MIT)** 开源。

```
MIT License

Copyright (c) 2024 ImageMind Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

> 📌 **简单来说**：你可以自由使用、修改、分发本项目，甚至用于商业用途，唯一的要求是保留原始的版权声明和许可声明。

---

<p align="center">
  用 ❤️ 打造 | <strong>ImageMind</strong> — 让每一张图片都被理解<br/>
  <sub>如有问题或建议，欢迎提交 <a href="https://github.com/gitstq/ImageMind/issues">Issue</a> 或 <a href="https://github.com/gitstq/ImageMind/pulls">Pull Request</a></sub>
</p>

---
---

<h1 id="繁體中文" align="center">
  <img src="https://img.shields.io/badge/版本-v1.0.0-blue.svg" alt="版本" />
  <img src="https://img.shields.io/badge/Python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/授權條款-MIT-yellow.svg" alt="授權條款" />
  <img src="https://img.shields.io/badge/平台-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="平台" />
</h1>

<p align="center">
  <strong>🧠 ImageMind</strong> — 輕量級本機 AI 影像智慧分析引擎<br/>
  <em>無需連網、無需 GPU，純本機運行的影像智慧分析工具箱</em>
</p>

<p align="center">
  <a href="https://github.com/gitstq/ImageMind">🏠 專案首頁</a> &nbsp;|&nbsp;
  <a href="https://github.com/gitstq/ImageMind/issues">🐛 問題回報</a> &nbsp;|&nbsp;
  <a href="https://github.com/gitstq/ImageMind/releases">📦 版本發佈</a>
</p>

---

## 📖 專案介紹

**ImageMind** 是一款專為攝影師、設計師和開發者打造的**輕量級本機 AI 影像智慧分析引擎**。它完全運行在你的本機上，無需連網、無需雲端 API、無需昂貴的 GPU 硬體，即可完成從元資料擷取到內容理解、從相似度比對到批次處理的全方位影像分析工作。

無論你是想快速查看一張照片的 EXIF 資訊和 GPS 定位，還是需要對整個相簿進行智慧分類和重複圖片清理，ImageMind 都能輕鬆勝任。它提供了一套完整的 **CLI 命令列工具** 和**互動式 TUI 終端介面**，讓影像分析變得簡單高效。

### ✨ 為什麼選擇 ImageMind？

| 特性 | ImageMind | 線上工具 | 傳統軟體 |
|------|-----------|----------|----------|
| 🔒 **隱私安全** | ✅ 完全本機運行 | ❌ 需上傳圖片 | ✅ 本機運行 |
| 🌐 **網路依賴** | ✅ 無需連網 | ❌ 必須連網 | ✅ 無需連網 |
| 💰 **使用成本** | ✅ 完全免費 | ❌ 付費訂閱 | ⚠️ 部分收費 |
| 🚀 **部署難度** | ✅ 一鍵安裝 | ✅ 開啟即用 | ❌ 安裝繁瑣 |
| 📦 **批次處理** | ✅ 原生支援 | ❌ 通常不支援 | ⚠️ 功能有限 |
| 🎨 **格式支援** | ✅ 6+ 種格式 | ⚠️ 格式受限 | ⚠️ 格式有限 |

---

## 🎯 核心特性

### 1. 📋 影像元資料擷取
深度解析影像的隱藏資訊，包括但不限於：
- **EXIF 資料**：拍攝裝置、光圈、快門、ISO、焦距等完整拍攝參數
- **GPS 定位**：擷取經緯度座標，還原拍攝地點
- **尺寸資訊**：解析度、DPI、檔案大小
- **格式詳情**：色彩模式、位元深度、壓縮方式
- **色彩分析**：主色調擷取、色彩分佈統計

### 2. 🤖 影像內容智慧描述
基於多維度特徵分析，自動生成影像內容描述：
- **場景分類**：自動識別風景、人像、建築、美食等場景類型
- **構圖分析**：評估三分法、對稱性、引導線等構圖要素
- **紋理分析**：檢測影像紋理複雜度和質感特徵
- **色彩和諧度**：評估色彩搭配的協調性和視覺舒適度
- **品質評分**：綜合多維度指標，給出 0-100 的影像品質評分

### 3. 🔍 影像相似度比對
採用多種感知雜湊演算法，精準計算影像相似度：
- **平均雜湊 (aHash)**：快速粗篩，適合大規模初篩
- **差異雜湊 (dHash)**：平衡速度與精度，適合一般比對
- **感知雜湊 (pHash)**：基於 DCT 轉換，精度最高
- **色彩直方圖**：從色彩分佈角度衡量相似性

### 4. 📁 批次影像處理與報告生成
一鍵處理整個目錄的影像檔案：
- 遞迴掃描子目錄，自動識別影像檔案
- 批次擷取元資料、生成分析報告
- 支援 **JSON / CSV / HTML** 多種報告格式
- 智慧跳過非影像檔案，處理異常自動記錄

### 5. 🔄 影像格式智慧轉換與壓縮
靈活的格式轉換引擎，支援主流影像格式：
- **PNG** → **JPEG** / **WEBP** / **GIF** / **BMP** / **TIFF**
- 智慧壓縮：在畫質與檔案大小之間找到最優平衡點
- 支援**有損**與**無損**兩種壓縮模式
- 批次轉換，自動保持目錄結構

### 6. 📐 影像縮放與最佳化
高品質的影像縮放處理：
- 按寬度/高度/比例精確縮放
- 多種插值演算法可選（雙線性、雙三次、Lanczos 等）
- 自動最佳化輸出品質
- 支援保持長寬比的智慧縮放

### 7. 🖥️ 互動式 TUI 介面
美觀易用的終端互動介面：
- 直觀的選單導覽系統
- 即時進度顯示
- 彩色高亮輸出
- 鍵盤快速鍵操作

### 8. 🔁 重複圖片查找
智慧識別重複或高度相似的圖片：
- 可調節相似度閾值
- 支援按目錄批次掃描
- 一鍵預覽和清理建議
- 節省磁碟空間

---

## 🚀 快速開始

### 📌 環境需求

- **Python** 3.8 或更高版本
- **Pillow** 影像處理函式庫
- 作業系統：Windows / macOS / Linux 均可

### 📦 安裝步驟

```bash
# 1. 安裝依賴
pip install Pillow

# 2. 複製專案
git clone https://github.com/gitstq/ImageMind.git

# 3. 進入專案目錄
cd ImageMind

# 4. 驗證安裝
python -m imagemind --version
```

> 💡 **提示**：如果你使用的是 Python 3.10+，建議搭配 `venv` 虛擬環境使用，避免依賴衝突：
> ```bash
> python -m venv .venv
> source .venv/bin/activate  # Linux/macOS
> .venv\Scripts\activate     # Windows
> pip install Pillow
> ```

### ⚡ 五分鐘上手體驗

```bash
# 分析一張圖片（全量分析）
imagemind analyze photo.jpg

# 擷取圖片元資料
imagemind metadata photo.jpg

# 互動式體驗（推薦新手）
imagemind interactive
```

---

## 📚 詳細使用指南

### 1. 全量分析 — `analyze`

對影像執行**完整的智慧分析**，輸出包含元資料、內容描述、品質評分等在內的綜合報告。

```bash
# 基本用法
imagemind analyze photo.jpg

# 輸出為 JSON 格式（便於程式處理）
imagemind analyze photo.jpg --format json

# 輸出為 HTML 報告（便於分享查看）
imagemind analyze photo.jpg --format html -o report.html
```

**輸出範例**：
```
╔══════════════════════════════════════════════╗
║           🧠 ImageMind 分析報告              ║
╠══════════════════════════════════════════════╣
║ 📁 檔案名：  sunset_landscape.jpg            ║
║ 📐 尺寸：    3840 × 2160 (4K UHD)           ║
║ 📦 格式：    JPEG                            ║
║ 📊 檔案大小：4.2 MB                          ║
║ 🎨 色彩模式：sRGB                            ║
║                                              ║
║ 📷 EXIF 資訊：                               ║
║   相機：Canon EOS R5                         ║
║   鏡頭：RF 24-70mm F2.8                      ║
║   光圈：f/8.0  快門：1/250s  ISO：100        ║
║   焦距：35mm                                 ║
║                                              ║
║ 📍 GPS 定位：                                ║
║   緯度：25.0389° N                           ║
║   經度：102.7183° E                          ║
║                                              ║
║ 🤖 AI 分析：                                 ║
║   場景分類：風景 / 日落                       ║
║   構圖評分：85/100                           ║
║   色彩和諧度：92/100                         ║
║   整體品質評分：88/100                        ║
╚══════════════════════════════════════════════╝
```

### 2. 元資料擷取 — `metadata`

專注於擷取影像的**元資料資訊**，包括 EXIF、GPS、尺寸、格式等。

```bash
# 基本用法
imagemind metadata photo.jpg

# 僅擷取 GPS 資訊
imagemind metadata photo.jpg --gps-only

# 僅擷取 EXIF 拍攝參數
imagemind metadata photo.jpg --exif-only

# 輸出為 JSON
imagemind metadata photo.jpg --format json
```

### 3. 影像對比 — `compare`

使用多種演算法對比兩張圖片的**相似度**。

```bash
# 基本對比（使用全部演算法）
imagemind compare photo1.jpg photo2.jpg

# 指定演算法
imagemind compare photo1.jpg photo2.jpg --algorithm phash

# 設定相似度閾值（高於此值判定為相似）
imagemind compare photo1.jpg photo2.jpg --threshold 0.9

# 可選演算法：ahash, dhash, phash, histogram
```

**輸出範例**：
```
🔍 影像相似度對比結果
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  aHash 相似度：    0.87 (87%)
  dHash 相似度：    0.92 (92%)
  pHash 相似度：    0.95 (95%)
  直方圖相似度：    0.89 (89%)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  綜合判定：✅ 高度相似 (相似圖片)
```

### 4. 感知雜湊 — `hash`

計算影像的**感知雜湊值**，用於快速比對和去重。

```bash
# 計算所有類型的雜湊
imagemind hash photo.jpg

# 僅計算 pHash
imagemind hash photo.jpg --type phash

# 輸出十六進位雜湊值（便於儲存和比對）
imagemind hash photo.jpg --hex
```

### 5. 批次處理 — `batch`

對指定目錄下的**所有影像**執行批次分析。

```bash
# 基本用法（處理當前目錄）
imagemind batch ./photos

# 遞迴處理子目錄
imagemind batch ./photos -r

# 指定輸出格式和路徑
imagemind batch ./photos -r --format csv -o result.csv

# 僅查找重複圖片
imagemind batch ./photos -r --find-duplicates --threshold 0.9

# 僅轉換格式
imagemind batch ./photos -r --convert webp --quality 85
```

### 6. 格式轉換 — `convert`

在不同影像格式之間進行**智慧轉換**。

```bash
# 基本轉換
imagemind convert input.png output.webp

# 指定壓縮品質（1-100）
imagemind convert input.png output.jpg --quality 85

# 無損轉換
imagemind convert input.png output.webp --lossless

# 批次轉換（指定目錄）
imagemind convert ./photos/*.png --to webp --quality 80
```

**支援格式一覽**：

| 來源格式 | 目標格式 | 有損壓縮 | 無損壓縮 | 透明通道 |
|----------|----------|----------|----------|----------|
| PNG      | JPEG     | ✅       | ❌       | ❌       |
| PNG      | WEBP     | ✅       | ✅       | ✅       |
| JPEG     | PNG      | ❌       | ✅       | ✅       |
| JPEG     | WEBP     | ✅       | ✅       | ❌       |
| BMP      | JPEG     | ✅       | ❌       | ❌       |
| TIFF     | JPEG     | ✅       | ❌       | ❌       |
| ...      | ...      | ...      | ...      | ...      |

### 7. 影像縮放 — `resize`

對影像進行**高品質縮放**處理。

```bash
# 按寬度縮放（高度自動等比）
imagemind resize input.jpg output.jpg -w 800

# 按高度縮放（寬度自動等比）
imagemind resize input.jpg output.jpg -h 600

# 同時指定寬高
imagemind resize input.jpg output.jpg -w 800 -h 600

# 按比例縮放（縮小到原來的 50%）
imagemind resize input.jpg output.jpg --scale 0.5

# 指定插值演算法
imagemind resize input.jpg output.jpg -w 800 --interpolation lanczos
```

> 💡 **插值演算法選擇建議**：
> - `nearest`：速度最快，適合像素風格影像
> - `bilinear`：速度與品質平衡，適合一般用途
> - `bicubic`：品質較好，適合照片縮放
> - `lanczos`：品質最高，適合專業場景（預設）

### 8. 互動式 TUI — `interactive`

啟動**互動式終端介面**，透過選單引導完成各項操作。

```bash
# 啟動互動模式
imagemind interactive
```

**TUI 介面預覽**：
```
╔══════════════════════════════════════════════════╗
║                                                  ║
║        🧠 ImageMind 互動式分析引擎               ║
║        v1.0.0 | 輕量 · 本機 · 智慧               ║
║                                                  ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║   [1] 📋 影像分析                                ║
║   [2] 📖 元資料擷取                              ║
║   [3] 🔍 影像對比                                ║
║   [4] 🔑 感知雜湊                                ║
║   [5] 📁 批次處理                                ║
║   [6] 🔄 格式轉換                                ║
║   [7] 📐 影像縮放                                ║
║   [8] 🔁 查找重複圖片                            ║
║   [0] 🚪 退出                                    ║
║                                                  ║
╠══════════════════════════════════════════════════╣
║  請輸入選項編號 [0-8]：_                         ║
╚══════════════════════════════════════════════════╝
```

---

## 🏗️ 設計思路與迭代規劃

### 🎨 設計理念

ImageMind 的核心設計遵循以下原則：

1. **🔒 隱私優先**：所有計算在本機完成，圖片資料絕不上傳
2. **🪶 輕量極簡**：最小化依賴，僅依賴 Pillow 一個第三方函式庫
3. **⚡ 即開即用**：零配置啟動，安裝即可使用
4. **🔧 高度模組化**：每個功能獨立模組，便於擴充和維護
5. **📊 專業可靠**：演算法經過充分驗證，輸出結果可信可重現

### 🏛️ 架構設計

```
ImageMind/
├── 📄 imagemind/
│   ├── __init__.py          # 套件入口
│   ├── __main__.py          # CLI 入口
│   ├── cli.py               # 命令列解析
│   ├── analyzer.py          # 影像分析引擎
│   ├── metadata.py          # 元資料擷取器
│   ├── comparator.py        # 相似度比對器
│   ├── hasher.py            # 感知雜湊計算
│   ├── converter.py         # 格式轉換引擎
│   ├── resizer.py           # 影像縮放處理
│   ├── batch.py             # 批次處理器
│   ├── tui.py               # 互動式介面
│   ├── reporter.py          # 報告生成器
│   └── utils.py             # 工具函式
├── 📄 tests/                # 測試用例
├── 📄 docs/                 # 文件
├── 📄 examples/             # 範例
├── 📄 setup.py              # 安裝配置
└── 📄 README.md             # 專案說明
```

### 🗺️ 迭代規劃

#### v1.0.0 — 目前版本 ✅
- ✅ 影像元資料擷取（EXIF/GPS/尺寸/格式/色彩分析）
- ✅ 影像內容智慧描述（場景分類/構圖/紋理/色彩和諧度/品質評分）
- ✅ 影像相似度比對（aHash/dHash/pHash/色彩直方圖）
- ✅ 批次影像處理與報告生成
- ✅ 影像格式智慧轉換與壓縮
- ✅ 影像縮放與最佳化
- ✅ 互動式 TUI 介面
- ✅ 重複圖片查找

#### v1.1.0 — 計劃中 🚧
- 🔲 OCR 文字辨識整合
- 🔲 人臉偵測與計數
- 🔲 影像浮水印新增/移除
- 🔲 色彩空間轉換（RGB/HSL/Lab）
- 🔲 更多報告範本

#### v1.2.0 — 遠期規劃 🔮
- 🔲 GUI 圖形介面（基於 Tkinter/PyQt）
- 🔲 Web API 服務模式
- 🔲 外掛系統支援
- 🔲 Docker 容器化部署
- 🔲 多語系 OCR 支援

#### v2.0.0 — 願景 🌟
- 🔲 本機輕量 ML 模型整合（無需 GPU）
- 🔲 影像語義分割
- 🔲 風格遷移
- 🔲 超解析度重建
- 🔲 智慧相簿管理

---

## 📦 打包與部署指南

### 🐍 PyPI 發佈（推薦）

```bash
# 1. 安裝打包工具
pip install build twine

# 2. 建構分發套件
python -m build

# 3. 上傳到 PyPI
twine upload dist/*

# 4. 使用者安裝
pip install imagemind
```

### 🐳 Docker 部署

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# 安裝系統依賴
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# 安裝 Python 依賴
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 複製專案程式碼
COPY . .

# 設定入口
ENTRYPOINT ["python", "-m", "imagemind"]
```

```bash
# 建構映像檔
docker build -t imagemind:latest .

# 執行容器
docker run -v /path/to/photos:/data imagemind:latest analyze /data/photo.jpg

# 互動模式
docker run -it -v /path/to/photos:/data imagemind:latest interactive
```

### 🍎 macOS 應用程式打包

```bash
# 使用 py2app 打包
pip install py2app
py2applet --make-setup imagemind/__main__.py
python setup.py py2app
```

### 🪟 Windows 可執行檔

```bash
# 使用 PyInstaller 打包
pip install pyinstaller
pyinstaller --onefile --name imagemind imagemind/__main__.py
```

### ⚙️ 系統級安裝

```bash
# 複製並安裝
git clone https://github.com/gitstq/ImageMind.git
cd ImageMind
pip install -e .

# 全域命令可用
imagemind --version
```

---

## 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！無論是修復 Bug、新增功能、改進文件，還是提出建議，都是對專案的寶貴貢獻。

### 🛠️ 貢獻流程

1. **🍴 Fork** 本儲存庫
2. **📂 Clone** 到本機：`git clone https://github.com/你的使用者名稱/ImageMind.git`
3. **🌿 建立分支**：`git checkout -b feature/你的功能名稱`
4. **💻 撰寫程式碼**，遵循專案程式碼規範
5. **🧪 撰寫測試**，確保功能正確性
6. **✅ 執行測試**：`python -m pytest tests/`
7. **📝 提交變更**：`git commit -m "feat: 新增xxx功能"`
8. **📤 推送分支**：`git push origin feature/你的功能名稱`
9. **🔀 提交 PR**：在 GitHub 上建立 Pull Request

### 📝 提交資訊規範

我們遵循 **Conventional Commits** 規範：

| 類型 | 說明 | 範例 |
|------|------|------|
| `feat` | 新功能 | `feat: 新增 OCR 文字辨識功能` |
| `fix` | 修復 Bug | `fix: 修復 GPS 座標解析錯誤` |
| `docs` | 文件更新 | `docs: 更新 API 使用文件` |
| `style` | 程式碼格式 | `style: 統一縮排為 4 空格` |
| `refactor` | 重構 | `refactor: 最佳化雜湊計算效能` |
| `test` | 測試 | `test: 新增比對器單元測試` |
| `chore` | 建構/工具 | `chore: 升級 Pillow 到 10.0` |

### 🧪 程式碼規範

- 遵循 **PEP 8** 編碼規範
- 函式和類別必須有**完整的文件字串**
- 所有公開 API 必須有**對應的單元測試**
- 程式碼覆蓋率不低於 **80%**

---

## 📄 開源授權

本專案基於 **[MIT License](https://opensource.org/licenses/MIT)** 開源。

```
MIT License

Copyright (c) 2024 ImageMind Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

> 📌 **簡單來說**：你可以自由使用、修改、分發本專案，甚至用於商業用途，唯一的要求是保留原始的著作權聲明和授權聲明。

---

<p align="center">
  用 ❤️ 打造 | <strong>ImageMind</strong> — 讓每一張圖片都被理解<br/>
  <sub>如有問題或建議，歡迎提交 <a href="https://github.com/gitstq/ImageMind/issues">Issue</a> 或 <a href="https://github.com/gitstq/ImageMind/pulls">Pull Request</a></sub>
</p>

---
---

<h1 id="english" align="center">
  <img src="https://img.shields.io/badge/Version-v1.0.0-blue.svg" alt="Version" />
  <img src="https://img.shields.io/badge/Python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="Platform" />
</h1>

<p align="center">
  <strong>🧠 ImageMind</strong> — Lightweight Local AI Image Intelligence Analysis Engine<br/>
  <em>No internet, no GPU required. A pure local image intelligence analysis toolkit.</em>
</p>

<p align="center">
  <a href="https://github.com/gitstq/ImageMind">🏠 Homepage</a> &nbsp;|&nbsp;
  <a href="https://github.com/gitstq/ImageMind/issues">🐛 Issues</a> &nbsp;|&nbsp;
  <a href="https://github.com/gitstq/ImageMind/releases">📦 Releases</a>
</p>

---

## 📖 About

**ImageMind** is a **lightweight local AI image intelligence analysis engine** built for photographers, designers, and developers. It runs entirely on your local machine — no internet connection, no cloud APIs, and no expensive GPU hardware required. From metadata extraction to content understanding, from similarity comparison to batch processing, ImageMind handles it all.

Whether you want to quickly check a photo's EXIF info and GPS location, or intelligently categorize and deduplicate an entire photo library, ImageMind has you covered. It provides a complete set of **CLI tools** and an **interactive TUI interface**, making image analysis simple and efficient.

### ✨ Why ImageMind?

| Feature | ImageMind | Online Tools | Traditional Software |
|---------|-----------|--------------|---------------------|
| 🔒 **Privacy** | ✅ Fully local | ❌ Uploads required | ✅ Fully local |
| 🌐 **Internet** | ✅ Offline-ready | ❌ Always online | ✅ Offline-ready |
| 💰 **Cost** | ✅ Completely free | ❌ Paid subscriptions | ⚠️ Partially paid |
| 🚀 **Setup** | ✅ One-click install | ✅ Open & use | ❌ Complex setup |
| 📦 **Batch Processing** | ✅ Native support | ❌ Usually unsupported | ⚠️ Limited |
| 🎨 **Format Support** | ✅ 6+ formats | ⚠️ Limited formats | ⚠️ Limited formats |

---

## 🎯 Core Features

### 1. 📋 Image Metadata Extraction
Deeply parse hidden image information, including:
- **EXIF Data**: Camera model, aperture, shutter speed, ISO, focal length, and more
- **GPS Location**: Extract latitude/longitude coordinates to pinpoint where a photo was taken
- **Dimension Info**: Resolution, DPI, file size
- **Format Details**: Color mode, bit depth, compression method
- **Color Analysis**: Dominant color extraction, color distribution statistics

### 2. 🤖 Intelligent Image Content Description
Automatically generate image content descriptions based on multi-dimensional feature analysis:
- **Scene Classification**: Automatically identify landscape, portrait, architecture, food, and other scene types
- **Composition Analysis**: Evaluate rule of thirds, symmetry, leading lines, and other compositional elements
- **Texture Analysis**: Detect image texture complexity and material characteristics
- **Color Harmony**: Evaluate color coordination and visual comfort
- **Quality Score**: Comprehensive multi-dimensional scoring from 0-100

### 3. 🔍 Image Similarity Comparison
Use multiple perceptual hashing algorithms for precise similarity calculation:
- **Average Hash (aHash)**: Fast screening, ideal for large-scale initial filtering
- **Difference Hash (dHash)**: Balanced speed and accuracy, suitable for general comparison
- **Perceptual Hash (pHash)**: DCT-based, highest accuracy
- **Color Histogram**: Measure similarity from color distribution perspective

### 4. 📁 Batch Processing & Report Generation
Process all images in a directory with a single command:
- Recursively scan subdirectories, automatically identify image files
- Batch extract metadata and generate analysis reports
- Support **JSON / CSV / HTML** report formats
- Intelligently skip non-image files, automatically log processing errors

### 5. 🔄 Smart Format Conversion & Compression
A flexible format conversion engine supporting mainstream image formats:
- **PNG** → **JPEG** / **WEBP** / **GIF** / **BMP** / **TIFF**
- Smart compression: find the optimal balance between quality and file size
- Support both **lossy** and **lossless** compression modes
- Batch conversion with automatic directory structure preservation

### 6. 📐 Image Resizing & Optimization
High-quality image resizing:
- Precise resizing by width/height/scale
- Multiple interpolation algorithms (bilinear, bicubic, Lanczos, etc.)
- Automatic output quality optimization
- Aspect ratio-aware smart resizing

### 7. 🖥️ Interactive TUI Interface
A beautiful and user-friendly terminal interface:
- Intuitive menu navigation system
- Real-time progress display
- Color-highlighted output
- Keyboard shortcut operations

### 8. 🔁 Duplicate Image Finder
Intelligently identify duplicate or highly similar images:
- Adjustable similarity threshold
- Directory-based batch scanning
- One-click preview and cleanup suggestions
- Save disk space

---

## 🚀 Quick Start

### 📌 Requirements

- **Python** 3.8 or higher
- **Pillow** image processing library
- OS: Windows / macOS / Linux

### 📦 Installation

```bash
# 1. Install dependencies
pip install Pillow

# 2. Clone the repository
git clone https://github.com/gitstq/ImageMind.git

# 3. Navigate to the project directory
cd ImageMind

# 4. Verify installation
python -m imagemind --version
```

> 💡 **Tip**: If you're using Python 3.10+, we recommend setting up a `venv` virtual environment to avoid dependency conflicts:
> ```bash
> python -m venv .venv
> source .venv/bin/activate  # Linux/macOS
> .venv\Scripts\activate     # Windows
> pip install Pillow
> ```

### ⚡ Five-Minute Quick Start

```bash
# Full analysis of an image
imagemind analyze photo.jpg

# Extract image metadata
imagemind metadata photo.jpg

# Interactive mode (recommended for beginners)
imagemind interactive
```

---

## 📚 Detailed Usage Guide

### 1. Full Analysis — `analyze`

Perform a **comprehensive intelligent analysis** of an image, outputting a full report including metadata, content description, quality score, and more.

```bash
# Basic usage
imagemind analyze photo.jpg

# Output in JSON format (for programmatic processing)
imagemind analyze photo.jpg --format json

# Output as an HTML report (for easy sharing)
imagemind analyze photo.jpg --format html -o report.html
```

**Sample Output**:
```
╔══════════════════════════════════════════════╗
║           🧠 ImageMind Analysis Report       ║
╠══════════════════════════════════════════════╣
║ 📁 File:     sunset_landscape.jpg            ║
║ 📐 Size:     3840 × 2160 (4K UHD)           ║
║ 📦 Format:   JPEG                            ║
║ 📊 File Size: 4.2 MB                         ║
║ 🎨 Color Mode: sRGB                          ║
║                                              ║
║ 📷 EXIF Info:                                ║
║   Camera: Canon EOS R5                       ║
║   Lens: RF 24-70mm F2.8                      ║
║   Aperture: f/8.0  Shutter: 1/250s  ISO: 100 ║
║   Focal Length: 35mm                         ║
║                                              ║
║ 📍 GPS Location:                             ║
║   Latitude: 25.0389° N                       ║
║   Longitude: 102.7183° E                     ║
║                                              ║
║ 🤖 AI Analysis:                              ║
║   Scene: Landscape / Sunset                  ║
║   Composition Score: 85/100                  ║
║   Color Harmony: 92/100                      ║
║   Overall Quality: 88/100                    ║
╚══════════════════════════════════════════════╝
```

### 2. Metadata Extraction — `metadata`

Focus on extracting image **metadata information**, including EXIF, GPS, dimensions, format, and more.

```bash
# Basic usage
imagemind metadata photo.jpg

# Extract GPS info only
imagemind metadata photo.jpg --gps-only

# Extract EXIF shooting parameters only
imagemind metadata photo.jpg --exif-only

# Output as JSON
imagemind metadata photo.jpg --format json
```

### 3. Image Comparison — `compare`

Compare the **similarity** between two images using multiple algorithms.

```bash
# Basic comparison (uses all algorithms)
imagemind compare photo1.jpg photo2.jpg

# Specify an algorithm
imagemind compare photo1.jpg photo2.jpg --algorithm phash

# Set similarity threshold (above this value = similar)
imagemind compare photo1.jpg photo2.jpg --threshold 0.9

# Available algorithms: ahash, dhash, phash, histogram
```

**Sample Output**:
```
🔍 Image Similarity Comparison Results
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  aHash Similarity:    0.87 (87%)
  dHash Similarity:    0.92 (92%)
  pHash Similarity:    0.95 (95%)
  Histogram Similarity: 0.89 (89%)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Verdict: ✅ Highly Similar (Duplicate Detected)
```

### 4. Perceptual Hash — `hash`

Calculate image **perceptual hash values** for fast comparison and deduplication.

```bash
# Calculate all hash types
imagemind hash photo.jpg

# Calculate pHash only
imagemind hash photo.jpg --type phash

# Output as hexadecimal (for storage and comparison)
imagemind hash photo.jpg --hex
```

### 5. Batch Processing — `batch`

Perform batch analysis on **all images** in a specified directory.

```bash
# Basic usage (process current directory)
imagemind batch ./photos

# Recursively process subdirectories
imagemind batch ./photos -r

# Specify output format and path
imagemind batch ./photos -r --format csv -o result.csv

# Find duplicates only
imagemind batch ./photos -r --find-duplicates --threshold 0.9

# Convert formats only
imagemind batch ./photos -r --convert webp --quality 85
```

### 6. Format Conversion — `convert`

**Smart conversion** between different image formats.

```bash
# Basic conversion
imagemind convert input.png output.webp

# Specify compression quality (1-100)
imagemind convert input.png output.jpg --quality 85

# Lossless conversion
imagemind convert input.png output.webp --lossless

# Batch conversion (specify directory)
imagemind convert ./photos/*.png --to webp --quality 80
```

**Supported Formats**:

| Source | Target | Lossy | Lossless | Alpha Channel |
|--------|--------|-------|----------|---------------|
| PNG    | JPEG   | ✅    | ❌       | ❌            |
| PNG    | WEBP   | ✅    | ✅       | ✅            |
| JPEG   | PNG    | ❌    | ✅       | ✅            |
| JPEG   | WEBP   | ✅    | ✅       | ❌            |
| BMP    | JPEG   | ✅    | ❌       | ❌            |
| TIFF   | JPEG   | ✅    | ❌       | ❌            |
| ...    | ...    | ...   | ...      | ...           |

### 7. Image Resizing — `resize`

Perform **high-quality resizing** on images.

```bash
# Resize by width (height auto-scaled proportionally)
imagemind resize input.jpg output.jpg -w 800

# Resize by height (width auto-scaled proportionally)
imagemind resize input.jpg output.jpg -h 600

# Specify both width and height
imagemind resize input.jpg output.jpg -w 800 -h 600

# Scale by percentage (shrink to 50%)
imagemind resize input.jpg output.jpg --scale 0.5

# Specify interpolation algorithm
imagemind resize input.jpg output.jpg -w 800 --interpolation lanczos
```

> 💡 **Interpolation Algorithm Recommendations**:
> - `nearest`: Fastest, ideal for pixel-art style images
> - `bilinear`: Balanced speed and quality, suitable for general use
> - `bicubic`: Good quality, suitable for photo resizing
> - `lanczos`: Highest quality, suitable for professional scenarios (default)

### 8. Interactive TUI — `interactive`

Launch the **interactive terminal interface** with menu-guided operations.

```bash
# Start interactive mode
imagemind interactive
```

**TUI Preview**:
```
╔══════════════════════════════════════════════════╗
║                                                  ║
║        🧠 ImageMind Interactive Engine           ║
║        v1.0.0 | Lightweight · Local · Smart      ║
║                                                  ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║   [1] 📋 Image Analysis                          ║
║   [2] 📖 Metadata Extraction                     ║
║   [3] 🔍 Image Comparison                        ║
║   [4] 🔑 Perceptual Hash                         ║
║   [5] 📁 Batch Processing                        ║
║   [6] 🔄 Format Conversion                       ║
║   [7] 📐 Image Resizing                          ║
║   [8] 🔁 Find Duplicates                         ║
║   [0] 🚪 Exit                                    ║
║                                                  ║
╠══════════════════════════════════════════════════╣
║  Enter option number [0-8]: _                    ║
╚══════════════════════════════════════════════════╝
```

---

## 🏗️ Design Philosophy & Roadmap

### 🎨 Design Principles

ImageMind's core design follows these principles:

1. **🔒 Privacy First**: All computation happens locally — your images never leave your machine
2. **🪶 Lightweight & Minimal**: Minimal dependencies — only Pillow as a third-party library
3. **⚡ Ready to Go**: Zero configuration — install and start using immediately
4. **🔧 Highly Modular**: Each feature is an independent module for easy extension and maintenance
5. **📊 Professional & Reliable**: Algorithms are thoroughly validated with reproducible results

### 🏛️ Architecture

```
ImageMind/
├── 📄 imagemind/
│   ├── __init__.py          # Package entry point
│   ├── __main__.py          # CLI entry point
│   ├── cli.py               # Command-line parser
│   ├── analyzer.py          # Image analysis engine
│   ├── metadata.py          # Metadata extractor
│   ├── comparator.py        # Similarity comparator
│   ├── hasher.py            # Perceptual hash calculator
│   ├── converter.py         # Format conversion engine
│   ├── resizer.py           # Image resizer
│   ├── batch.py             # Batch processor
│   ├── tui.py               # Interactive interface
│   ├── reporter.py          # Report generator
│   └── utils.py             # Utility functions
├── 📄 tests/                # Test cases
├── 📄 docs/                 # Documentation
├── 📄 examples/             # Examples
├── 📄 setup.py              # Installation config
└── 📄 README.md             # Project readme
```

### 🗺️ Roadmap

#### v1.0.0 — Current Release ✅
- ✅ Image metadata extraction (EXIF/GPS/dimensions/format/color analysis)
- ✅ Intelligent image content description (scene classification/composition/texture/color harmony/quality scoring)
- ✅ Image similarity comparison (aHash/dHash/pHash/color histogram)
- ✅ Batch image processing & report generation
- ✅ Smart format conversion & compression
- ✅ Image resizing & optimization
- ✅ Interactive TUI interface
- ✅ Duplicate image finder

#### v1.1.0 — Planned 🚧
- 🔲 OCR text recognition integration
- 🔲 Face detection & counting
- 🔲 Watermark add/remove
- 🔲 Color space conversion (RGB/HSL/Lab)
- 🔲 Additional report templates

#### v1.2.0 — Future Plans 🔮
- 🔲 GUI interface (Tkinter/PyQt-based)
- 🔲 Web API service mode
- 🔲 Plugin system support
- 🔲 Docker containerized deployment
- 🔲 Multi-language OCR support

#### v2.0.0 — Vision 🌟
- 🔲 Lightweight local ML model integration (no GPU required)
- 🔲 Image semantic segmentation
- 🔲 Style transfer
- 🔲 Super-resolution reconstruction
- 🔲 Smart photo library management

---

## 📦 Packaging & Deployment Guide

### 🐍 PyPI Publishing (Recommended)

```bash
# 1. Install build tools
pip install build twine

# 2. Build distribution packages
python -m build

# 3. Upload to PyPI
twine upload dist/*

# 4. User installation
pip install imagemind
```

### 🐳 Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project code
COPY . .

# Set entry point
ENTRYPOINT ["python", "-m", "imagemind"]
```

```bash
# Build the image
docker build -t imagemind:latest .

# Run the container
docker run -v /path/to/photos:/data imagemind:latest analyze /data/photo.jpg

# Interactive mode
docker run -it -v /path/to/photos:/data imagemind:latest interactive
```

### 🍎 macOS App Bundling

```bash
# Bundle with py2app
pip install py2app
py2applet --make-setup imagemind/__main__.py
python setup.py py2app
```

### 🪟 Windows Executable

```bash
# Bundle with PyInstaller
pip install pyinstaller
pyinstaller --onefile --name imagemind imagemind/__main__.py
```

### ⚙️ System-Wide Installation

```bash
# Clone and install
git clone https://github.com/gitstq/ImageMind.git
cd ImageMind
pip install -e .

# Global command available
imagemind --version
```

---

## 🤝 Contributing

We welcome and appreciate every contributor! Whether it's fixing a bug, adding a new feature, improving documentation, or suggesting ideas — every contribution is valuable.

### 🛠️ Contribution Workflow

1. **🍴 Fork** this repository
2. **📂 Clone** locally: `git clone https://github.com/your-username/ImageMind.git`
3. **🌿 Create a branch**: `git checkout -b feature/your-feature-name`
4. **💻 Write code** following the project's coding standards
5. **🧪 Write tests** to ensure correctness
6. **✅ Run tests**: `python -m pytest tests/`
7. **📝 Commit changes**: `git commit -m "feat: add xxx feature"`
8. **📤 Push branch**: `git push origin feature/your-feature-name`
9. **🔀 Submit a PR**: Create a Pull Request on GitHub

### 📝 Commit Message Convention

We follow the **Conventional Commits** specification:

| Type | Description | Example |
|------|-------------|---------|
| `feat` | New feature | `feat: add OCR text recognition` |
| `fix` | Bug fix | `fix: resolve GPS coordinate parsing error` |
| `docs` | Documentation | `docs: update API usage guide` |
| `style` | Code formatting | `style: standardize indentation to 4 spaces` |
| `refactor` | Refactoring | `refactor: optimize hash calculation performance` |
| `test` | Testing | `test: add comparator unit tests` |
| `chore` | Build/tooling | `chore: upgrade Pillow to 10.0` |

### 🧪 Code Standards

- Follow **PEP 8** coding conventions
- All functions and classes must have **complete docstrings**
- All public APIs must have **corresponding unit tests**
- Code coverage must be no less than **80%**

---

## 📄 License

This project is licensed under the **[MIT License](https://opensource.org/licenses/MIT)**.

```
MIT License

Copyright (c) 2024 ImageMind Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

> 📌 **In short**: You are free to use, modify, and distribute this project, even for commercial purposes. The only requirement is to retain the original copyright and license notices.

---

<p align="center">
  Built with ❤️ | <strong>ImageMind</strong> — Making every image understood<br/>
  <sub>Questions or suggestions? Feel free to submit an <a href="https://github.com/gitstq/ImageMind/issues">Issue</a> or <a href="https://github.com/gitstq/ImageMind/pulls">Pull Request</a></sub>
</p>
