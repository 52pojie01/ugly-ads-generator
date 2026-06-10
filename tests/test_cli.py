"""
CLI命令行接口测试
"""

import os
import tempfile
import pytest
from click.testing import CliRunner

from ugly_ads.cli import cli


class TestCLI:
    """CLI测试"""

    def setup_method(self):
        self.runner = CliRunner()

    def test_cli_help(self):
        """测试CLI帮助信息"""
        result = self.runner.invoke(cli, ["--help"])
        assert result.exit_code == 0
        assert "反套路广告素材生成器" in result.output

    def test_generate_command_help(self):
        """测试generate子命令帮助"""
        result = self.runner.invoke(cli, ["generate", "--help"])
        assert result.exit_code == 0
        assert "--product" in result.output
        assert "--selling-points" in result.output

    def test_preview_command(self):
        """测试preview命令"""
        result = self.runner.invoke(
            cli,
            ["preview", "--product", "测试产品", "--selling-points", "卖点1,卖点2", "--count", "2"],
        )
        assert result.exit_code == 0
        assert "文案预览" in result.output
        assert "测试产品" in result.output

    def test_styles_command(self):
        """测试styles命令"""
        result = self.runner.invoke(cli, ["styles"])
        assert result.exit_code == 0
        assert "可用风格" in result.output
        assert "red_hot" in result.output

    def test_generate_command(self):
        """测试generate命令完整执行"""
        with tempfile.TemporaryDirectory() as tmpdir:
            result = self.runner.invoke(
                cli,
                [
                    "generate",
                    "--product", "测试产品",
                    "--selling-points", "卖点1,卖点2",
                    "--count", "2",
                    "--output", tmpdir,
                ],
            )
            assert result.exit_code == 0
            assert "生成完成" in result.output
            # 检查文件是否生成
            files = os.listdir(tmpdir)
            png_files = [f for f in files if f.endswith(".png")]
            assert len(png_files) == 2

    def test_generate_missing_product(self):
        """测试缺少产品名时报错"""
        result = self.runner.invoke(
            cli, ["generate", "--selling-points", "卖点1"]
        )
        assert result.exit_code != 0

    def test_generate_missing_selling_points(self):
        """测试缺少卖点时报错"""
        result = self.runner.invoke(
            cli, ["generate", "--product", "测试"]
        )
        assert result.exit_code != 0

    def test_version(self):
        """测试版本信息"""
        result = self.runner.invoke(cli, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output
