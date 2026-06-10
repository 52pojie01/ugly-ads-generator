"""
核心生成逻辑模块
整合文案生成和图片生成的完整流程
"""

import os
from typing import Optional

from .copywriter import Copywriter
from .image_maker import ImageMaker
from .styles import IMAGE_SIZES, DEFAULT_IMAGE_SIZE


class AdGenerator:
    """反套路广告素材生成器 - 核心类"""

    def __init__(
        self,
        ai_backend: str = "mock",
        api_key: Optional[str] = None,
        font_path: Optional[str] = None,
    ):
        """
        初始化生成器
        
        Args:
            ai_backend: AI后端 ("mock", "openai", "local")
            api_key: API密钥
            font_path: 自定义字体路径
        """
        self.copywriter = Copywriter(ai_backend=ai_backend, api_key=api_key)
        self.image_maker = ImageMaker(font_path=font_path)

    def generate(
        self,
        product: str,
        selling_points: list[str],
        count: int = 1,
        output_dir: str = "output",
        size: str = DEFAULT_IMAGE_SIZE,
        prefix: str = "ad",
    ) -> list[str]:
        """
        完整生成流程：文案 → 图片
        
        Args:
            product: 产品名称
            selling_points: 卖点列表
            count: 生成数量
            output_dir: 输出目录
            size: 图片尺寸名称
            prefix: 文件名前缀
            
        Returns:
            生成的图片文件路径列表
        """
        # 第一步：生成文案
        copy_list = self.copywriter.generate_copy(
            product=product,
            selling_points=selling_points,
            count=count,
        )

        # 第二步：生成图片
        output_paths = self.image_maker.batch_create(
            copy_list=copy_list,
            output_dir=output_dir,
            prefix=prefix,
            size_name=size,
        )

        return output_paths

    def preview_copy(
        self,
        product: str,
        selling_points: list[str],
        count: int = 3,
    ) -> list[dict]:
        """
        预览生成的文案（不生成图片）
        
        Args:
            product: 产品名称
            selling_points: 卖点列表
            count: 数量
            
        Returns:
            文案数据列表
        """
        return self.copywriter.generate_copy(
            product=product,
            selling_points=selling_points,
            count=count,
        )

    def extract_product_info(self, product_input: str) -> dict:
        """
        从输入中提取产品信息
        
        Args:
            product_input: 产品名称或URL
            
        Returns:
            包含 product 和 selling_points 的字典
        """
        # 简单的URL检测
        if product_input.startswith(("http://", "https://")):
            return self._extract_from_url(product_input)
        else:
            return {"product": product_input, "selling_points": []}

    def _extract_from_url(self, url: str) -> dict:
        """
        从URL提取产品信息（模拟实现）
        实际项目中可以接入爬虫或API
        """
        # 这里是mock实现，实际项目可以接入真实数据源
        return {
            "product": "产品",
            "selling_points": ["高品质", "性价比高", "热销爆款"],
            "source_url": url,
            "note": "URL解析为模拟数据，实际使用请配置爬虫或API",
        }
