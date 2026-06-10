"""
文案生成模块测试
"""

import pytest
from ugly_ads.copywriter import Copywriter


class TestCopywriter:
    """Copywriter类测试"""

    def setup_method(self):
        """每个测试前初始化"""
        self.copywriter = Copywriter(ai_backend="mock")

    def test_generate_single(self):
        """测试生成单条文案"""
        result = self.copywriter.generate_single(
            product="华为Mate60",
            selling_points=["卫星通话", "昆仑玻璃", "66W快充"],
        )
        assert isinstance(result, dict)
        assert "headline" in result
        assert "selling_points_text" in result
        assert "urgency" in result
        assert "cta" in result
        assert "price_info" in result
        assert "华为Mate60" in result["headline"]

    def test_generate_copy_count(self):
        """测试生成指定数量的文案"""
        results = self.copywriter.generate_copy(
            product="iPhone 15",
            selling_points=["A17芯片", "钛金属"],
            count=5,
        )
        assert len(results) == 5

    def test_generate_copy_with_selling_points(self):
        """测试卖点文案包含输入的卖点"""
        sp = ["卫星通话", "昆仑玻璃"]
        results = self.copywriter.generate_copy(
            product="华为Mate60",
            selling_points=sp,
            count=1,
        )
        # 卖点文案应该包含至少一个输入的卖点
        all_sp_text = " ".join(results[0]["selling_points_text"])
        assert any(point in all_sp_text for point in sp)

    def test_price_info_structure(self):
        """测试价格信息结构"""
        results = self.copywriter.generate_copy(
            product="测试产品",
            selling_points=["卖点1"],
            count=1,
        )
        price = results[0]["price_info"]
        assert "original" in price
        assert "now" in price
        assert "discount" in price
        assert price["original"] > price["now"]

    def test_generate_copy_zero_count(self):
        """测试生成0条文案"""
        results = self.copywriter.generate_copy(
            product="测试", selling_points=["测试"], count=0
        )
        assert len(results) == 0

    def test_default_templates(self):
        """测试默认模板加载"""
        templates = self.copywriter._get_default_templates()
        assert "headline_templates" in templates
        assert "selling_point_templates" in templates
        assert len(templates["headline_templates"]) > 0

    def test_generate_copy_different_styles(self):
        """测试不同风格生成"""
        for style in ["random", "shock", "discount", "urgency"]:
            results = self.copywriter.generate_copy(
                product="测试",
                selling_points=["测试卖点"],
                count=1,
                style=style,
            )
            assert len(results) == 1
