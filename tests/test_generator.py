"""
核心生成逻辑测试
"""

import os
import tempfile
import pytest
from PIL import Image

from ugly_ads.generator import AdGenerator


class TestAdGenerator:
    """AdGenerator类测试"""

    def setup_method(self):
        """每个测试前初始化"""
        self.generator = AdGenerator(ai_backend="mock")

    def test_generate_returns_paths(self):
        """测试生成返回文件路径列表"""
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = self.generator.generate(
                product="测试产品",
                selling_points=["卖点1", "卖点2"],
                count=2,
                output_dir=tmpdir,
            )
            assert len(paths) == 2
            for path in paths:
                assert os.path.exists(path)

    def test_generate_creates_valid_images(self):
        """测试生成的图片文件有效"""
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = self.generator.generate(
                product="华为Mate60",
                selling_points=["卫星通话", "昆仑玻璃"],
                count=1,
                output_dir=tmpdir,
            )
            img = Image.open(paths[0])
            assert img.size == (800, 800)  # 默认square尺寸

    def test_generate_multiple_sizes(self):
        """测试不同尺寸生成"""
        for size in ["square", "landscape", "portrait", "banner"]:
            with tempfile.TemporaryDirectory() as tmpdir:
                paths = self.generator.generate(
                    product="测试",
                    selling_points=["测试"],
                    count=1,
                    output_dir=tmpdir,
                    size=size,
                )
                assert len(paths) == 1
                img = Image.open(paths[0])
                from ugly_ads.styles import IMAGE_SIZES

                assert img.size == IMAGE_SIZES[size]

    def test_preview_copy(self):
        """测试文案预览"""
        copies = self.generator.preview_copy(
            product="iPhone 15",
            selling_points=["A17芯片", "钛金属"],
            count=3,
        )
        assert len(copies) == 3
        for copy in copies:
            assert "headline" in copy
            assert "华为" not in copy.get("headline", "") or "iPhone" in copy.get("headline", "")

    def test_extract_product_info_from_name(self):
        """测试从产品名提取信息"""
        info = self.generator.extract_product_info("华为Mate60")
        assert info["product"] == "华为Mate60"
        assert isinstance(info["selling_points"], list)

    def test_extract_product_info_from_url(self):
        """测试从URL提取信息"""
        info = self.generator.extract_product_info("https://example.com/product/123")
        assert "product" in info
        assert "selling_points" in info
        assert "source_url" in info

    def test_generate_with_prefix(self):
        """测试自定义文件名前缀"""
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = self.generator.generate(
                product="测试",
                selling_points=["测试"],
                count=1,
                output_dir=tmpdir,
                prefix="custom",
            )
            assert "custom" in os.path.basename(paths[0])

    def test_generate_count_matches(self):
        """测试生成数量匹配"""
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = self.generator.generate(
                product="测试",
                selling_points=["测试"],
                count=5,
                output_dir=tmpdir,
            )
            assert len(paths) == 5
