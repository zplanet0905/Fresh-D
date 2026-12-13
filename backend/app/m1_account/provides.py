"""M1 帳號與設定：給別的功能用的窗口。別的功能只能 import 這個檔，不能 import service.py。"""
from .service import (
    get_allergens,
    get_cookware,
)

__all__ = ["get_allergens", "get_cookware"]
