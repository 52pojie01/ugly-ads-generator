"""
土味广告图片生成模块
使用PIL/Pillow生成红黄大字报风格的广告图
"""

import os
import random
from typing import Optional, Tuple

from PIL import Image, ImageDraw, ImageFont

from .styles import (
    BACKGROUND_STYLES,
    FONT_SIZES,
    IMAGE_SIZES,
    DEFAULT_IMAGE_SIZE,
    STARS,
    EXPLOSIONS,
    ARROWS,
    URGENCY_LABELS,
    SALES_LABELS,
    FONT_PATHS,
    FALLBACK_FONT_SIZE,
)


class ImageMaker:
    """土味广告图片生成器"""

    def __init__(self, font_path: Optional[str] = None):
        """
        初始化图片生成器
        
        Args:
            font_path: 自定义字体路径，为None时自动查找系统中文字体
        """
        self.font_path = font_path or self._find_font()

    def _find_font(self) -> Optional[str]:
        """查找系统中可用的中文字体"""
        for path in FONT_PATHS:
            if os.path.exists(path):
                return path
        return None

    def _get_font(self, size: int) -> ImageFont.FreeTypeFont:
        """
        获取指定大小的字体
        
        Args:
            size: 字体大小
            
        Returns:
            PIL字体对象
        """
        if self.font_path and os.path.exists(self.font_path):
            try:
                return ImageFont.truetype(self.font_path, size)
            except Exception:
                pass
        # 回退到默认字体
        try:
            return ImageFont.truetype("DejaVuSans.ttf", size)
        except Exception:
            return ImageFont.load_default()

    def create_ad_image(
        self,
        copy_data: dict,
        style_name: str = "red_hot",
        size_name: str = DEFAULT_IMAGE_SIZE,
        output_path: Optional[str] = None,
    ) -> Image.Image:
        """
        生成一张土味广告图
        
        Args:
            copy_data: 文案数据（来自Copywriter生成）
            style_name: 风格名称（对应BACKGROUND_STYLES的key）
            size_name: 尺寸名称（对应IMAGE_SIZES的key）
            output_path: 输出路径，为None则不保存
            
        Returns:
            PIL Image对象
        """
        # 获取风格配置
        style = BACKGROUND_STYLES.get(style_name, BACKGROUND_STYLES["red_hot"])
        size = IMAGE_SIZES.get(size_name, IMAGE_SIZES[DEFAULT_IMAGE_SIZE])

        # 创建画布
        img = Image.new("RGB", size, style["bg_color"])
        draw = ImageDraw.Draw(img)

        # 绘制装饰边框
        self._draw_border(draw, size, style)

        # 计算布局区域
        width, height = size
        y_cursor = 30  # 从顶部开始

        # 1. 顶部装饰星星
        y_cursor = self._draw_top_decoration(draw, width, y_cursor, style)

        # 2. 主标题（超大字）
        y_cursor = self._draw_headline(
            draw, copy_data.get("headline", ""), width, y_cursor, style
        )

        # 3. 卖点区域
        y_cursor = self._draw_selling_points(
            draw, copy_data.get("selling_points_text", []), width, y_cursor, style
        )

        # 4. 价格区域（核心视觉焦点）
        y_cursor = self._draw_price_section(
            draw, copy_data.get("price_info", {}), width, y_cursor, style
        )

        # 5. 紧迫感区域
        y_cursor = self._draw_urgency(
            draw, copy_data.get("urgency", ""), width, y_cursor, style
        )

        # 6. CTA按钮
        y_cursor = self._draw_cta(
            draw, copy_data.get("cta", "立即抢购"), width, y_cursor, style
        )

        # 7. 底部装饰
        self._draw_bottom_decoration(draw, width, height, style)

        # 保存图片
        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            img.save(output_path, quality=95)

        return img

    def _draw_border(
        self, draw: ImageDraw.Draw, size: Tuple[int, int], style: dict
    ):
        """绘制装饰边框"""
        width, height = size
        border_width = 8
        border_color = style["accent_color"]
        # 外框
        draw.rectangle(
            [0, 0, width - 1, height - 1],
            outline=border_color,
            width=border_width,
        )
        # 内框装饰
        draw.rectangle(
            [10, 10, width - 11, height - 11],
            outline=border_color,
            width=3,
        )

    def _draw_top_decoration(
        self, draw: ImageDraw.Draw, width: int, y: int, style: dict
    ) -> int:
        """绘制顶部星星装饰"""
        font = self._get_font(32)
        stars_text = " ".join(random.sample(STARS, min(5, len(stars_text := STARS))))
        # 简化：直接用几个星星
        stars = "★ ✦ ★ ✦ ★"
        bbox = draw.textbbox((0, 0), stars, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        draw.text((x, y), stars, fill=style["accent_color"], font=font)
        return y + 45

    def _draw_headline(
        self, draw: ImageDraw.Draw, headline: str, width: int, y: int, style: dict
    ) -> int:
        """绘制主标题"""
        if not headline:
            return y

        font = self._get_font(FONT_SIZES["title"])

        # 自动换行处理
        lines = self._wrap_text(draw, headline, font, width - 60)
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            text_width = bbox[2] - bbox[0]
            x = (width - text_width) // 2
            # 文字阴影
            draw.text((x + 3, y + 3), line, fill=(0, 0, 0), font=font)
            # 主文字
            draw.text((x, y), line, fill=style["text_color"], font=font)
            y += bbox[3] - bbox[1] + 10

        return y + 15

    def _draw_selling_points(
        self,
        draw: ImageDraw.Draw,
        points: list,
        width: int,
        y: int,
        style: dict,
    ) -> int:
        """绘制卖点区域"""
        if not points:
            return y

        font = self._get_font(FONT_SIZES["selling_point"])
        for point in points[:3]:
            # 加箭头装饰
            text = f"➤ {point}"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            x = (width - text_width) // 2
            # 背景条
            draw.rectangle(
                [x - 10, y - 5, x + text_width + 10, y + (bbox[3] - bbox[1]) + 5],
                fill=style["accent_color"],
            )
            draw.text((x, y), text, fill=style["text_color"], font=font)
            y += bbox[3] - bbox[1] + 15

        return y + 10

    def _draw_price_section(
        self, draw: ImageDraw.Draw, price_info: dict, width: int, y: int, style: dict
    ) -> int:
        """绘制价格区域（核心：划线原价 + 爆炸现价）"""
        if not price_info:
            return y

        original_price = price_info.get("original", 0)
        now_price = price_info.get("now", 0)

        # 划线原价
        if original_price:
            font_old = self._get_font(FONT_SIZES["price_strikethrough"])
            old_text = f"原价 ¥{original_price}"
            bbox = draw.textbbox((0, 0), old_text, font=font_old)
            text_width = bbox[2] - bbox[0]
            x = (width - text_width) // 2
            draw.text((x, y), old_text, fill=style["text_color"], font=font_old)
            # 划线
            line_y = y + (bbox[3] - bbox[1]) // 2
            draw.line(
                [(x, line_y), (x + text_width, line_y)],
                fill=style["accent_color"],
                width=4,
            )
            y += bbox[3] - bbox[1] + 15

        # 现价（超大爆炸字）
        if now_price:
            font_now = self._get_font(FONT_SIZES["price_huge"])
            now_text = f"¥{now_price}"
            bbox = draw.textbbox((0, 0), now_text, font=font_now)
            text_width = bbox[2] - bbox[0]
            x = (width - text_width) // 2
            # 爆炸背景装饰
            self._draw_price_explosion(draw, x, y, text_width, bbox[3] - bbox[1], style)
            # 文字阴影
            draw.text((x + 4, y + 4), now_text, fill=(0, 0, 0), font=font_now)
            # 主价格文字
            draw.text((x, y), now_text, fill=style["price_color"], font=font_now)
            y += bbox[3] - bbox[1] + 20

        return y + 10

    def _draw_price_explosion(
        self,
        draw: ImageDraw.Draw,
        x: int,
        y: int,
        w: int,
        h: int,
        style: dict,
    ):
        """绘制价格爆炸装饰背景"""
        # 绘制爆炸效果的锯齿形背景
        cx, cy = x + w // 2, y + h // 2
        points = []
        num_points = 12
        for i in range(num_points * 2):
            angle = (i * 3.14159) / num_points
            if i % 2 == 0:
                r = max(w, h) * 0.7
            else:
                r = max(w, h) * 0.5
            px = cx + int(r * __import__("math").cos(angle))
            py = cy + int(r * 0.6 * __import__("math").sin(angle))
            points.append((px, py))
        if len(points) >= 3:
            draw.polygon(points, fill=style["accent_color"])

    def _draw_urgency(
        self, draw: ImageDraw.Draw, urgency: str, width: int, y: int, style: dict
    ) -> int:
        """绘制紧迫感区域"""
        if not urgency:
            return y

        font = self._get_font(FONT_SIZES["urgency"])
        text = f"⏰ {urgency} ⏰"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        # 背景框
        draw.rectangle(
            [x - 15, y - 8, x + text_width + 15, y + (bbox[3] - bbox[1]) + 8],
            fill=style["accent_color"],
        )
        draw.text((x, y), text, fill=(220, 20, 20), font=font)
        return y + (bbox[3] - bbox[1]) + 25

    def _draw_cta(
        self, draw: ImageDraw.Draw, cta: str, width: int, y: int, style: dict
    ) -> int:
        """绘制CTA（行动号召）按钮"""
        font = self._get_font(FONT_SIZES["subtitle"])
        bbox = draw.textbbox((0, 0), cta, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2

        # 按钮背景（圆角矩形模拟）
        padding = 20
        btn_color = (255, 50, 50) if style["bg_color"] != (220, 20, 20) else (255, 215, 0)
        draw.rounded_rectangle(
            [
                x - padding,
                y - padding // 2,
                x + text_width + padding,
                y + text_height + padding // 2,
            ],
            radius=15,
            fill=btn_color,
        )
        # 文字阴影
        draw.text((x + 2, y + 2), cta, fill=(0, 0, 0), font=font)
        draw.text((x, y), cta, fill=style["text_color"], font=font)
        return y + text_height + padding + 15

    def _draw_bottom_decoration(
        self, draw: ImageDraw.Draw, width: int, height: int, style: dict
    ):
        """绘制底部装饰"""
        font = self._get_font(28)
        # 底部滚动字幕风格
        sales_label = random.choice(SALES_LABELS).format(
            count=random.randint(1000, 99999),
            rate=random.randint(95, 99),
        )
        bbox = draw.textbbox((0, 0), sales_label, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        y = height - 50
        draw.text((x, y), sales_label, fill=style["accent_color"], font=font)

    def _wrap_text(
        self, draw: ImageDraw.Draw, text: str, font: ImageFont.FreeTypeFont, max_width: int
    ) -> list[str]:
        """
        文字自动换行
        
        Args:
            text: 原始文本
            font: 字体
            max_width: 最大宽度
            
        Returns:
            换行后的文本列表
        """
        lines = []
        current_line = ""
        for char in text:
            test_line = current_line + char
            bbox = draw.textbbox((0, 0), test_line, font=font)
            if bbox[2] - bbox[0] > max_width:
                if current_line:
                    lines.append(current_line)
                current_line = char
            else:
                current_line = test_line
        if current_line:
            lines.append(current_line)
        return lines if lines else [text]

    def batch_create(
        self,
        copy_list: list[dict],
        output_dir: str,
        prefix: str = "ad",
        size_name: str = DEFAULT_IMAGE_SIZE,
    ) -> list[str]:
        """
        批量生成广告图
        
        Args:
            copy_list: 文案数据列表
            output_dir: 输出目录
            prefix: 文件名前缀
            size_name: 尺寸名称
            
        Returns:
            生成的文件路径列表
        """
        os.makedirs(output_dir, exist_ok=True)
        style_names = list(BACKGROUND_STYLES.keys())
        output_paths = []

        for i, copy_data in enumerate(copy_list):
            style_name = style_names[i % len(style_names)]
            filename = f"{prefix}_{i + 1:03d}_{style_name}.png"
            output_path = os.path.join(output_dir, filename)
            self.create_ad_image(copy_data, style_name, size_name, output_path)
            output_paths.append(output_path)

        return output_paths
