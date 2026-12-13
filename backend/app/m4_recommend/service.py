"""M4 今日推薦：這個功能全部的規則。每張卡一段 `# ── 卡號 卡名 ──`。

沒寫的卡一律 raise NotImplementedError；寫完把它換成真的內容，名稱與輸入輸出不改。
規則：「今天」用 clock.today()；AI 用 ai.call_xxx(...)；用別的功能只 import 對方的 provides.py。
"""
from sqlalchemy.orm import Session  # noqa: F401
from .schemas import RecommendationList, RecipeOut, RecipeIngredient, CookResult  # noqa: F401


# ── 4.1 推薦今日菜色（W1，交接 M4 §4.1，TC-04）──
def recommend(session: Session, user_id: int) -> "RecommendationList":
    raise NotImplementedError("M4 4.1 推薦今日菜色")


# ── 4.2 LLM 輸出檢查與 AI 失敗備援（W1，交接 M4 §4.2，I-1～I-7）──
def check_llm_output(dishes: list, context: dict) -> "list":
    raise NotImplementedError("M4 4.2 LLM 輸出檢查與 AI 失敗備援")


# ── 4.3 看食譜與齊全判斷（W1，交接 M4 §4.3，TC-05）──
def get_recipe(session: Session, user_id: int, recipe_id: int) -> "RecipeOut":
    raise NotImplementedError("M4 4.3 看食譜與齊全判斷")

def get_recipe_ingredients(session: Session, recipe_id: int) -> "list[RecipeIngredient]":
    raise NotImplementedError("M4 4.3 看食譜與齊全判斷")

def get_missing_items(session: Session, user_id: int, recipe_id: int) -> "list[RecipeIngredient]":
    raise NotImplementedError("M4 4.3 看食譜與齊全判斷")


# ── 4.4 完成料理與庫存更新（W1，交接 M4 §4.4，TC-06）──
def cook(session: Session, user_id: int, recipe_id: int, used_batch_ids: list[int]) -> "CookResult":
    raise NotImplementedError("M4 4.4 完成料理與庫存更新")

