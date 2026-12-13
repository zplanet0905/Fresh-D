"""Costco：即時查商品與價格。失敗時 raise StoreTimeout，不回 None。"""
from app.m7_shopping.schemas import Product


# ── 7.3 Costco ──
def search(name: str, timeout_s: int = 15) -> list[Product]:
    raise NotImplementedError("M7 7.3 Costco search")
