"""假的 AI、假的賣場：只放這裡、只在自動化測試用。

系統執行、測試日、展示一律用真的（NFR-09）。用法：
    monkeypatch.setattr(ai, "call_llm", FakeLLM(["..."]))
"""
from app.shared.ai import AIUnavailable
from app.m7_shopping.stores import StoreTimeout


class FakeLLM:
    """依序回傳準備好的答案；answers 為 None 就模擬 AI 掛掉。"""

    def __init__(self, answers=None):
        self.answers = list(answers) if answers is not None else None
        self.calls = []

    def __call__(self, prompt, **kwargs):
        self.calls.append(prompt)
        if self.answers is None:
            raise AIUnavailable("fake: AI down")
        return self.answers.pop(0)


class FakeVLM(FakeLLM):
    def __call__(self, image_bytes, prompt):
        return super().__call__(prompt)


class FakeStore:
    """假賣場：products 為 None 就模擬逾時。"""

    def __init__(self, products=None):
        self.products = products
        self.calls = []

    def search(self, name, timeout_s=15):
        self.calls.append(name)
        if self.products is None:
            raise StoreTimeout(name)
        return list(self.products)
