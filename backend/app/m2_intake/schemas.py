"""M2 食材入庫：進出的資料格式。欄位依 docs/05-sds.md 與交接文件 M2 補齊（目前只有名稱）。"""
from pydantic import BaseModel


class VarietyOut(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M2 補。"""


class RecognitionOut(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M2 補。"""


class IntakeItem(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M2 補。"""


class IntakeResult(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M2 補。"""

