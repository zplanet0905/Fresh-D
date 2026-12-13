# M7 採買與比價

> 這個資料夾的地圖：有哪些卡、每張卡的程式在哪個函式、哪個 API、哪個測試，以及每週要做什麼。
> 詳細規格（目標、怎麼做、輸入輸出、驗收、失敗時）在交接文件 [`docs/handoff/2026-12-11-M7-採買與比價.md`](../../../docs/handoff/2026-12-11-M7-採買與比價.md)，本檔不重複。
> 卡號暫依交接文件編號；功能地圖重新編號後一併更新。

**一句話：** 缺的食材一次列好、知道去哪家買最便宜，買完回到庫存。

| 範圍 | 建立是否採買清單、加入採買清單（去重）、查五家批發商（按「比價」即時爬取）、勾選已買、買完入庫 |
|---|---|
| 不做 | 下單、付款、購買連結、預算、替代品；調味料與品種表沒有的食材 |

## 這個資料夾的檔案

| 檔案 | 放什麼 |
|---|---|
| `router.py` | 這個功能全部的 API 網址（門） |
| `service.py` | 這個功能全部的規則（腦）；每張卡一段 `# ── 卡號 卡名 ──` |
| `schemas.py` | 進出的資料格式（表單） |
| `models.py` | 這個功能自己的資料表（抽屜） |
| `provides.py` | 給別的功能用的函式（窗口）；別人只能 import 這個檔 |

本功能另有 `stores/`：**一家賣場一個檔**（`dmall.py`、`rtmart.py`、`aimai.py`、`costco.py`、`carrefour.py`，名稱暫定），每個檔都有同一個函式 `search(name) -> list[Product]`。加一家店＝加一個檔，不改舊的。

## 卡片總覽（W1–W4）

| 卡號 | 卡名 | 週 | 函式（service.py） | API（router.py） | 測試檔（tests/） | 交接 | 狀態 |
|---|---|---|---|---|---|---|---|
| 7.1 | 建立是否採買清單 | W1 | `preview_buy_list` | `POST /api/buy-list/preview` | `m7/test_7_1_buy_list.py`（TC-07 第 1 步） | §7.1 | ⬜ |
| 7.2 | 加入採買清單（去重） | W1 | `add_to_shopping_list`、`get_shopping_list` | `POST /api/shopping-items`、`GET /api/shopping-list` | `m7/test_7_2_add_dedupe.py`（TC-07 第 2 步） | §7.2 | ⬜ |
| 7.3 | 查五家批發商（比價分組） | W1 | `compare_store`、`assign_stores` | `POST /api/shopping-list/compare/{store}`、`POST /api/shopping-list/assign` | `m7/test_7_3_compare.py`（TC-08） | §7.3 | ⬜ |
| 7.4 | 勾選已買 | W1 | `update_item` | `PATCH /api/shopping-items/{id}` | `m7/test_7_4_mark_bought.py`（TC-08 換賣場） | §7.4 | ⬜ |
| 7.5 | 買完入庫 | W1 | `restock`、`mark_stocked` | `POST /api/shopping-list/restock` | `m7/test_7_5_restock.py`（TC-09） | §7.5 | ⬜ |

## 本功能的資料表（`models.py`）

採買項目。

## 提供給別人（`provides.py`）

| 函式 | 給誰 | 週 |
|---|---|---|
| `mark_stocked(user_id, shopping_item_ids)` | M2 | W1 |
| `add_to_shopping_list(user_id, items, from_recipe)` | M6 | W3 |

## 用到別人的（只透過對方的 `provides.py`）

| 對方 | 函式 | 用在 |
|---|---|---|
| M4 | `get_recipe_ingredients`、`get_missing_items` | 7.1 |
| M3 | `get_remaining_batches`、`suggest_storage` | 7.1 去重、7.5 入庫草稿 |
| M2 | `get_varieties` | 7.1 |

## 每週要做什麼

| 週 | 要做 | 工作票 |
|---|---|---|
| W1 | 7.1–7.5（五家：大買家、大潤發、愛買、Costco、家樂福） | M7-7.1～M7-7.5 |
| W2 | 用 20 樣測試品項驗證比價 | W2 前開票 |
| W3 | 7.1 也接一週計畫（來源改為計畫，TC-17） | W3 前開票 |
| W4 | — | — |

## 待決

- D-1 混合重量怎麼比（M7 負責人）。
- 搜尋排除字清單與每家等待秒數（M7 負責人，W1）。

## 狀態怎麼更新

卡片合併進 main 時，GitHub 管理者把「狀態」改成 ✅；做到一半是 🟡；沒開始是 ⬜。還沒寫的函式會 `raise NotImplementedError("卡號 卡名")`，呼叫 API 會回 501，`python scripts/todo.py` 會列出來。
