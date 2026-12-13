# AGENTS.md — FreshChef AI

> 給 AI agent（Claude Code、Codex）與組員：在這個 repo 工作前先讀這份。細節一律看連結，這裡只放必守規則。

## 這是什麼

幫在傳統市場買菜的人管好沒有包裝的食材：拍照入庫 → 推薦今天煮什麼 → 缺料採買比價。資策會 AI Python 課程期末專題，1/10 發表。產品總覽見 `README.md`；文件怎麼讀見 `docs/README.md`。

## 開始一張票前

1. 讀票：`docs/tickets/` 裡對應的那張。
2. 確認「依賴」列的票已合併進 `main`。
3. 打開該功能的 `backend/app/mX_…/README.md`，找到這張卡的那一列：函式、API、測試檔、交接章節。
4. 只讀那一節交接文件（`docs/handoff/`）和票上列的規格段落。
5. `git switch main && git pull`，再開票上寫的分支。**不在 `main` 上改任何東西**（main 有保護）。

## 寫程式

- 每張卡的空函式已在 `service.py`（和 `router.py`）裡，找 `# ── 卡號 卡名 ──`。把 `raise NotImplementedError(...)` 換成真的內容；**不改函式名稱與輸入輸出**。
- 一行程式放哪個檔：看 `docs/08-git-team-workflow.md` 第 2.1 節。完整結構只在 `docs/09-github-admin.md` 第 2 節。
- 表上找不到：只有自己功能用 → 自己的 `service.py`；2 個以上功能用 → `app/shared/`，先問 GitHub 管理者。不新增資料夾。

## 本專案必守規則

| # | 規則 | 為什麼 |
|---|---|---|
| 1 | 用別的功能只 import 對方的 `provides.py` | `tests/test_architecture.py` 會擋，CI 紅燈 |
| 2 | 不寫別的功能的資料表；改自己的表＝改自己的 `models.py`，遷移檔由資料庫產生與合併 | 表有擁有者 |
| 3 | 「今天」只用 `clock.today()`（`app/shared/clock.py`），不用 `date.today()`、`datetime.now()` | 測試用固定日期 `FRESHCHEF_FIXED_TODAY`，時區 Asia/Taipei |
| 4 | AI 只透過 `app/shared/ai.py` 呼叫，寫成 `from app.shared import ai` → `ai.call_llm(...)` | 測試才能用 `tests/fakes.py` 換成假的 |
| 5 | 假的 AI、假的賣場只放 `tests/fakes.py`、只在自動化測試用；系統執行、測試日、展示一律用真的 | NFR-09 |
| 6 | AI 產出（辨識結果、推薦、入庫草稿）使用者確認後才寫入 | 產品原則 |
| 7 | 金鑰只放 `.env`，不寫進程式、不 commit；照片不存、不進 Git | repo 是公開的 |
| 8 | 失敗時拋規定的例外（`AIUnavailable`、`StoreTimeout`），不回 `None` | 呼叫的人才不用猜 |
| 9 | 一張票一個分支、一個 PR；只有 GitHub 管理者合併 | `docs/08` 第 5 節 |
| 10 | 套件用 `pip` 加 `requirements.txt`；測試用 `pytest --ignore=tests/evals` | 技術表沒有 `uv` |
| 11 | API 改了就同一個 PR 更新 `docs/05-sds.md`，並取得前端同意 | 契約雙方同意才算數 |

## 完成的定義

- 票上的驗收指令實際跑過且通過；沒跑的不寫「通過」。
- 那張卡已經沒有 `NotImplementedError`（`python scripts/todo.py` 不再列出它）。
- PR 範本每一項都填（`docs/09` 第 3.6 節）。
- 規格有兩種讀法、或踩到工具的坑 → 寫進 `docs/LESSONS.md`；同一類問題第二次出現，升級成本檔的規則。

## 規則衝突時

組員當下的明確要求 > 本檔 > 其他文件。課程提供的 `.claude/` 規則若同時存在，它的 golden rules 與本檔不衝突時都要遵守。
