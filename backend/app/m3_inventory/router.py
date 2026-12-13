"""M3 庫存與效期：這個功能全部的 API 網址。只接請求、呼叫 service.py，不放規則。

實作時加上 user = Depends(current_user)（app/shared/auth.py）取得登入的人。
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.shared.db import get_session
from . import service

router = APIRouter(prefix="/api", tags=["m3"])


# ── 3.1 保存方式與效期建議 ──
@router.get("/storage/estimate")
def suggest_storage_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.suggest_storage(session, name=None, variety_id=None, storage_method=None, purchase_date=None)


# ── 3.3 我的食材 ──
@router.get("/ingredients")
def list_ingredients_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.list_ingredients(session, user_id=None)


# ── 3.4 保鮮提醒 ──
@router.get("/reminders")
def get_reminders_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.get_reminders(session, user_id=None)


# ── 3.5 已用完／改回／刪除 ──
@router.patch("/ingredients/{batch_id}")
def set_status_endpoint(batch_id: int, session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.set_status(session, user_id=None, batch_id=None, status=None)

@router.delete("/ingredients/{batch_id}")
def delete_batch_endpoint(batch_id: int, session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.delete_batch(session, user_id=None, batch_id=None)

