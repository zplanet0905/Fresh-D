"""M7 採買與比價：這個功能全部的規則。每張卡一段 `# ── 卡號 卡名 ──`。

沒寫的卡一律 raise NotImplementedError；寫完把它換成真的內容，名稱與輸入輸出不改。
規則：「今天」用 clock.today()；AI 用 ai.call_xxx(...)；用別的功能只 import 對方的 provides.py。
"""
from sqlalchemy.orm import Session  # noqa: F401
from .schemas import BuyListPreview, ShoppingList, ShoppingItemOut, StoreResult, Product  # noqa: F401


# ── 7.1 建立是否採買清單（W1，交接 M7 §7.1，TC-07）──
def preview_buy_list(session: Session, user_id: int, recipe_id: int) -> "BuyListPreview":
    raise NotImplementedError("M7 7.1 建立是否採買清單")


# ── 7.2 加入採買清單（去重）（W1，交接 M7 §7.2，TC-07）──
def add_to_shopping_list(session: Session, user_id: int, items: list, from_recipe: int | None) -> "ShoppingList":
    raise NotImplementedError("M7 7.2 加入採買清單（去重）")

def get_shopping_list(session: Session, user_id: int) -> "ShoppingList":
    raise NotImplementedError("M7 7.2 加入採買清單（去重）")


# ── 7.3 查五家批發商（比價分組）（W1，交接 M7 §7.3，TC-08）──
def compare_store(session: Session, user_id: int, store: str) -> "StoreResult":
    raise NotImplementedError("M7 7.3 查五家批發商（比價分組）")

def assign_stores(session: Session, user_id: int) -> "ShoppingList":
    raise NotImplementedError("M7 7.3 查五家批發商（比價分組）")


# ── 7.4 勾選已買（W1，交接 M7 §7.4，TC-08）──
def update_item(session: Session, user_id: int, item_id: int, bought: bool | None, store: str | None) -> "ShoppingItemOut":
    raise NotImplementedError("M7 7.4 勾選已買")


# ── 7.5 買完入庫（W1，交接 M7 §7.5，TC-09）──
def restock(session: Session, user_id: int) -> "list":
    raise NotImplementedError("M7 7.5 買完入庫")

def mark_stocked(session: Session, user_id: int, shopping_item_ids: list[int]) -> "None":
    raise NotImplementedError("M7 7.5 買完入庫")

