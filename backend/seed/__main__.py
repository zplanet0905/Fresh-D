"""固定清單、種子食譜、測試帳號。可重複執行（已存在就跳過）。資料庫負責。

用法（在 backend/ 底下）：python -m seed
展示前重設：python -m seed --reset-demo（票 D4）
"""
import sys


# ── D2 種子資料（資料庫）──
def run() -> None:
    print("seed：還沒有資料表，什麼都不做。")


# ── D4 展示重設（資料庫）──
def reset_demo() -> None:
    raise NotImplementedError("D4 reset-demo")


if __name__ == "__main__":
    if "--reset-demo" in sys.argv:
        reset_demo()
    else:
        run()
