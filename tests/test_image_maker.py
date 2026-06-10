"""
图片生成模块测试
"""

import os
import tempfile
import pytest
from PIL import Image

from ugly_ads.image_maker import ImageMaker
from ugly_ads.styles import BACKGROUND_STYLES, IMAGE_SIZES


class TestImageMaker:
    """ImageMaker类测试"""

    def setup_method(self):
        """每个测试前初始化"""
        self.maker = ImageMaker()
        self.sample_copy = {
            "headline": "震惊！测试产品竟然只要¥99！",
            "selling_points_text": ["【卫星通话】不是梦！", "拥有昆仑玻璃，告别平庸！"],
            "urgency": "限时2小时！过期恢复原价！",
            "cta": "立即抢购>>>",
            "price_info": {"original": 599, "now": 99, "discount": "1.7折"},
            "product": "测试产品",
        }

    def test_create_image_returns_pil_image(self):
        """测试返回PIL Image对象"""
        img = self.maker.create_ad_image(self.sample_copy)
        assert isinstance(img, Image.Image)

    def test_create_image_correct_size(self):
        """测试图片尺寸正确"""
        for size_name, expected_size in IMAGE_SIZES.items():
            img = self.maker.create_ad_image(self.sample_copy, size_name=size_name)
            assert img.size == expected_size

    def test_create_image_save_to_file(self):
        """测试图片保存到文件"""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = os.path.join(tmpdir, "test_ad.png")
            self.maker.create_ad_image(self.sample_copy, output_path=output_path)
            assert os.path.exists(output_path)
            # 验证是有效图片
            img = Image.open(output_path)
            assert img.format == "PNG"

    def test_all_background_styles(self):
        """测试所有背景风格都能正常生成"""
        for style_name in BACKGROUND_STYLES:
            img = self.maker.create_ad_image(self.sample_copy, style_name=style_name)
            assert isinstance(img, Image.Image)
            assert img.size == IMAGE_SIZES["square"]

    def test_batch_create(self):
        """测试批量创建"""
        copies = [self.sample_copy.copy() for _ in range(3)]
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = self.maker.batch_create(copies, tmpdir, prefix="test")
            assert len(paths) == 3
            for path in paths:
                assert os.path.exists(path)
                img = Image.open(path)
                assert img.size == IMAGE_SIZES["square"]

    def test_batch_create_different_styles(self):
        """测试批量创建使用不同风格"""
        copies = [self.sample_copy.copy() for _ in range(5)]
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = self.maker.batch_create(copies, tmpdir)
            assert len(paths) == 5
            # 文件名应该包含不同风格名
            filenames = [os.path.basename(p) for p in paths]
            # 至少应该有2种不同风格
            styles_in_names = set()
            for fn in filenames:
                for style in BACKGROUND_STYLES:
                    if style in fn:
                        styles_in_names.add(style)
            assert len(styles_in_names) >= 2

    def test_empty_headline(self):
        """测试空标题不崩溃"""
        copy_data = self.sample_copy.copy()
        copy_data["headline"] = ""
        img = self.maker.create_ad_image(copy_data)
        assert isinstance(img, Image.Image)

    def test_empty_price_info(self):
        """测试空价格信息不崩溃"""
        copy_data = self.sample_copy.copy()
        copy_data["price_info"] = {}
        img = self.maker.create_ad_image(copy_data)
        assert isinstance(img, Image.Image)

    def test_font_finding(self):
        """测试字体查找"""
        # 字体可能找到也可能找不到，但不应崩溃
        maker = ImageMaker()
        font = maker._get_font(48)
        assert font is not None

    def test_wrap_text(self):
        """测试文字换行"""
        from PIL import ImageDraw

        img = Image.new("RGB", (200, 200))
        draw = ImageDraw.Draw(img)
        font = self.maker._get_font(24)
        lines = self.maker._wrap_text(draw, "这是一段很长的测试文字用来验证换行功能", font, 100)
        assert len(lines) > 1
