"""M7 採買與比價：給別的功能用的窗口。別的功能只能 import 這個檔，不能 import service.py。"""
from .service import (
    mark_stocked,
    add_to_shopping_list,
)

__all__ = ["mark_stocked", "add_to_shopping_list"]
