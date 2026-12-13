"""M7 採買與比價：這個功能全部的 API 網址。只接請求、呼叫 service.py，不放規則。

實作時加上 user = Depends(current_user)（app/shared/auth.py）取得登入的人。
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.shared.db import get_session
from . import service

router = APIRouter(prefix="/api", tags=["m7"])


# ── 7.1 建立是否採買清單 ──
@router.post("/buy-list/preview")
def preview_buy_list_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.preview_buy_list(session, user_id=None, recipe_id=None)


# ── 7.2 加入採買清單（去重） ──
@router.post("/shopping-items")
def add_to_shopping_list_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.add_to_shopping_list(session, user_id=None, items=None, from_recipe=None)

@router.get("/shopping-list")
def get_shopping_list_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.get_shopping_list(session, user_id=None)


# ── 7.3 查五家批發商（比價分組） ──
@router.post("/shopping-list/compare/{store}")
def compare_store_endpoint(store: str, session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.compare_store(session, user_id=None, store=None)

@router.post("/shopping-list/assign")
def assign_stores_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.assign_stores(session, user_id=None)


# ── 7.4 勾選已買 ──
@router.patch("/shopping-items/{item_id}")
def update_item_endpoint(item_id: int, session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.update_item(session, user_id=None, item_id=None, bought=None, store=None)


# ── 7.5 買完入庫 ──
@router.post("/shopping-list/restock")
def restock_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.restock(session, user_id=None)

