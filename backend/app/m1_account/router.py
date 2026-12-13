"""M1 帳號與設定：這個功能全部的 API 網址。只接請求、呼叫 service.py，不放規則。

實作時加上 user = Depends(current_user)（app/shared/auth.py）取得登入的人。
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.shared.db import get_session
from . import service

router = APIRouter(prefix="/api", tags=["m1"])


# ── 1.1 註冊與登入 ──
@router.post("/auth/register")
def register_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.register(session, email=None, password=None)

@router.post("/auth/token")
def login_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.login(session, email=None, password=None)

@router.get("/me")
def get_me_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.get_me(session, user_id=None)


# ── 1.2 忌口、廚具、菜系清單讀取 ──
@router.get("/lists/allergens")
def list_allergens_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.list_allergens(session)

@router.get("/lists/cookware")
def list_cookware_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.list_cookware(session)

@router.get("/lists/cuisines")
def list_cuisines_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.list_cuisines(session)


# ── 1.3 我的廚具 ──
@router.get("/me/cookware")
def get_cookware_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.get_cookware(session, user_id=None)

@router.put("/me/cookware")
def set_cookware_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.set_cookware(session, user_id=None, cookware_ids=None)


# ── 1.4 忌口清單 ──
@router.get("/me/allergens")
def get_allergens_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.get_allergens(session, user_id=None)

@router.put("/me/allergens")
def set_allergens_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.set_allergens(session, user_id=None, allergen_ids=None)


# ── 1.5 首次登入設定 ──
@router.post("/me/setup-done")
def mark_setup_done_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.mark_setup_done(session, user_id=None)

