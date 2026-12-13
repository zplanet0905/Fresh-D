"""M1 帳號與設定：這個功能全部的規則。每張卡一段 `# ── 卡號 卡名 ──`。

沒寫的卡一律 raise NotImplementedError；寫完把它換成真的內容，名稱與輸入輸出不改。
規則：「今天」用 clock.today()；AI 用 ai.call_xxx(...)；用別的功能只 import 對方的 provides.py。
"""

from sqlalchemy.orm import Session  # noqa: F401
from .schemas import TokenOut, MeOut, ListItem  # noqa: F401


# ── 1.1 註冊與登入（W1，交接 M1 §1.1，TC-13）──
def register(session: Session, email: str, password: str) -> "TokenOut":
    raise NotImplementedError("M1 1.1 註冊與登入")

def login(session: Session, email: str, password: str) -> "TokenOut":
    raise NotImplementedError("M1 1.1 註冊與登入")

def get_me(session: Session, user_id: int) -> "MeOut":
    raise NotImplementedError("M1 1.1 註冊與登入")


# ── 1.2 忌口、廚具、菜系清單讀取（W1，交接 M1 §1.2）──
def list_allergens(session: Session) -> "list[ListItem]":
    raise NotImplementedError("M1 1.2 忌口、廚具、菜系清單讀取")

def list_cookware(session: Session) -> "list[ListItem]":
    raise NotImplementedError("M1 1.2 忌口、廚具、菜系清單讀取")

def list_cuisines(session: Session) -> "list[ListItem]":
    raise NotImplementedError("M1 1.2 忌口、廚具、菜系清單讀取")


# ── 1.3 我的廚具（W1，交接 M1 §1.3，TC-13）──
def get_cookware(session: Session, user_id: int) -> "list[int]":
    raise NotImplementedError("M1 1.3 我的廚具")

def set_cookware(session: Session, user_id: int, cookware_ids: list[int]) -> "list[int]":
    raise NotImplementedError("M1 1.3 我的廚具")


# ── 1.4 忌口清單（W1，交接 M1 §1.4，TC-13）──
def get_allergens(session: Session, user_id: int) -> "list[int]":
    raise NotImplementedError("M1 1.4 忌口清單")

def set_allergens(session: Session, user_id: int, allergen_ids: list[int]) -> "list[int]":
    raise NotImplementedError("M1 1.4 忌口清單")


# ── 1.5 首次登入設定（W1，交接 M1 §1.5，TC-13）──
def mark_setup_done(session: Session, user_id: int) -> "MeOut":
    raise NotImplementedError("M1 1.5 首次登入設定")

