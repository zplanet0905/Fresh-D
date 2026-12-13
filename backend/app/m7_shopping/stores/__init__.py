"""五家賣場：一家一個檔，每個檔都有同一個函式 search(name, timeout_s=15) -> list[Product]。
加一家店＝加一個檔並登記在 STORES，不改舊的。
"""
from . import aimai, carrefour, costco, dmall, rtmart


class StoreTimeout(Exception):
    """單一賣場超過時間或連不上。M7 7.3 接住它，只標那一家失敗。"""


STORES = {
    "dmall": dmall.search,
    "rtmart": rtmart.search,
    "aimai": aimai.search,
    "costco": costco.search,
    "carrefour": carrefour.search,
}
