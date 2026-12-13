# M2 食材入庫

> 這個資料夾的地圖：有哪些卡、每張卡的程式在哪個函式、哪個 API、哪個測試，以及每週要做什麼。
> 詳細規格（目標、怎麼做、輸入輸出、驗收、失敗時）在交接文件 [`docs/handoff/2026-12-11-M2-食材入庫.md`](../../../docs/handoff/2026-12-11-M2-食材入庫.md)，本檔不重複。
> 卡號暫依交接文件編號；功能地圖重新編號後一併更新。

**一句話：** 買菜回家拍一張整桌照片，就把食材變成庫存；認錯的可以改，漏掉的可以補。

| 範圍 | 品種建立與比對（全體共用，一開始是空的）、拍照上傳、VLM 辨識、食材卡確認與修正、手動新增、確認入庫（含採買後的入庫草稿）；W4 收據辨識 |
|---|---|
| 不做 | 預先載入品種；保存方式與天數（M3 建議）；保存照片；數量 |

## 這個資料夾的檔案

| 檔案 | 放什麼 |
|---|---|
| `router.py` | 這個功能全部的 API 網址（門） |
| `service.py` | 這個功能全部的規則（腦）；每張卡一段 `# ── 卡號 卡名 ──` |
| `schemas.py` | 進出的資料格式（表單） |
| `models.py` | 這個功能自己的資料表（抽屜） |
| `provides.py` | 給別的功能用的函式（窗口）；別人只能 import 這個檔 |

本功能另有 `prompts/recognize.txt`（給 VLM 的提示文字）。VLM 呼叫寫在 `app/shared/ai.py` 的 `call_vlm`（M2 負責人維護）。

## 卡片總覽（W1–W4）

| 卡號 | 卡名 | 週 | 函式（service.py） | API（router.py） | 測試檔（tests/） | 交接 | 狀態 |
|---|---|---|---|---|---|---|---|
| 2.0 | 品種建立與比對 | W1 | `get_varieties`、`match_variety`、`create_variety` | `GET /api/lists/varieties` | `m2/test_2_0_varieties.py`（TC-01 第 5 步） | §2.0 | ⬜ |
| 2.1 | 拍照上傳（整桌） | W1 | `check_image` | `POST /api/recognitions`（同 2.2） | `m2/test_2_1_photo_upload.py`（TC-11 第 4 步） | §2.1 | ⬜ |
| 2.2 | VLM 辨識 | W1 | `recognize` | `POST /api/recognitions` | `m2/test_2_2_recognition.py`（TC-11 第 1–3 步） | §2.2 | ⬜ |
| 2.3 | 食材卡確認與修正 | W1 | （前端為主；後端沿用 2.2 的候選與 M3 估算） | — | `m2/test_2_3_confirm_cards.py` | §2.3 | ⬜ |
| 2.4 | 手動新增 | W1 | （前端為主；後端沿用 2.0 與 M3 估算） | — | `m2/test_2_4_manual_add.py` | §2.4 | ⬜ |
| 2.5 | 確認入庫 | W1 | `confirm_intake` | `POST /api/intake/confirm` | `m2/test_2_5_confirm_intake.py`（TC-01） | §2.5 | ⬜ |
| 2.6 | 收據辨識 | W4 | （W4 前定） | （W4 前定） | `m2/test_2_6_receipt.py` | §W4 預告 | ⬜ |

## 本功能的資料表（`models.py`）

品種（全體共用，一開始是空的；確認入庫時建立）。W1 待決：是否另有「辨識草稿」表（D-8）。

## 提供給別人（`provides.py`）

| 函式 | 給誰 | 週 |
|---|---|---|
| `get_varieties()` | 全部 | W1 |
| `match_variety(name)` | 全部 | W1 |
| `create_variety(name, category)` | 全部 | W1 |

## 用到別人的（只透過對方的 `provides.py`）

| 對方 | 函式 | 用在 |
|---|---|---|
| M3 | `suggest_storage`、`save_storage_default`、`create_batches` | 2.2 每張卡的保存建議；2.5 寫入庫存 |
| M7 | `mark_stocked` | 2.5 採買後入庫時把項目標成已入庫 |
| 共用 | `shared/ai.py` 的 `call_vlm`、`log_ai_call` | 2.2 |

## 每週要做什麼

| 週 | 要做 | 工作票 |
|---|---|---|
| W1 | 2.0（第 1 天，別人都要用）→ 2.1–2.5；測試只拍 9 樣測試品項 | M2-2.0～M2-2.5 |
| W2 | 測試集擴充到 20 樣；分數不可靠時「問 3 次」；確認入庫防重送（D-3） | W2 前開票 |
| W3 | — | — |
| W4 | 2.6 收據辨識（落後時第一個砍） | W4 前開票 |

## 待決

- D-8 是否用辨識草稿表（M2 負責人，W1 開工前）。
- 品種名稱統一規則（W1 第 1 天，寫進 `prompts/recognize.txt` 與種子食譜）。

## 狀態怎麼更新

卡片合併進 main 時，GitHub 管理者把「狀態」改成 ✅；做到一半是 🟡；沒開始是 ⬜。還沒寫的函式會 `raise NotImplementedError("卡號 卡名")`，呼叫 API 會回 501，`python scripts/todo.py` 會列出來。
