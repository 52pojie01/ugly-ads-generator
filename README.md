# 🔥 反套路广告素材生成器 (ugly-ads-generator)

用 AI 批量生成那种「故意做得很丑但很抓眼球」的广告图——拼多多/信息流里那种土味 but 高点击率风格。

## ✨ 功能特点

- 🎨 **土味配图生成**：红黄大字报风格，超大字体，夸张价格标签
- 📝 **土味文案生成**：AI 生成夸张、洗脑、直击痛点的广告文案
- 🔄 **批量模式**：一次生成多张不同风格变体
- ⌨️ **CLI 接口**：命令行直接使用
- 🎯 **多种风格**：大红爆款、亮黄冲击、橙色能量、粉红疯狂、翠绿特价
- 📐 **多种尺寸**：正方形、横版、竖版、Banner

## 🚀 快速开始

### 安装

```bash
# 克隆项目
git clone https://github.com/52pojie01/ugly-ads-generator.git
cd ugly-ads-generator

# 安装依赖
pip install -e .

# 或者只安装依赖
pip install -r requirements.txt
```

### 命令行使用

```bash
# 生成广告图
ugly-ads generate --product '华为Mate60' --selling-points '卫星通话,昆仑玻璃,66W快充' --count 3

# 预览文案
ugly-ads preview --product 'iPhone 15' --selling-points 'A17芯片,钛金属' --count 3

# 查看可用风格
ugly-ads styles
```

### Python API 使用

```python
from ugly_ads.generator import AdGenerator

# 创建生成器
generator = AdGenerator()

# 生成广告图
paths = generator.generate(
    product="华为Mate60",
    selling_points=["卫星通话", "昆仑玻璃", "66W快充"],
    count=3,
    output_dir="output",
)

print(f"生成了 {len(paths)} 张广告图")
```

## 📁 项目结构

```
ugly-ads-generator/
├── README.md              # 项目说明
├── requirements.txt       # 依赖列表
├── setup.py               # 安装配置
├── pyproject.toml         # 项目配置
├── ugly_ads/              # 主包
│   ├── __init__.py
│   ├── cli.py             # CLI入口
│   ├── generator.py       # 核心生成逻辑
│   ├── copywriter.py      # 文案生成（模板+AI）
│   ├── image_maker.py     # 图片生成（PIL）
│   ├── styles.py          # 土味风格配置
│   └── templates/         # 文案模板
│       └── slogans.json
├── tests/                 # 测试文件
└── examples/              # 示例输出
```

## 🎨 可用风格

| 风格名称 | 描述 | 背景色 |
|---------|------|--------|
| red_hot | 大红爆款 | 大红底白字 |
| yellow_shock | 亮黄冲击 | 亮黄底黑字 |
| orange_energy | 橙色能量 | 橙色底白字 |
| pink_crazy | 粉红疯狂 | 粉红底白字 |
| green_discount | 翠绿特价 | 绿色底白字 |

## 🧪 运行测试

```bash
# 运行所有测试
python -m pytest tests/ -v

# 运行特定测试
python -m pytest tests/test_copywriter.py -v
python -m pytest tests/test_image_maker.py -v
python -m pytest tests/test_generator.py -v
python -m pytest tests/test_cli.py -v
```

## 📝 开发说明

- Python 3.10+
- 文案生成默认使用模板系统（Mock模式），可扩展接入 OpenAI API
- 图片生成使用 Pillow，支持自定义字体
- 所有模块都有完整单元测试

## 📄 许可证

MIT License
