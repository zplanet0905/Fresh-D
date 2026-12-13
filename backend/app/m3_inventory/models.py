"""M3 庫存與效期：這個功能自己的資料表。

資料表由「資料庫」負責審與產生遷移（backend/alembic/）。
用法：from app.shared.db import Base，然後 class Xxx(Base): ...
W1 資料表在票 D2a–D2d 建立。
"""
from app.shared.db import Base  # noqa: F401
