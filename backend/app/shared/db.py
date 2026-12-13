"""連資料庫、Base、get_session。第一次用到資料庫才連線，沒資料庫也能 import。"""
from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.shared import config


class Base(DeclarativeBase):
    pass


@lru_cache
def get_engine():
    return create_engine(config.DATABASE_URL, pool_pre_ping=True)


def get_session():
    session = Session(bind=get_engine())
    try:
        yield session
    finally:
        session.close()
