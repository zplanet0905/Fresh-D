# 09 GitHub 管理者手冊 — FreshChef AI

> 版本：v0.3｜日期：2026-12-12｜對象：**GitHub 管理者**｜組員怎麼做見 `docs/08-git-team-workflow.md`
> Repo：https://github.com/zplanet0905/Fresh-D（**公開**，個人帳號 `zplanet0905` 底下；你是 owner）
> 一句話：**你守住骨架和 main：程式放在對的檔案、CI 綠燈、有人審過，才合併；main 永遠能跑。**

---

## 1. 你的職責

| 職責 | 什麼時候 |
|---|---|
| 檢查並推上骨架（第 2、3 節） | W1 第 1 天，一次 |
| 設定 repo、保護 main、範本、CI、標籤、里程碑 | W1 第 1 天，一次 |
| 每張工作票建一個 issue | W1 第 1 天；之後每週開工前補 |
| 審查並合併 PR（Squash merge） | 每天 |
| 守住骨架：不在第 2 節裡的資料夾與檔案位置不准加 | 每次審 PR |
| 更新各功能 README 的「狀態」欄 | 每次合併 |
| 處理**共用檔案**的衝突 | 發生時 |
| main 壞掉時立刻退回 | 隨時 |
| 測試日開始時打標籤 | 12/17、12/24、12/31、1/5 |
| 每週檢查（第 8 節） | 每週 |

**不是你的職責：** 組員自己功能檔案裡的衝突；寫功能程式。

**公開 repo 在免費方案就有：** 保護分支、CODEOWNERS 強制審查、Secret scanning 與 Push protection（擋住含金鑰的 push）。這些都要在第 3 節打開。

**公開代表：** 任何人都看得到程式和文件。不放密碼、金鑰、個人資料、照片；測試帳號的密碼私下給。

---

## 2. 骨架（唯一的定義）

這一節是整個 repo 結構的**唯一正本**。08、README、各功能 README 都指向這裡。要改結構：先改這一節（開 `docs/` PR）→ 合併 → 才改 repo。

### 2.1 全部資料夾

```
Fresh-D/
├── README.md            ← 先看這個：產品是什麼、怎麼跑、資料夾地圖
├── AGENTS.md            ← AI 工具與組員的必守規則
├── .env.example         ← 要填的金鑰名稱（只有名稱）
├── .gitignore
├── docker-compose.yml   ← 一個指令啟動資料庫
│
├── docs/
│   ├── README.md        ← 依角色列「你要讀哪幾份」
│   ├── 01-brief.md … 09-github-admin.md
│   ├── handoff/         ← 各功能交接文件（詳細規格）
│   ├── tickets/         ← 每週工作票
│   ├── diagrams/        ← 架構圖、流程圖
│   ├── evidence/        ← 測試日截圖（每次一個日期資料夾）
│   └── LESSONS.md       ← 經驗紀錄
│
├── backend/
│   ├── requirements.txt
│   ├── scripts/todo.py  ← 列出還沒寫的卡
│   ├── app/
│   │   ├── main.py      ← 接上 8 個功能的 router；把 NotImplementedError 變成 501
│   │   ├── shared/
│   │   │   ├── config.py    讀 .env
│   │   │   ├── db.py        連資料庫、Base、get_session
│   │   │   ├── auth.py      current_user（現在是誰）
│   │   │   ├── clock.py     today()（台北時間；測試時讀 FRESHCHEF_FIXED_TODAY）
│   │   │   └── ai.py        call_vlm、call_llm、log_ai_call
│   │   ├── m1_account/      帳號與設定
│   │   ├── m2_intake/       食材入庫        （＋ prompts/）
│   │   ├── m3_inventory/    庫存與效期      （＋ prompts/）
│   │   ├── m4_recommend/    今日推薦        （＋ prompts/）
│   │   ├── m5_preference/   偏好記憶        ← W3 前只有 README
│   │   ├── m6_weekly_plan/  一週菜單        ← W3 前只有 README
│   │   ├── m7_shopping/     採買與比價      （＋ stores/）
│   │   └── m8_admin/        後台            ← W4 前只有 README
│   ├── alembic/             ← 資料庫變更紀錄
│   ├── seed/                ← 固定清單、種子食譜、測試帳號
│   └── tests/
│       ├── conftest.py      ← 測試資料庫（每個測試自動回滾）、固定日期
│       ├── fakes.py         ← 假 AI、假賣場（只在這裡）
│       ├── test_architecture.py ← 檢查「只 import 對方的 provides.py」
│       ├── evals/           ← 真模型評測（CI 不跑；照片不進 Git）
│       └── m1/ m2/ m3/ m4/ m7/   （m5、m6、m8 開工時再建）
│
├── frontend/
│   ├── index.html · package.json · vite.config.ts · tsconfig.json
│   └── src/
│       ├── main.ts          ← 換頁
│       ├── api.ts           ← 唯一呼叫後端的地方
│       ├── pages/           ← 一個畫面一個檔（見 2.4）
│       ├── components/      ← 共用元件
│       └── styles/
│
├── deploy/              ← 部署設定（Nginx／GCP 待確認）
└── .github/
    ├── CODEOWNERS
    ├── pull_request_template.md
    ├── ISSUE_TEMPLATE/ticket.md
    └── workflows/ci.yml
```

### 2.2 每個功能資料夾都一樣

```
m3_inventory/
├── README.md     ← 地圖：卡號 | 卡名 | 週 | 函式 | API | 測試檔 | 交接 | 狀態
├── router.py     ← 門：全部 API 網址
├── service.py    ← 腦：全部規則；每張卡一段 # ── 3.4 保鮮提醒 ──
├── schemas.py    ← 表單：進出的資料格式
├── models.py     ← 抽屜：自己的資料表
└── provides.py   ← 窗口：給別的功能用的函式
```

- **README：** 8 個功能都寫好，內容是**全期總覽**（W1–W4 的卡、資料表、provides、每週要做什麼），W1 細節連到工作票。
- **空函式：** 骨架裡每張**已開工週次**的卡都有空函式，名稱、輸入、輸出照交接文件與 SDS 寫好：

```python
# ── 3.4 保鮮提醒（W1，交接 M3 §3.4，TC-03）──
def get_reminders(session, user_id) -> ReminderList:
    raise NotImplementedError("M3 3.4 保鮮提醒")
```

  呼叫還沒寫的 API 會回 `501 {"error": "NOT_IMPLEMENTED", "card": "M3 3.4 保鮮提醒"}`；`python scripts/todo.py` 會列出全部還沒寫的。`NotImplementedError` 不是假資料，是「還沒做」的明確訊號。
- **M5、M6、M8：** 目前只有 README；該週開工時才建立 5 個檔與空函式。

### 2.3 誰擁有哪裡（也寫進 `.github/CODEOWNERS`）

| 區域 | 負責人 |
|---|---|
| `frontend/` | 前端 |
| `backend/alembic/`、`backend/seed/`、`shared/db.py` | 資料庫 |
| `backend/app/mX_…/`、`backend/tests/mX/` | 開工時認領該功能的團隊成員 |
| `app/main.py`、`shared/auth.py`、`shared/clock.py`、`shared/config.py` | M1 負責人 |
| `shared/ai.py` | M2（`call_vlm`）、M4（`call_llm`、`log_ai_call`） |
| `tests/conftest.py`、`tests/fakes.py`、`tests/test_architecture.py` | M1 負責人（共用測試設定） |
| `deploy/`、`docker-compose.yml`、`.github/workflows/` | 團隊成員 4 |
| 根目錄檔案、`.github/` 其餘、`docs/`（`handoff/` 除外） | GitHub 管理者 |
| `docs/05-sds.md`（API 契約） | 前端＋該功能負責人 |

### 2.4 前端畫面檔（一個畫面一個檔）

| 週 | 檔案（`frontend/src/pages/`） |
|---|---|
| W1 | `login.ts`、`first-setup.ts`、`settings.ts`、`home.ts`、`photo-upload.ts`、`food-cards.ts`、`my-ingredients.ts`、`reminders.ts`、`recommend.ts`、`recipe.ts`、`buy-list.ts`、`shopping-list.ts`；元件 `components/cook-dialog.ts` |
| W3 | `weekly-plan.ts`、`my-taste.ts` |
| W4 | `weekly-report.ts`、`admin.ts` |

每個檔第一行：`// M<功能> <卡號> <卡名>`。畫面清單來源：handoff 前端 §F2。

---

## 3. W1 第 1 天：建立 repo 和骨架

照順序做。

### 3.1 推上骨架（repo 是空的，只有這一次直接推 main）

骨架由 Claude 依第 2 節產生在 `2026-12-12-FreshChef-skeleton/`。推之前檢查：

- [ ] 資料夾和第 2.1 節一模一樣
- [ ] 5 個 W1 功能各有 6 個檔（含 README）；M5、M6、M8 只有 README
- [ ] 每個空函式第一行有卡號註解，`raise NotImplementedError("卡號 卡名")`
- [ ] 沒有 `.env`、照片、`.venv`、`node_modules`
- [ ] `cd backend && pytest` 通過（只有 `test_architecture.py` 和骨架檢查）
- [ ] `cd frontend && npm ci && npm run build` 通過
- [ ] `python scripts/todo.py` 列得出全部 W1 卡

```bash
cd 2026-12-12-FreshChef-skeleton
git init && git add . && git commit -m "chore: initial skeleton"
git branch -M main
git remote add origin https://github.com/zplanet0905/Fresh-D.git
git push -u origin main
```

推完之後，**連你也一樣**：所有改動都走分支＋PR。

`.gitignore`（骨架已含，推之前確認）：

```
.env
.venv/
__pycache__/
*.pyc
node_modules/
dist/
.DS_Store
*.jpg
*.jpeg
*.png
*.heic
!frontend/src/**/*.png
!docs/diagrams/**
!docs/evidence/**
```

照片不進 Git；例外只有前端圖示、架構圖、測試日截圖（都是畫面，不是使用者的照片）。

### 3.2 Repo 設定（Settings → General）

- Pull Requests：只勾 **Allow squash merging**；勾 **Always suggest updating pull request branches**、**Automatically delete head branches**。
- Collaborators：邀請全組（Write 權限）。

### 3.3 保護 main（Settings → Branches → Add branch protection rule，pattern `main`）

- [x] Require a pull request before merging，Required approvals：**1**
- [x] Require review from Code Owners
- [x] Require status checks to pass：選 `backend`、`frontend`
- [x] Require branches to be up to date before merging
- [x] Do not allow force pushes；Do not allow deletions
- [ ] Do not allow bypassing：**不勾**（main 壞掉要緊急退回時，你可以用管理者權限；平常不要用）

**你自己的 PR**：作者不能審自己的 PR，請另一位組員審。CODEOWNERS 還全是你的帳號時，Code Owner 審查只有你能給，你自己的 PR 只能用管理者權限合併——所以組員帳號拿到後第一件事就是更新 CODEOWNERS。

### 3.4 安全（Settings → Code security）

- 確認 **Secret scanning** 與 **Push protection** 是開的（公開 repo 預設開）。有人推含金鑰的 commit 會被擋。

### 3.5 `.github/CODEOWNERS`

組員還沒給 GitHub 帳號前，先全部寫你的帳號；認領後換成真的帳號：

```
# 改到這些路徑時，GitHub 會自動請對應的人審查
*                                   @zplanet0905
/frontend/                          @zplanet0905   # 前端
/backend/alembic/  /backend/seed/   @zplanet0905   # 資料庫
/backend/app/m1_account/            @zplanet0905   # M1 負責人
/backend/app/m2_intake/             @zplanet0905   # M2 負責人
/backend/app/m3_inventory/          @zplanet0905   # M3 負責人
/backend/app/m4_recommend/          @zplanet0905   # M4 負責人
/backend/app/m7_shopping/           @zplanet0905   # M7 負責人
/backend/app/shared/                @zplanet0905   # M1 負責人
/docs/05-sds.md                     @zplanet0905   # 前端＋功能負責人
```

### 3.6 `.github/pull_request_template.md`

```markdown
## 對應
Closes #
卡號：（例 M3 3.4）　測試案例：（例 TC-03）

## 做了什麼（3 行內）

## 怎麼驗
- [ ] 票上的驗收指令通過：
- [ ] 前端 npm run build 通過（有改前端才需要）
- 截圖（有改畫面才需要）：

## 放對地方了嗎（docs/08 第 2 節）
- [ ] 只改了我負責的功能資料夾
- [ ] API 在 router.py、規則在 service.py、格式在 schemas.py、資料表在 models.py
- [ ] 沒有改空函式的名稱與輸入輸出
- [ ] 用別的功能只 import 對方的 provides.py

## 有沒有改到
- [ ] API → 已更新 docs/05-sds.md，前端已同意
- [ ] 資料表 → 資料庫已審並產生遷移
- [ ] 共用檔案 → 已在群組通知

## 程式規則（docs/07 合併前檢查清單）
- [ ] service.py 沒有 date.today()、雲端 SDK、os.environ
- [ ] AI 呼叫寫成 ai.call_xxx(...)
- [ ] 失敗時拋規定的例外，沒有回 None
- [ ] 沒有金鑰寫進程式
```

### 3.7 `.github/ISSUE_TEMPLATE/ticket.md`

```markdown
---
name: 工作票
about: 一張工作票一個 issue（內容從 docs/tickets/ 複製）
title: "M3 3.4 保鮮提醒"
labels: feat
---
（貼上工作票全文：結果、程式位置、TC、驗收指令、規格、依賴、大小、分支）
```

### 3.8 `.github/workflows/ci.yml`（每個 PR 自動跑）

```yaml
name: ci
on: [pull_request]
jobs:
  backend:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16
        env: { POSTGRES_PASSWORD: test, POSTGRES_DB: freshchef_test }
        ports: ["5432:5432"]
        options: --health-cmd pg_isready --health-interval 5s --health-retries 10
    env:
      FRESHCHEF_DATABASE_URL: postgresql+psycopg://postgres:test@localhost:5432/freshchef_test
      FRESHCHEF_FIXED_TODAY: "2026-12-11"
    defaults: { run: { working-directory: backend } }
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: pip install -r requirements.txt
      - run: alembic upgrade head
      - run: python -m seed
      - run: pytest --ignore=tests/evals      # 含 test_architecture.py
  frontend:
    runs-on: ubuntu-latest
    defaults: { run: { working-directory: frontend } }
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: "20" }
      - run: npm ci
      - run: npx tsc --noEmit
      - run: npm run build
```

- 骨架裡的 `alembic/` 有一個空的起始版本、`seed` 在沒有資料表時什麼都不做，所以**第一個 PR 的 CI 就會是綠的**。
- 真模型評測（`tests/evals/`）不在 CI 跑，避免花費與不穩定。
- 公開 repo 的 Actions 在免費方案不限分鐘數。

### 3.9 標籤、里程碑、看板、issue

| 項目 | 設定 |
|---|---|
| 標籤 | 功能 `m1`–`m8`、`frontend`、`database`、`deploy`；類型 `feat`、`bug`、`test`、`docs`；週次 `W1`–`W4`；`blocker` |
| 里程碑 | `W1 12/17`、`W2 12/24`、`W3 12/31`、`W4 1/5` |
| 看板（GitHub Projects） | 欄位：To do → In progress → In review → Done |
| Issue | **一張工作票一個 issue**，標題＝`M<功能> <卡號> <卡名>`，內文貼工作票全文，加標籤與里程碑 |

開工時跟全組說清楚：程式只放在第 2 節定義的位置；只有你合併；每張票一個分支。

---

## 4. 每天：審查與合併

依序檢查，任一項不過就退回並留言原因。

| 步驟 | 檢查什麼 |
|---|---|
| 1. CI 綠燈 | 紅燈不審，請作者修（GitHub 也不讓你合併） |
| 2. 範本填完 | 對應 issue、卡號、TC |
| 3. **符合骨架** | 程式在對的功能資料夾、對的檔案（08 第 2.1 節）；沒有新資料夾；空函式的名稱與輸入輸出沒改 |
| 4. 範圍正確 | 只改作者負責的區域（2.3）；改到共用檔案有在群組通知 |
| 5. 審查人已核准 | CODEOWNERS 指派的人按了 Approve |
| 6. 跟得上 main | 「This branch is out-of-date」→ 按 Update branch |
| 7. Squash and merge | 合併訊息＝PR 標題：`feat(m3): 3.4 list reminders (#12)` |
| 8. 更新狀態 | 該功能 README 的「狀態」改 ✅（可以直接在同一個 PR 裡請作者改） |

**有人要加新資料夾或新檔案位置時：** 先問「現有的 5 個檔、`shared/` 放得下嗎？」真的放不下，先改本手冊第 2 節，合併後才准建。

**W1 合併順序**（被依賴的先進）：

| 順序 | 內容 |
|---|---|
| 1 | M1 共用骨架與共用測試設定 |
| 2 | 資料庫的資料表與種子資料 |
| 3 | M2 2.0 品種、M3 3.2 建立批次、M3 3.6 庫存查詢 |
| 4 | M3 其餘、M4 |
| 5 | M7 |
| 6 | 前端畫面依 API 完成順序跟進 |

---

## 5. 處理衝突

| 衝突在哪 | 處理方式 |
|---|---|
| 組員自己功能的檔案 | 退回給組員：「請 `git pull origin main` 解完衝突再推」 |
| 共用檔案 | 你和改到同一檔案的人一起處理 |

**共用檔案：** `backend/app/main.py`、`backend/app/shared/`、`backend/alembic/`、`backend/requirements.txt`、`backend/tests/conftest.py`、`backend/tests/fakes.py`、`frontend/package.json`、`frontend/src/main.ts`、`frontend/src/api.ts`、`docs/05-sds.md`

```bash
git switch <PR 的分支>
git pull origin main
# 和相關的人一起決定保留哪些內容
git add <檔案> && git commit
cd backend && pytest && cd ../frontend && npm run build
git push
```

| 常見衝突 | 怎麼合 |
|---|---|
| `main.py`（兩人都加了路由） | 兩邊都保留 |
| `alembic/versions/`（兩個遷移接在同一版後面） | 請資料庫處理：`alembic merge heads` |
| `frontend/src/api.ts` | 兩邊的函式都保留；欄位不同以 `docs/05-sds.md` 為準 |
| `requirements.txt`、`package.json` | 兩邊的套件都保留；版本不同用較新的並跑完測試 |
| `tests/fakes.py` | 兩邊的假物件都保留 |

---

## 6. main 壞掉時

1. 先退回：打開造成問題的 PR → **Revert** → 合併這個 revert PR。
2. 通知作者在新分支修好再重開 PR。
3. 測試日前一天（12/23、12/30、1/4）起只收修錯與測試的 PR。**W1 例外：12/16 仍收新功能**（見 W1 工作票）。

---

## 7. 測試日：打標籤

**測試日一開始**就打標籤，當天測的就是這個版本：

```bash
git switch main && git pull
git tag w1-1217 -m "W1 test day"
git push origin w1-1217
```

| 標籤 | 日期 |
|---|---|
| `w1-1217` | 12/17 |
| `w2-1224` | 12/24 |
| `w3-1231` | 12/31 |
| `w4-0105` | 1/5（功能凍結） |
| `demo-0110` | 1/10 發表版 |

測試日當天修好的再補一個，例如 `w1-1218`。出事時回到上一個標籤：`git switch --detach w4-0105`。

---

## 8. 每週檢查

- [ ] repo 的資料夾和第 2 節一致
- [ ] 下週要做的票都有 issue；下週開工的功能（M5、M6 在 W3，M8 在 W4）已建好 5 個檔與空函式
- [ ] 看板上本週 issue 都有人、有狀態
- [ ] 各功能 README 的「狀態」欄和已合併的一致
- [ ] 超過 2 天沒合併的分支，問作者卡在哪
- [ ] Secret scanning 沒有警告；repo 裡沒有照片
- [ ] CODEOWNERS 已換成組員真的帳號
- [ ] 測試日的標籤已打
