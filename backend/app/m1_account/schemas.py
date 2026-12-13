"""M1 帳號與設定：進出的資料格式。欄位依 docs/05-sds.md 與交接文件 M1 補齊（目前只有名稱）。"""
from pydantic import BaseModel


class TokenOut(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M1 補。"""


class MeOut(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M1 補。"""


class ListItem(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M1 補。"""

