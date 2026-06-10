"""反套路广告素材生成器 - 安装配置"""

from setuptools import setup, find_packages

setup(
    name="ugly-ads-generator",
    version="0.1.0",
    description="用AI批量生成土味高点击率广告图",
    author="52pojie01",
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "ugly_ads": ["templates/*.json"],
    },
    python_requires=">=3.10",
    install_requires=[
        "Pillow>=10.0.0",
        "click>=8.0.0",
        "Jinja2>=3.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "ugly-ads=ugly_ads.cli:main",
        ],
    },
)
