"""M2 食材入庫：給別的功能用的窗口。別的功能只能 import 這個檔，不能 import service.py。"""
from .service import (
    get_varieties,
    match_variety,
    create_variety,
)

__all__ = ["get_varieties", "match_variety", "create_variety"]
