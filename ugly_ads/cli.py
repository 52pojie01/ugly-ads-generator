"""
CLI命令行接口
提供命令行方式使用反套路广告素材生成器
"""

import click
import sys
import os

from .generator import AdGenerator


@click.group()
@click.version_option(version="0.1.0", prog_name="ugly-ads")
def cli():
    """🔥 反套路广告素材生成器 - 批量生成土味高点击率广告图"""
    pass


@cli.command()
@click.option("--product", "-p", required=True, help="产品名称")
@click.option(
    "--selling-points",
    "-sp",
    required=True,
    help="卖点，用逗号分隔（如：'卫星通话,昆仑玻璃,66W快充'）",
)
@click.option("--count", "-n", default=1, help="生成数量（默认1）")
@click.option(
    "--output",
    "-o",
    default="examples",
    help="输出目录（默认 examples）",
)
@click.option(
    "--size",
    "-s",
    default="square",
    type=click.Choice(["square", "landscape", "portrait", "banner"]),
    help="图片尺寸（默认 square）",
)
@click.option("--prefix", default="ad", help="文件名前缀（默认 ad）")
@click.option(
    "--font",
    default=None,
    help="自定义中文字体路径",
)
@click.option(
    "--backend",
    default="mock",
    type=click.Choice(["mock", "openai"]),
    help="文案生成后端（默认 mock）",
)
def generate(product, selling_points, count, output, size, prefix, font, backend):
    """生成土味广告素材"""
    # 解析卖点
    points = [sp.strip() for sp in selling_points.split(",") if sp.strip()]

    if not points:
        click.echo("❌ 错误：至少需要一个卖点！", err=True)
        sys.exit(1)

    click.echo(f"🔥 开始生成广告素材...")
    click.echo(f"   产品：{product}")
    click.echo(f"   卖点：{', '.join(points)}")
    click.echo(f"   数量：{count}")
    click.echo(f"   尺寸：{size}")
    click.echo(f"   输出：{output}")
    click.echo()

    # 创建生成器
    generator = AdGenerator(ai_backend=backend, font_path=font)

    # 执行生成
    try:
        paths = generator.generate(
            product=product,
            selling_points=points,
            count=count,
            output_dir=output,
            size=size,
            prefix=prefix,
        )

        click.echo(f"✅ 生成完成！共 {len(paths)} 张广告图：")
        for path in paths:
            click.echo(f"   📄 {path}")

    except Exception as e:
        click.echo(f"❌ 生成失败：{e}", err=True)
        sys.exit(1)


@cli.command()
@click.option("--product", "-p", required=True, help="产品名称")
@click.option(
    "--selling-points",
    "-sp",
    required=True,
    help="卖点，用逗号分隔",
)
@click.option("--count", "-n", default=3, help="预览数量（默认3）")
def preview(product, selling_points, count):
    """预览生成的文案（不生成图片）"""
    points = [sp.strip() for sp in selling_points.split(",") if sp.strip()]

    generator = AdGenerator()
    copies = generator.preview_copy(product=product, selling_points=points, count=count)

    click.echo(f"📝 文案预览（共 {len(copies)} 条）：\n")
    for i, copy in enumerate(copies, 1):
        click.echo(f"{'='*50}")
        click.echo(f"  变体 {i}")
        click.echo(f"{'='*50}")
        click.echo(f"  标题：{copy['headline']}")
        click.echo(f"  卖点：")
        for sp in copy["selling_points_text"]:
            click.echo(f"    • {sp}")
        click.echo(f"  紧迫感：{copy['urgency']}")
        click.echo(f"  CTA：{copy['cta']}")
        price = copy["price_info"]
        click.echo(f"  价格：原价¥{price['original']} → 现价¥{price['now']}")
        click.echo()


@cli.command()
def styles():
    """列出所有可用的风格"""
    from .styles import BACKGROUND_STYLES, IMAGE_SIZES

    click.echo("🎨 可用风格：\n")
    for key, style in BACKGROUND_STYLES.items():
        click.echo(f"  • {key}: {style['name']}")
        click.echo(f"    背景色: RGB{style['bg_color']}")

    click.echo("\n📐 可用尺寸：\n")
    for key, size in IMAGE_SIZES.items():
        click.echo(f"  • {key}: {size[0]}x{size[1]}")


def main():
    """主入口函数"""
    cli()


if __name__ == "__main__":
    main()
