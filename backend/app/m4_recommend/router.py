"""M4 今日推薦：這個功能全部的 API 網址。只接請求、呼叫 service.py，不放規則。

實作時加上 user = Depends(current_user)（app/shared/auth.py）取得登入的人。
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.shared.db import get_session
from . import service

router = APIRouter(prefix="/api", tags=["m4"])


# ── 4.1 推薦今日菜色 ──
@router.get("/recommendations")
def recommend_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.recommend(session, user_id=None)


# ── 4.3 看食譜與齊全判斷 ──
@router.get("/recipes/{recipe_id}")
def get_recipe_endpoint(recipe_id: int, session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.get_recipe(session, user_id=None, recipe_id=None)


# ── 4.4 完成料理與庫存更新 ──
@router.post("/recipes/{recipe_id}/cook")
def cook_endpoint(recipe_id: int, session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.cook(session, user_id=None, recipe_id=None, used_batch_ids=None)

