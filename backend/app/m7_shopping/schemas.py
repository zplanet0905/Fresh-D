"""M7 採買與比價：進出的資料格式。欄位依 docs/05-sds.md 與交接文件 M7 補齊（目前只有名稱）。"""
from pydantic import BaseModel


class BuyListPreview(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M7 補。"""


class ShoppingList(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M7 補。"""


class ShoppingItemOut(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M7 補。"""


class StoreResult(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M7 補。"""


class Product(BaseModel):
    """TODO 欄位：依 SDS 與交接文件 M7 補。"""


# Product：每家賣場的 search() 都回這個格式（M7 7.3）

