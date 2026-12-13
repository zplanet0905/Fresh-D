"""M3 庫存與效期：這個功能全部的規則。每張卡一段 `# ── 卡號 卡名 ──`。

沒寫的卡一律 raise NotImplementedError；寫完把它換成真的內容，名稱與輸入輸出不改。
規則：「今天」用 clock.today()；AI 用 ai.call_xxx(...)；用別的功能只 import 對方的 provides.py。
"""
from sqlalchemy.orm import Session  # noqa: F401
from .schemas import StorageEstimate, BatchOut, ReminderList  # noqa: F401


# ── 3.1 保存方式與效期建議（W1，交接 M3 §3.1，TC-02）──
def suggest_storage(session: Session, name: str, variety_id: int | None, storage_method: str | None, purchase_date) -> "StorageEstimate":
    raise NotImplementedError("M3 3.1 保存方式與效期建議")

def save_storage_default(session: Session, variety_id: int, storage_method: str, days: int) -> "None":
    raise NotImplementedError("M3 3.1 保存方式與效期建議")


# ── 3.2 建立批次（W1，交接 M3 §3.2）──
def create_batches(session: Session, user_id: int, items: list, source: str) -> "list[BatchOut]":
    raise NotImplementedError("M3 3.2 建立批次")


# ── 3.3 我的食材（W1，交接 M3 §3.3）──
def list_ingredients(session: Session, user_id: int) -> "list[BatchOut]":
    raise NotImplementedError("M3 3.3 我的食材")


# ── 3.4 保鮮提醒（W1，交接 M3 §3.4，TC-03）──
def get_reminders(session: Session, user_id: int) -> "ReminderList":
    raise NotImplementedError("M3 3.4 保鮮提醒")


# ── 3.5 已用完／改回／刪除（W1，交接 M3 §3.5）──
def set_status(session: Session, user_id: int, batch_id: int, status: str) -> "BatchOut":
    raise NotImplementedError("M3 3.5 已用完／改回／刪除")

def delete_batch(session: Session, user_id: int, batch_id: int) -> "None":
    raise NotImplementedError("M3 3.5 已用完／改回／刪除")

def mark_depleted(session: Session, user_id: int, batch_ids: list[int]) -> "None":
    raise NotImplementedError("M3 3.5 已用完／改回／刪除")


# ── 3.6 庫存查詢（給 M4、M7）（W1，交接 M3 §3.6）──
def get_remaining_batches(session: Session, user_id: int) -> "list[BatchOut]":
    raise NotImplementedError("M3 3.6 庫存查詢（給 M4、M7）")

def get_priority_items(session: Session, user_id: int) -> "list[BatchOut]":
    raise NotImplementedError("M3 3.6 庫存查詢（給 M4、M7）")

