"""讀 .env。全專案只有這個檔可以碰 os.environ。"""
import os

DATABASE_URL = os.environ.get(
    "FRESHCHEF_DATABASE_URL",
    "postgresql+psycopg://freshchef:freshchef@localhost:5432/freshchef",
)
JWT_SECRET = os.environ.get("FRESHCHEF_JWT_SECRET", "")
VLM_API_KEY = os.environ.get("FRESHCHEF_VLM_API_KEY", "")
LLM_API_KEY = os.environ.get("FRESHCHEF_LLM_API_KEY", "")
FIXED_TODAY = os.environ.get("FRESHCHEF_FIXED_TODAY", "")  # 只有測試會設
