"""M4 今日推薦：給別的功能用的窗口。別的功能只能 import 這個檔，不能 import service.py。"""
from .service import (
    get_recipe_ingredients,
    get_missing_items,
    check_llm_output,
)

__all__ = ["get_recipe_ingredients", "get_missing_items", "check_llm_output"]
