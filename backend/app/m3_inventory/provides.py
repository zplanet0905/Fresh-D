"""M3 庫存與效期：給別的功能用的窗口。別的功能只能 import 這個檔，不能 import service.py。"""
from .service import (
    suggest_storage,
    save_storage_default,
    create_batches,
    get_remaining_batches,
    get_priority_items,
    mark_depleted,
)

__all__ = ["suggest_storage", "save_storage_default", "create_batches", "get_remaining_batches", "get_priority_items", "mark_depleted"]
