"""
文案生成模块
支持模板生成和AI生成两种模式
"""

import json
import random
import os
from typing import Optional

# 尝试导入 jinja2
try:
    from jinja2 import Template
    HAS_JINJA2 = True
except ImportError:
    HAS_JINJA2 = False


class Copywriter:
    """土味文案生成器"""

    def __init__(self, ai_backend: str = "mock", api_key: Optional[str] = None):
        """
        初始化文案生成器
        
        Args:
            ai_backend: AI后端类型 ("mock", "openai", "local")
            api_key: API密钥（仅AI模式需要）
        """
        self.ai_backend = ai_backend
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY", "")
        self.templates = self._load_templates()

    def _load_templates(self) -> dict:
        """加载文案模板"""
        template_path = os.path.join(
            os.path.dirname(__file__), "templates", "slogans.json"
        )
        try:
            with open(template_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return self._get_default_templates()

    def _get_default_templates(self) -> dict:
        """内置默认模板（当模板文件不存在时使用）"""
        return {
            "headline_templates": [
                "震惊！{product}竟然只要{price}！",
                "{product}大降价！原价{original_price}现在只要{price}！",
                "疯了！{product}直降{discount}！手慢无！",
            ],
            "selling_point_templates": [
                "【{point}】不是梦！",
                "拥有{point}，告别平庸！",
            ],
            "urgency_templates": [
                "限时{hours}小时！过期恢复原价！",
                "仅剩{count}件！卖完即止！",
            ],
            "cta_templates": [
                "立即抢购>>>",
                "点击购买→→→",
            ],
            "price_combos": [
                {"original": 599, "now": 99, "discount": "1.7折"},
                {"original": 399, "now": 59, "discount": "1.5折"},
            ],
        }

    def generate_copy(
        self,
        product: str,
        selling_points: list[str],
        count: int = 1,
        style: str = "random",
    ) -> list[dict]:
        """
        生成土味广告文案
        
        Args:
            product: 产品名称
            selling_points: 卖点列表
            count: 生成数量
            style: 风格 ("random", "shock", "discount", "urgency")
            
        Returns:
            文案列表，每条包含 headline, selling_points_text, urgency, cta, price_info
        """
        if self.ai_backend == "mock":
            return self._generate_mock(product, selling_points, count, style)
        elif self.ai_backend == "openai":
            return self._generate_openai(product, selling_points, count)
        else:
            return self._generate_mock(product, selling_points, count, style)

    def _generate_mock(
        self, product: str, selling_points: list[str], count: int, style: str
    ) -> list[dict]:
        """使用模板生成文案（Mock模式）"""
        results = []
        for i in range(count):
            # 随机选择价格组合
            price_combo = random.choice(self.templates["price_combos"])

            # 生成标题
            headline_template = random.choice(self.templates["headline_templates"])
            headline = headline_template.format(
                product=product,
                price=f"¥{price_combo['now']}",
                original_price=f"¥{price_combo['original']}",
                discount=price_combo["discount"],
            )

            # 生成卖点文案
            sp_texts = []
            for sp in selling_points[:3]:  # 最多3个卖点
                sp_template = random.choice(self.templates["selling_point_templates"])
                sp_texts.append(sp_template.format(point=sp))

            # 生成紧迫感文案
            urgency_template = random.choice(self.templates["urgency_templates"])
            urgency = urgency_template.format(
                hours=random.choice([2, 4, 6, 12, 24]),
                count=random.choice([10, 20, 50, 100, 199]),
                discount=random.choice([10, 20, 30, 50]),
                gift_value=random.choice([99, 199, 299]),
            )

            # CTA
            cta = random.choice(self.templates["cta_templates"])

            results.append(
                {
                    "headline": headline,
                    "selling_points_text": sp_texts,
                    "urgency": urgency,
                    "cta": cta,
                    "price_info": price_combo,
                    "product": product,
                }
            )
        return results

    def _generate_openai(
        self, product: str, selling_points: list[str], count: int
    ) -> list[dict]:
        """
        使用OpenAI API生成文案（需要API密钥）
        这是一个预留接口，实际使用需要配置API
        """
        try:
            import openai

            client = openai.OpenAI(api_key=self.api_key)
            prompt = f"""请为以下产品生成{count}条土味广告文案，要求夸张、洗脑、直击痛点：
产品：{product}
卖点：{', '.join(selling_points)}

请返回JSON格式，包含：headline(标题), selling_points_text(卖点文案列表), urgency(紧迫感文案), cta(行动号召)"""

            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.9,
            )

            # 解析返回的JSON
            import json

            content = response.choices[0].message.content
            # 尝试提取JSON部分
            start = content.find("[")
            end = content.rfind("]") + 1
            if start != -1 and end > start:
                results = json.loads(content[start:end])
                return results[:count]
            else:
                # 回退到mock模式
                return self._generate_mock(product, selling_points, count, "random")

        except Exception:
            # 出错时回退到mock模式
            return self._generate_mock(product, selling_points, count, "random")

    def generate_single(self, product: str, selling_points: list[str]) -> dict:
        """生成单条文案"""
        results = self.generate_copy(product, selling_points, count=1)
        return results[0] if results else {}
