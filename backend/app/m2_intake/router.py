"""M2 食材入庫：這個功能全部的 API 網址。只接請求、呼叫 service.py，不放規則。

實作時加上 user = Depends(current_user)（app/shared/auth.py）取得登入的人。
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.shared.db import get_session
from . import service

router = APIRouter(prefix="/api", tags=["m2"])


# ── 2.0 品種建立與比對 ──
@router.get("/lists/varieties")
def get_varieties_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.get_varieties(session)


# ── 2.2 VLM 辨識 ──
@router.post("/recognitions")
def recognize_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.recognize(session, user_id=None, image_bytes=None)


# ── 2.5 確認入庫 ──
@router.post("/intake/confirm")
def confirm_intake_endpoint(session: Session = Depends(get_session)):
    # TODO 實作時：user_id 改用 Depends(current_user)，其餘參數從請求取（見 docs/05-sds.md）
    return service.confirm_intake(session, user_id=None, items=None)

