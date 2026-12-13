# M1 帳號與設定

> 這個資料夾的地圖：有哪些卡、每張卡的程式在哪個函式、哪個 API、哪個測試，以及每週要做什麼。
> 詳細規格（目標、怎麼做、輸入輸出、驗收、失敗時）在交接文件 [`docs/handoff/2026-12-11-M1-帳號與設定.md`](../../../docs/handoff/2026-12-11-M1-帳號與設定.md)，本檔不重複。
> 卡號暫依交接文件編號；功能地圖重新編號後一併更新。

**一句話：** 讓使用者登入，記住他有什麼廚具、不能吃什麼，供推薦與排週使用；並建好全組共用的後端骨架。

| 範圍 | 註冊與登入、共用骨架、廚具、忌口、首次登入設定、清單讀取；W2 會員資料隔離、喜歡的菜系 |
|---|---|
| 不做 | 加入家庭、忘記密碼、email 驗證、家庭人數、辣度、不喜歡的食材（由 M5 倒讚學習） |

## 這個資料夾的檔案

| 檔案 | 放什麼 |
|---|---|
| `router.py` | 這個功能全部的 API 網址（門） |
| `service.py` | 這個功能全部的規則（腦）；每張卡一段 `# ── 卡號 卡名 ──` |
| `schemas.py` | 進出的資料格式（表單） |
| `models.py` | 這個功能自己的資料表（抽屜） |
| `provides.py` | 給別的功能用的函式（窗口）；別人只能 import 這個檔 |

## 卡片總覽（W1–W4）

| 卡號 | 卡名 | 週 | 函式（service.py） | API（router.py） | 測試檔（tests/） | 交接 | 狀態 |
|---|---|---|---|---|---|---|---|
| 1.0 | 共用骨架 | W1 | （`app/main.py`、`app/shared/`） | `GET /api/health` | `m1/test_1_0_health.py` | §1.0 | ⬜ |
| 1.1 | 註冊與登入 | W1 | `register`、`login`、`get_me` | `POST /api/auth/register`、`POST /api/auth/token`、`GET /api/me` | `m1/test_1_1_register_login.py`（TC-13 第 1–3 步） | §1.1 | ⬜ |
| 1.2 | 忌口、廚具、菜系清單讀取 | W1 | `list_allergens`、`list_cookware`、`list_cuisines` | `GET /api/lists/allergens`、`/cookware`、`/cuisines` | `m1/test_1_2_lists.py` | §1.2 | ⬜ |
| 1.3 | 我的廚具 | W1 | `get_cookware`、`set_cookware` | `GET`／`PUT /api/me/cookware` | `m1/test_1_3_cookware.py`（TC-13 第 4、6 步） | §1.3 | ⬜ |
| 1.4 | 忌口清單 | W1 | `get_allergens`、`set_allergens` | `GET`／`PUT /api/me/allergens` | `m1/test_1_4_allergens.py`（TC-13 第 5 步） | §1.4 | ⬜ |
| 1.5 | 首次登入設定 | W1 | `mark_setup_done` | `POST /api/me/setup-done` | `m1/test_1_5_first_setup.py`（TC-13 第 7 步） | §1.5 | ⬜ |
| 1.6 | 會員資料隔離 | W2 | （`shared/auth.py` 的檢查，全部 API 套用） | — | `m1/test_1_6_isolation.py`（TC-10） | §W2 預告 | ⬜ |
| 1.7 | 喜歡的菜系 | W2 | `get_cuisines`、`set_cuisines` | `GET`／`PUT /api/me/cuisines`（W2 前定） | `m1/test_1_7_cuisines.py` | §W2 預告 | ⬜ |

## 本功能的資料表（`models.py`）

會員、會員忌口、會員廚具、會員菜系（W2）。固定清單（過敏原類別與對照、廚具、菜系）由資料庫用 `backend/seed/` 維護，內容由 M1 負責人定版。

## 提供給別人（`provides.py`）

| 函式 | 給誰 | 週 |
|---|---|---|
| `get_allergens(user_id)` | M4、M6 | W1 |
| `get_cookware(user_id)` | M4、M6 | W1 |
| `get_cuisines(user_id)` | M4、M6 | W2 |
| `current_user`（在 `shared/auth.py`） | 全部 | W1 |

## 用到別人的（只透過對方的 `provides.py`）

無（固定清單由資料庫的種子資料提供）。

## 每週要做什麼

| 週 | 要做 | 工作票 |
|---|---|---|
| W1 | 1.0–1.5；1.0 共用骨架第 1–2 天最先做 | M1-1.0～M1-1.5（`docs/tickets/2026-12-12-W1-tickets.md`） |
| W2 | 1.6 會員資料隔離（全部 API 檢查，別人的資料一律 404）；1.7 喜歡的菜系（首次設定第 2 步） | W2 前開票 |
| W3 | — | — |
| W4 | — | — |

## 待決

- 忌口、廚具、菜系清單定版（W1 第 1 天，M1 負責人）。

## 狀態怎麼更新

卡片合併進 main 時，GitHub 管理者把「狀態」改成 ✅；做到一半是 🟡；沒開始是 ⬜。還沒寫的函式會 `raise NotImplementedError("卡號 卡名")`，呼叫 API 會回 501，`python scripts/todo.py` 會列出來。
