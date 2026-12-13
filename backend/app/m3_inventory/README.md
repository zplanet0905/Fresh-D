# M3 庫存與效期

> 這個資料夾的地圖：有哪些卡、每張卡的程式在哪個函式、哪個 API、哪個測試，以及每週要做什麼。
> 詳細規格（目標、怎麼做、輸入輸出、驗收、失敗時）在交接文件 [`docs/handoff/2026-12-11-M3-庫存與效期.md`](../../../docs/handoff/2026-12-11-M3-庫存與效期.md)，本檔不重複。
> 卡號暫依交接文件編號；功能地圖重新編號後一併更新。

**一句話：** 每樣食材都有建議使用日，快到期的先提醒，庫存狀態永遠正確。

| 範圍 | 保存方式與效期建議（含各品種預設值）、建立批次、我的食材、保鮮提醒、已用完／改回／刪除、庫存查詢；W3 營養資訊 |
|---|---|
| 不做 | 數量計算；推播或 email（只在網頁上顯示） |

## 這個資料夾的檔案

| 檔案 | 放什麼 |
|---|---|
| `router.py` | 這個功能全部的 API 網址（門） |
| `service.py` | 這個功能全部的規則（腦）；每張卡一段 `# ── 卡號 卡名 ──` |
| `schemas.py` | 進出的資料格式（表單） |
| `models.py` | 這個功能自己的資料表（抽屜） |
| `provides.py` | 給別的功能用的函式（窗口）；別人只能 import 這個檔 |

規則：「今天」一律用 `shared/clock.py`（台北時間）；同一品種不同天買是不同批次；剩 ≤ 3 天＝優先使用；過期的不進推薦。

## 卡片總覽（W1–W4）

| 卡號 | 卡名 | 週 | 函式（service.py） | API（router.py） | 測試檔（tests/） | 交接 | 狀態 |
|---|---|---|---|---|---|---|---|
| 3.1 | 保存方式與效期建議 | W1 | `suggest_storage`、`save_storage_default` | `GET /api/storage/estimate` | `m3/test_3_1_storage.py`（TC-02） | §3.1 | ⬜ |
| 3.2 | 建立批次 | W1 | `create_batches` | —（只給 M2 呼叫） | `m3/test_3_2_batches.py` | §3.2 | ⬜ |
| 3.3 | 我的食材 | W1 | `list_ingredients` | `GET /api/ingredients` | `m3/test_3_3_my_ingredients.py` | §3.3 | ⬜ |
| 3.4 | 保鮮提醒 | W1 | `get_reminders` | `GET /api/reminders` | `m3/test_3_4_reminders.py`（TC-03） | §3.4 | ⬜ |
| 3.5 | 已用完／改回／刪除 | W1 | `set_status`、`delete_batch`、`mark_depleted` | `PATCH`／`DELETE /api/ingredients/{batch_id}` | `m3/test_3_5_status.py` | §3.5 | ⬜ |
| 3.6 | 庫存查詢（給 M4、M7） | W1 | `get_remaining_batches`、`get_priority_items` | —（只給別的功能） | `m3/test_3_6_stock_query.py` | §3.6 | ⬜ |
| 3.7 | 營養資訊 | W3 | （W3 前定） | （W3 前定） | `m3/test_3_7_nutrition.py`（TC-19） | §W3 預告 | ⬜ |

## 本功能的資料表（`models.py`）

品種保存預設值、食材批次；W3 加營養資料。

## 提供給別人（`provides.py`）

| 函式 | 給誰 | 週 |
|---|---|---|
| `suggest_storage(name, variety_id, storage_method, purchase_date)` | M2、M7 | W1 |
| `save_storage_default(variety_id, storage_method, days)` | M2 | W1 |
| `create_batches(user_id, items, source)` | M2 | W1 |
| `get_remaining_batches(user_id)` | M4、M7 | W1（第 1 天先交最簡版） |
| `get_priority_items(user_id)` | M4 | W1 |
| `mark_depleted(user_id, batch_ids)` | M4 | W1 |

## 用到別人的（只透過對方的 `provides.py`）

| 對方 | 函式 | 用在 |
|---|---|---|
| M2 | `get_varieties` | 顯示品種名稱 |
| 共用 | `shared/ai.py` 的 `call_llm`（用 AI 建議保存時） | 3.1 |

## 每週要做什麼

| 週 | 要做 | 工作票 |
|---|---|---|
| W1 | 3.2、3.6 第 1 天先做（別人要用）→ 3.1、3.3–3.5 | M3-3.1～M3-3.6 |
| W2 | 用 20 樣測試品項抽查保存建議 | W2 前開票 |
| W3 | 3.7 營養資訊（食藥署資料下載一次；沒資料顯示「無資料」，不顯示 0） | W3 前開票 |
| W4 | — | — |

## 待決

- 保存建議用 AI 還是參考表（W1 第 2 天，M3 負責人）。

## 狀態怎麼更新

卡片合併進 main 時，GitHub 管理者把「狀態」改成 ✅；做到一半是 🟡；沒開始是 ⬜。還沒寫的函式會 `raise NotImplementedError("卡號 卡名")`，呼叫 API 會回 501，`python scripts/todo.py` 會列出來。
