"""Alembic 設定。資料庫連線讀 app/shared/config.py；新資料表要在這裡被 import 才會被看到。"""
from alembic import context
from sqlalchemy import create_engine

from app.shared import config
from app.shared.db import Base
# 新功能有資料表時，在下面加 import（資料庫負責）：
from app.m1_account import models as _m1  # noqa: F401
from app.m2_intake import models as _m2  # noqa: F401
from app.m3_inventory import models as _m3  # noqa: F401
from app.m4_recommend import models as _m4  # noqa: F401
from app.m7_shopping import models as _m7  # noqa: F401

target_metadata = Base.metadata


def run_migrations_offline():
    context.configure(url=config.DATABASE_URL, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    engine = create_engine(config.DATABASE_URL)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
