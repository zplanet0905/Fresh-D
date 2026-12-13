"""M2 食材入庫：這個功能全部的規則。每張卡一段 `# ── 卡號 卡名 ──`。

沒寫的卡一律 raise NotImplementedError；寫完把它換成真的內容，名稱與輸入輸出不改。
規則：「今天」用 clock.today()；AI 用 ai.call_xxx(...)；用別的功能只 import 對方的 provides.py。
"""
from sqlalchemy.orm import Session  # noqa: F401
from .schemas import VarietyOut, RecognitionOut, IntakeItem, IntakeResult  # noqa: F401


# ── 2.0 品種建立與比對（W1，交接 M2 §2.0，TC-01）──
def get_varieties(session: Session) -> "list[VarietyOut]":
    raise NotImplementedError("M2 2.0 品種建立與比對")

def match_variety(session: Session, name: str) -> "VarietyOut | None":
    raise NotImplementedError("M2 2.0 品種建立與比對")

def create_variety(session: Session, name: str, category: str) -> "VarietyOut":
    raise NotImplementedError("M2 2.0 品種建立與比對")


# ── 2.1 拍照上傳（整桌）（W1，交接 M2 §2.1，TC-11）──
def check_image(filename: str, content_type: str, size_bytes: int) -> "None":
    raise NotImplementedError("M2 2.1 拍照上傳（整桌）")


# ── 2.2 VLM 辨識（W1，交接 M2 §2.2，TC-11）──
def recognize(session: Session, user_id: int, image_bytes: bytes) -> "RecognitionOut":
    raise NotImplementedError("M2 2.2 VLM 辨識")


# ── 2.5 確認入庫（W1，交接 M2 §2.5，TC-01）──
def confirm_intake(session: Session, user_id: int, items: list[IntakeItem]) -> "IntakeResult":
    raise NotImplementedError("M2 2.5 確認入庫")

