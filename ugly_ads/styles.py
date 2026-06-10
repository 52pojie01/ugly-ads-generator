"""
土味风格配置模块
定义颜色、字体、装饰等视觉风格参数
"""

# ==================== 颜色配置 ====================

# 背景色方案（土味经典配色）
BACKGROUND_STYLES = {
    "red_hot": {
        "name": "大红爆款",
        "bg_color": (220, 20, 20),       # 大红底
        "text_color": (255, 255, 255),    # 白字
        "accent_color": (255, 215, 0),    # 金色点缀
        "price_color": (255, 255, 0),     # 黄色价格
    },
    "yellow_shock": {
        "name": "亮黄冲击",
        "bg_color": (255, 215, 0),        # 亮黄底
        "text_color": (0, 0, 0),          # 黑字
        "accent_color": (220, 20, 20),    # 红色点缀
        "price_color": (220, 20, 20),     # 红色价格
    },
    "orange_energy": {
        "name": "橙色能量",
        "bg_color": (255, 100, 0),        # 橙色底
        "text_color": (255, 255, 255),    # 白字
        "accent_color": (255, 255, 0),    # 黄色点缀
        "price_color": (255, 255, 0),     # 黄色价格
    },
    "pink_crazy": {
        "name": "粉红疯狂",
        "bg_color": (255, 20, 147),       # 粉红底
        "text_color": (255, 255, 255),    # 白字
        "accent_color": (255, 255, 0),    # 黄色点缀
        "price_color": (255, 255, 0),     # 黄色价格
    },
    "green_discount": {
        "name": "翠绿特价",
        "bg_color": (0, 180, 0),          # 绿色底
        "text_color": (255, 255, 255),    # 白字
        "accent_color": (255, 255, 0),    # 黄色点缀
        "price_color": (255, 0, 0),       # 红色价格
    },
}

# ==================== 字体大小配置 ====================

FONT_SIZES = {
    "title": 72,          # 主标题 - 超大
    "subtitle": 48,       # 副标题
    "price_huge": 96,     # 爆炸价格 - 最大
    "price_strikethrough": 36,  # 划线原价
    "urgency": 40,        # 紧迫感文字
    "selling_point": 36,  # 卖点文字
    "decoration": 28,     # 装饰文字
}

# ==================== 图片尺寸配置 ====================

IMAGE_SIZES = {
    "square": (800, 800),       # 正方形 - 信息流常用
    "landscape": (1080, 720),   # 横版
    "portrait": (720, 1080),    # 竖版 - 手机端常用
    "banner": (1200, 628),      # Banner 横幅
}

# 默认尺寸
DEFAULT_IMAGE_SIZE = "square"

# ==================== 装饰符号 ====================

# 星星装饰
STARS = ["★", "☆", "✦", "✧", "✪", "✫", "✬", "✭", "✮", "✯"]

# 爆炸/强调符号
EXPLOSIONS = ["💥", "🔥", "⚡", "💢", "❗", "‼️", "❗❗", "🔥🔥"]

# 箭头符号
ARROWS = ["➤", "➜", "→", "▶", "►", "⬇", "⬇️", "👇", "👉"]

# 紧迫感标签
URGENCY_LABELS = [
    "限时抢购",
    "最后一天",
    "抢疯了",
    "手慢无",
    "疯抢中",
    "秒杀",
    "清仓特卖",
    "工厂直销",
    "亏本甩卖",
    "错过等一年",
]

# 销量标签（随机生成用）
SALES_LABELS = [
    "已售{count}件",
    "{count}人已抢",
    "好评率{rate}%",
    "回购率{rate}%",
    "{count}人推荐",
]

# ==================== 价格配置 ====================

# 常见原价范围（用于生成划线价）
PRICE_RANGES = {
    "low": (99, 299),       # 低价商品
    "mid": (299, 999),      # 中价商品
    "high": (999, 9999),    # 高价商品
}

# 折扣幅度
DISCOUNT_LEVELS = ["1折", "2折", "3折", "4折", "5折", "半价", "买一送一", "第二件0元"]

# ==================== 默认字体路径 ====================

# 系统常见中文字体路径（按优先级排序）
FONT_PATHS = [
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
    "/usr/share/fonts/truetype/arphic/uming.ttc",
    "C:/Windows/Fonts/msyh.ttc",      # Windows 微软雅黑
    "C:/Windows/Fonts/simhei.ttf",     # Windows 黑体
    "/System/Library/Fonts/PingFang.ttc",  # macOS
]

# 备用字体大小（PIL默认字体）
FALLBACK_FONT_SIZE = 48
