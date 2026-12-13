"""「今天」只能問這裡（台北時間）。不要在別處用 date.today()、datetime.now()。

測試時設 FRESHCHEF_FIXED_TODAY=YYYY-MM-DD 就固定日期。
"""
from datetime import date, datetime
from zoneinfo import ZoneInfo

from app.shared import config

TAIPEI = ZoneInfo("Asia/Taipei")


def today() -> date:
    if config.FIXED_TODAY:
        return date.fromisoformat(config.FIXED_TODAY)
    return datetime.now(TAIPEI).date()
