"""共用測試設定（票 T-1 完成）：固定日期、測試資料庫（每個測試自動回滾）、API client。"""
import os

# 必須在 import app 之前設好
os.environ.setdefault("FRESHCHEF_FIXED_TODAY", "2026-12-11")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.shared.db import get_engine


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def session():
    """每個測試一個交易，結束就回滾，不留資料。需要資料庫（CI 有；本機先 docker compose up -d）。"""
    connection = get_engine().connect()
    transaction = connection.begin()
    s = Session(bind=connection)
    try:
        yield s
    finally:
        s.close()
        transaction.rollback()
        connection.close()
