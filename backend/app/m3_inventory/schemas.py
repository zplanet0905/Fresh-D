"""M3 庫存與效期：進出的資料格式。欄位依 docs/05-sds.md 與交接文件 M3 補齊（目前只有名稱）。"""
from pydantic import BaseModel


class StorageEstimate(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M3 補。"""


class BatchOut(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M3 補。"""


class ReminderList(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M3 補。"""

