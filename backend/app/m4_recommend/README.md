# M4 今日推薦

> 這個資料夾的地圖：有哪些卡、每張卡的程式在哪個函式、哪個 API、哪個測試，以及每週要做什麼。
> 詳細規格（目標、怎麼做、輸入輸出、驗收、失敗時）在交接文件 [`docs/handoff/2026-12-11-M4-今日推薦.md`](../../../docs/handoff/2026-12-11-M4-今日推薦.md)，本檔不重複。
> 卡號暫依交接文件編號；功能地圖重新編號後一併更新。

**一句話：** 依冰箱裡的食材推薦今天煮什麼，先用快壞的；煮完庫存自動正確。

| 範圍 | 種子食譜、推薦今日菜色、LLM 輸出檢查與 AI 失敗備援、看食譜與齊全判斷、完成料理；W2 選道數與套用偏好；W4 健康選項 |
|---|---|
| 不做 | 調味料、常用配料（蔥、蒜、薑…）的齊全判斷與採買；數量計算 |

## 這個資料夾的檔案

| 檔案 | 放什麼 |
|---|---|
| `router.py` | 這個功能全部的 API 網址（門） |
| `service.py` | 這個功能全部的規則（腦）；每張卡一段 `# ── 卡號 卡名 ──` |
| `schemas.py` | 進出的資料格式（表單） |
| `models.py` | 這個功能自己的資料表（抽屜） |
| `provides.py` | 給別的功能用的函式（窗口）；別人只能 import 這個檔 |

本功能另有 `prompts/`（給 LLM 的提示文字）。LLM 呼叫與 AI 呼叫紀錄寫在 `app/shared/ai.py` 的 `call_llm`、`log_ai_call`（M4 負責人維護，全組共用）。種子食譜內容放 `backend/seed/recipes.json`（M4 寫內容，資料庫載入）。

## 卡片總覽（W1–W4）

| 卡號 | 卡名 | 週 | 函式（service.py） | API（router.py） | 測試檔（tests/） | 交接 | 狀態 |
|---|---|---|---|---|---|---|---|
| 4.0 | 種子食譜（約 20 道） | W1 | （`backend/seed/recipes.json`） | — | `m4/test_4_0_seed_recipes.py` | §4.0 | ⬜ |
| 4.1 | 推薦今日菜色 | W1 | `recommend` | `GET /api/recommendations` | `m4/test_4_1_recommend.py`（TC-04） | §4.1 | ⬜ |
| 4.2 | LLM 輸出檢查與 AI 失敗備援 | W1 | `check_llm_output`；`shared/ai.py` 的 `call_llm`、`log_ai_call` | —（共用） | `m4/test_4_2_llm_guard.py`（I-1～I-7） | §4.2 | ⬜ |
| 4.3 | 看食譜與齊全判斷 | W1 | `get_recipe`、`get_recipe_ingredients`、`get_missing_items` | `GET /api/recipes/{id}` | `m4/test_4_3_recipe_check.py`（TC-05） | §4.3 | ⬜ |
| 4.4 | 完成料理與庫存更新 | W1 | `cook` | `POST /api/recipes/{id}/cook` | `m4/test_4_4_cook.py`（TC-06） | §4.4 | ⬜ |
| 4.5 | 選擇道數 1–10 | W2 | `recommend` 加 `count` | `GET /api/recommendations?count=` | `m4/test_4_5_count.py`（TC-14） | §W2 預告 | ⬜ |
| 4.6 | 套用偏好 | W2–W3 | `recommend` 加 `apply_prefs` | `GET /api/recommendations?apply_prefs=` | `m4/test_4_6_prefs.py`（TC-14、TC-18） | §W2 預告 | ⬜ |
| 4.7 | 健康選項（少油少鹽） | W4 | （W4 前定） | （W4 前定） | `m4/test_4_7_health.py`（TC-21） | §W4 預告 | ⬜ |

## 本功能的資料表（`models.py`）

食譜、食譜食材、食譜廚具、料理紀錄、AI 呼叫紀錄、送出紀錄（防重送）。

## 提供給別人（`provides.py`）

| 函式 | 給誰 | 週 |
|---|---|---|
| `get_recipe_ingredients(recipe_id)` | M7 | W1 |
| `get_missing_items(user_id, recipe_id)` | M7 | W1 |
| `check_llm_output(dishes, context)` | M6 | W3 |
| `call_llm`、`log_ai_call`（在 `shared/ai.py`） | M2、M3、M5、M6 | W1 |

## 用到別人的（只透過對方的 `provides.py`）

| 對方 | 函式 | 用在 |
|---|---|---|
| M1 | `get_allergens`、`get_cookware`；W2 `get_cuisines` | 4.1 排除忌口、廚具、菜系 |
| M2 | `match_variety` | 4.0、4.3 食材對到品種 |
| M3 | `get_remaining_batches`、`get_priority_items`、`mark_depleted` | 4.1、4.3、4.4 |
| M5 | `get_preference_summary`（W3） | 4.6 |

## 每週要做什麼

| 週 | 要做 | 工作票 |
|---|---|---|
| W1 | 4.0 → 4.1（先資料庫，不夠叫 LLM）、4.2、4.3、4.4 | M4-AI、M4-4.0～M4-4.4 |
| W2 | 4.5 選道數；4.6 套用偏好（先用喜歡的菜系）；情境測試擴充到 20 組；防重送套用到全部寫入動作 | W2 前開票 |
| W3 | 4.6 加入讚／倒讚（M5） | W3 前開票 |
| W4 | 4.7 健康選項 | W4 前開票 |

## 待決

- AI 每日費用上限（M4 負責人，W1 測試日前；TC-24 W2 驗）。
- 種子食譜定版（W1 第 3 天，M2 負責人檢查名稱）。

## 狀態怎麼更新

卡片合併進 main 時，GitHub 管理者把「狀態」改成 ✅；做到一半是 🟡；沒開始是 ⬜。還沒寫的函式會 `raise NotImplementedError("卡號 卡名")`，呼叫 API 會回 501，`python scripts/todo.py` 會列出來。
