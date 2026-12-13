# 08 組員工作手冊 — FreshChef AI

> 版本：v0.3｜日期：2026-12-12｜對象：**全體組員**（前端、資料庫、團隊成員 1–4）｜GitHub 管理者的工作見 `docs/09-github-admin.md`
> Repo：https://github.com/zplanet0905/Fresh-D（公開）
> 一句話：**程式只放在骨架規定的檔案；每張工作票開一個分支 → 做完開 PR → GitHub 管理者合併進 main。main 有保護，直接推會被擋。**

---

## 1. 先看懂骨架

完整結構只有一份：`docs/09-github-admin.md` 第 2 節（repo 根目錄的 `README.md` 有簡圖）。

你每天會碰到的是**功能資料夾**。8 個功能都長一樣，學會一個就看得懂全部：

```
backend/app/m3_inventory/
├── README.md     ← 地圖：卡號 | 卡名 | 週 | 函式 | API | 測試檔 | 交接 | 狀態
├── router.py     ← 門：這個功能全部的 API 網址
├── service.py    ← 腦：這個功能全部的規則；每張卡一段 # ── 3.4 保鮮提醒 ──
├── schemas.py    ← 表單：進出的資料格式
├── models.py     ← 抽屜：這個功能自己的資料表
└── provides.py   ← 窗口：給別的功能用的函式（別人只能 import 這個檔）
```

另外：用 AI 的功能（M2、M3、M4）多一個 `prompts/`；M7 多一個 `stores/`（一家賣場一個檔）。

**骨架裡已經寫好每張卡的「空函式」**：函式名稱、輸入、輸出照交接文件與 API 契約寫好，內容是 `raise NotImplementedError("M3 3.4 保鮮提醒")`。你的工作是把內容寫出來，**不改函式名稱和輸入輸出**。

### 1.1 一個卡號串起所有東西

| 在哪裡 | 以 M3「3.4 保鮮提醒」為例 |
|---|---|
| 功能 README | `backend/app/m3_inventory/README.md` 的 3.4 那一列 |
| 交接文件（詳細規格） | `docs/handoff/2026-12-11-M3-庫存與效期.md` §3.4 |
| 程式 | `router.py`、`service.py` 裡 `# ── 3.4 保鮮提醒 ──` 那一段 |
| 前端 | `frontend/src/pages/reminders.ts`（第一行 `// M3 3.4 保鮮提醒`） |
| 測試 | `backend/tests/m3/test_3_4_reminders.py` |
| 工作票／issue | `docs/tickets/` 的 M3-3.4；GitHub issue「M3 3.4 保鮮提醒」 |
| 分支 | `feat/m3-3.4-reminders` |

### 1.2 怎麼知道還有什麼沒做

| 方法 | 看到什麼 |
|---|---|
| 呼叫 API | 還沒寫的回 `501 {"error": "NOT_IMPLEMENTED", "card": "M3 3.4 保鮮提醒"}` |
| 跑指令 `cd backend && python scripts/todo.py` | 列出全部還沒寫的卡和位置 |
| 功能 README 的「狀態」欄 | ⬜ 沒開始、🟡 進行中、✅ 已合併 |
| GitHub 看板 | 每張票在 To do／In progress／In review／Done |

---

## 2. 我的程式放哪裡

### 2.1 一行程式放哪個檔

| 這行程式長這樣 | 放 |
|---|---|
| 有 `@router.get`、`@router.post`，或是網址 | `router.py` |
| `if`、計算、讀寫自己的表、呼叫 AI | `service.py` |
| `class XxxIn(BaseModel)`、`class XxxOut(BaseModel)` | `schemas.py` |
| `class Xxx(Base)`（資料表） | `models.py` |
| 別的功能要用這個函式 | `provides.py` 加一行 import |
| 給 AI 的提示文字 | `prompts/xxx.txt` |
| 一家賣場的爬取程式（M7） | `stores/<賣場>.py` |

### 2.2 完整範例：M3 3.4 保鮮提醒

**`models.py`** — 資料表
```python
class Batch(Base):
    __tablename__ = "ingredient_batches"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    variety_id: Mapped[int]
    expiry_date: Mapped[date]
    status: Mapped[str] = mapped_column(default="remaining")
```

**`schemas.py`** — 進出格式
```python
class ReminderItem(BaseModel):
    batch_id: int
    name: str
    days_left: int
    label: str

class ReminderList(BaseModel):
    count: int
    items: list[ReminderItem]
    message: str | None = None
```

**`service.py`** — 規則
```python
from app.shared import clock
from app.m2_intake.provides import get_varieties   # 用別的功能：只 import provides

# ── 3.4 保鮮提醒（W1，交接 M3 §3.4，TC-03）──
def get_reminders(session, user_id) -> ReminderList:
    today = clock.today()
    names = {v.id: v.name for v in get_varieties()}
    batches = session.scalars(
        select(Batch).where(Batch.user_id == user_id,
                            Batch.status == "remaining",
                            Batch.expiry_date <= today + timedelta(days=3))
        .order_by(Batch.expiry_date))
    items = [ReminderItem(batch_id=b.id, name=names[b.variety_id],
                          days_left=(b.expiry_date - today).days,
                          label=make_label((b.expiry_date - today).days))
             for b in batches]
    msg = None if items else "目前沒有快到期的食材"
    return ReminderList(count=len(items), items=items, message=msg)
```

**`router.py`** — 網址
```python
router = APIRouter(prefix="/api", tags=["M3 庫存與效期"])

# ── 3.4 保鮮提醒 ──
@router.get("/reminders", response_model=ReminderList)
def reminders(user=Depends(current_user), session=Depends(get_session)):
    return service.get_reminders(session, user.id)
```

**`provides.py`** — 給別人用
```python
from .service import get_remaining_batches, get_priority_items, mark_depleted
```

**`app/main.py`**（骨架已寫好，不用改）
```python
app.include_router(m3_router.router)
```

**怎麼串起來：** 前端呼叫 `/api/reminders` → `router.py` → `service.py` → 讀 `models.py` 的表 → 用 `schemas.py` 的格式回傳。

**怎麼確認能跑：**
```bash
cd backend
uvicorn app.main:app --reload       # 打開 http://localhost:8000/docs → 找到 API → Try it out
pytest tests/m3/test_3_4_reminders.py
```

### 2.3 共用的東西放哪

| 我要… | 用這個 | 寫法 |
|---|---|---|
| 呼叫 VLM 或 LLM | `app/shared/ai.py` | `from app.shared import ai` → `ai.call_llm(...)`（**import 模組，不 import 函式**，測試才換得掉） |
| 記錄 AI 呼叫 | `app/shared/ai.py` | `ai.log_ai_call(...)` |
| 「今天」的日期 | `app/shared/clock.py` | `clock.today()`，不用 `date.today()` |
| 讀設定或金鑰 | `app/shared/config.py` | `settings.xxx`；金鑰的值只放 `.env` |
| 現在是誰 | `app/shared/auth.py` | 路由參數 `user=Depends(current_user)` |
| 連資料庫 | `app/shared/db.py` | 路由參數 `session=Depends(get_session)` |
| 測試用的假 AI、假賣場 | `backend/tests/fakes.py` | 只在測試裡用（NFR-09） |
| 前端呼叫後端 | `frontend/src/api.ts` | 畫面檔不直接 `fetch` |

### 2.4 表上找不到時

1. 只有你的功能用 → 放你功能的 `service.py`。
2. 2 個以上功能用 → 放 `app/shared/`，**先問 GitHub 管理者**。
3. 誰都不能自己新增資料夾或最上層的檔案。

### 2.5 資料表要改

1. 表的擁有者改自己的 `models.py`。
2. PR 裡請資料庫審；資料庫執行 `alembic revision --autogenerate -m "m3 add xxx"` 產生遷移檔，命名 `20261214_m3_xxx.py`。
3. 只有資料庫合併遷移檔。

---

## 3. 你負責的範圍

| 你是 | 你只改這些地方 |
|---|---|
| 某功能的負責人（例：M3） | `backend/app/m3_inventory/`、`backend/tests/m3/`、`docs/handoff/` 裡自己的檔案 |
| 前端 | `frontend/` |
| 資料庫 | `backend/alembic/`、`backend/seed/`、`backend/app/shared/db.py` |
| M1 負責人（另外） | `backend/app/main.py`、`shared/auth.py`、`shared/clock.py`、`shared/config.py` |
| M2 負責人（另外） | `shared/ai.py` 的 `call_vlm` |
| M4 負責人（另外） | `shared/ai.py` 的 `call_llm`、`log_ai_call` |
| 團隊成員 4 | `deploy/`、`docker-compose.yml`、`.github/workflows/` |

用別的功能的東西，只能 import 對方的 `provides.py`；CI 會自動檢查（`tests/test_architecture.py`）。

**共用檔案**（改之前先在群組說一聲，開獨立的小 PR）：`backend/app/main.py`、`backend/app/shared/`、`backend/alembic/`、`backend/requirements.txt`、`backend/tests/conftest.py`、`backend/tests/fakes.py`、`frontend/package.json`、`frontend/src/main.ts`、`frontend/src/api.ts`、`docs/05-sds.md`

---

## 4. 第一次設定（只做一次）

```bash
git clone https://github.com/zplanet0905/Fresh-D.git
cd Fresh-D
git config user.name "你的名字"
git config user.email "你的 GitHub email"
cp .env.example .env                 # 填入自己的金鑰；.env 永遠不會被上傳

docker compose up -d db              # 啟動資料庫

cd backend
python -m venv .venv
source .venv/bin/activate            # Windows：.venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
python -m seed
cd ..

cd frontend && npm install && cd ..
```

---

## 5. 每做一張票的流程

以「M3 3.4 保鮮提醒」為例。

| 步驟 | 指令或動作 | 說明 |
|---|---|---|
| 1. 認領 | GitHub issue「M3 3.4 保鮮提醒」按 Assign 給自己 | 一張票一個 issue |
| 2. 看依賴 | 票上「依賴」列的票已合併進 main 才開始 | 沒合併就先做別張 |
| 3. 看地圖 | 打開功能 README 的 3.4 那一列：函式、API、測試檔、交接章節 | |
| 4. 讀規格 | 只讀交接文件 §3.4 和票上列的段落 | |
| 5. 更新 main | `git switch main` → `git pull` | 從最新的 main 開始 |
| 6. 開分支 | `git switch -c feat/m3-3.4-reminders` | 名稱寫在票上 |
| 7. 寫程式 | 找到 `# ── 3.4 保鮮提醒 ──` 那一段，把 `raise NotImplementedError` 換成真的內容 | 不改函式名稱與輸入輸出 |
| 8. 寫測試 | `backend/tests/m3/test_3_4_reminders.py`，預期值照票上的 TC | |
| 9. 常常存檔 | `git add .` → `git commit -m "feat(m3): 3.4 list reminders"` | 一小段就 commit 一次 |
| 10. 推上去 | `git push -u origin feat/m3-3.4-reminders` | 之後只要 `git push` |
| 11. 開 PR 前跟上 main | `git pull origin main` | 有衝突照第 8 節 |
| 12. 本機跑驗收 | 票上的驗收指令；前端 `npm run build` | 沒過不要開 PR |
| 13. 開 PR | 標題用 commit 格式；範本每項都填；`Closes #issue` | 見第 7 節 |
| 14. 修審查意見 | 改完 `git commit`、`git push` | PR 自動更新 |
| 15. 合併後 | `git switch main` → `git pull` → `git branch -d feat/m3-3.4-reminders` | 開始下一張 |

**原則：** 分支 1–2 天內就合併。拖越久，衝突越多。只有 GitHub 管理者合併。

### 5.1 用 AI（Claude Code、Codex）寫

貼上工作票，說「照這張票做，先讀 `AGENTS.md`」。AI 會照第 5 節的 3–12 步做；你負責看它改了什麼、跑驗收指令、開 PR。

---

## 6. 命名規則

| 東西 | 規則 | 例子 |
|---|---|---|
| 分支 | `類型/m<功能>-<卡號>-<英文簡稱>` | `feat/m3-3.4-reminders`、`fix/m7-7.3-total` |
| Commit 與 PR 標題 | `類型(功能): 卡號 做了什麼` | `feat(m2): 2.3 show 3 alternatives on 「不是」` |
| 測試檔 | `tests/m<功能>/test_<卡號底線>_<英文>.py` | `tests/m3/test_3_4_reminders.py` |
| service 裡每張卡 | `# ── 卡號 卡名 ──` | `# ── 3.4 保鮮提醒 ──` |
| 前端畫面檔第一行 | `// M<功能> <卡號> <卡名>` | `// M3 3.4 保鮮提醒` |
| 資料庫遷移檔 | `<日期>_m<功能>_<做什麼>.py` | `20261214_m3_create_batches.py` |

類型：`feat` 新功能、`fix` 修錯、`test` 只加測試、`docs` 只改文件、`chore` 設定與套件。

---

## 7. Pull Request 要寫什麼

GitHub 會自動帶出範本，每一項都要填：

| 欄位 | 填什麼 |
|---|---|
| 對應 | `Closes #12`、卡號（M3 3.4）、測試案例（TC-03） |
| 做了什麼 | 3 行內 |
| 怎麼驗 | 跑了哪些指令、結果 |
| 畫面 | 有改畫面就附截圖 |
| 放對地方了嗎 | 依第 2 節逐項打勾 |
| API 有改嗎 | 有 → 已更新 `docs/05-sds.md`，前端已同意 |
| 資料表有改嗎 | 有 → 已請資料庫審並產生遷移 |
| 程式規則 | `docs/07-solid-design.md` 的檢查清單逐項打勾 |

**大小：** 一張票一個 PR，盡量 400 行以內。

**PR 合併前一定要：** CI 綠燈（後端測試、前端建置、架構檢查）＋ 1 位審查人按 Approve。這兩件 GitHub 會強制，少一個按不了合併。

---

## 8. 遇到衝突怎麼辦

| 衝突在哪 | 誰處理 |
|---|---|
| 只在你自己功能的檔案 | 你自己處理 |
| 共用檔案（第 3 節列的） | 在群組通知 GitHub 管理者，和改到同一檔案的人一起處理 |

```bash
git status                    # 看哪些檔案衝突
# 打開檔案，找到 <<<<<<< ======= >>>>>>> 標記，留下正確的內容，刪掉標記
git add <檔案>
git commit
pytest  /  npm run build      # 確認沒壞
git push
```

不確定怎麼留時：**先不要 push**，在群組貼衝突的畫面問。

---

## 9. 絕對不要做的事

| 不要 | 原因 |
|---|---|
| 直接推到 `main` | main 有保護，會被擋；main 是測試日用的版本 |
| 新增骨架以外的資料夾或檔案位置 | 先照第 2.4 節；放不下就問 GitHub 管理者 |
| 改空函式的名稱或輸入輸出 | 別人和前端照這個寫，改了就對不上；要改先改 SDS 並取得同意 |
| 把 `.env` 或 API 金鑰寫進程式或 commit | repo 是公開的，金鑰外洩會被盜用（GitHub 會擋，但不要依賴它） |
| 把照片放進 repo | 照片不存；VLM 測試照片放共用雲端硬碟 |
| import 別的功能 `provides.py` 以外的檔案 | CI 會紅燈 |
| 改別人功能的檔案或資料表 | 請對方改，或透過 `provides.py` |
| `git push --force` | 會蓋掉別人的 commit |
| 一個 PR 混好幾張票 | 審查看不懂，出錯很難退回 |

---

## 10. 常用指令速查

| 想做什麼 | 指令 |
|---|---|
| 看目前在哪個分支、改了什麼 | `git status` |
| 看最近的 commit | `git log --oneline -10` |
| 放棄某個檔案還沒 commit 的修改 | `git restore <檔案>` |
| 切換分支 | `git switch <分支名>` |
| 抓最新的 main 到你的分支 | `git pull origin main` |
| 看還有哪些卡沒寫 | `cd backend && python scripts/todo.py` |
| 只跑自己的測試 | `cd backend && pytest tests/m3/` |
| 回到測試日的版本看看 | `git switch --detach w1-1217`（看完 `git switch main`） |
