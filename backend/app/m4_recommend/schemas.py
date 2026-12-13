"""M4 今日推薦：進出的資料格式。欄位依 docs/05-sds.md 與交接文件 M4 補齊（目前只有名稱）。"""
from pydantic import BaseModel


class RecommendationList(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M4 補。"""


class RecipeOut(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M4 補。"""


class RecipeIngredient(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M4 補。"""


class CookResult(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M4 補。"""

