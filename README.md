# FreshChef AI

幫在傳統市場買菜的人管好沒有包裝的食材：拍一張整桌照片就入庫並得到建議使用日，依庫存推薦今天煮什麼，缺料時整理採買清單並即時比價；三隻 AI Agent 負責健康排週、採買與記住口味。

> 資策會 AI Python 應用工程師課程期末專題｜1/10 發表｜狀態：開發中（W1 12/9–12/18）｜文件版本 v0.3（2026-12-12）

## 做什麼

| 流程 | 使用者做 | 系統／AI 做 |
|---|---|---|
| ⓪ 設定 | 註冊登入；選廚具、喜歡的菜系、忌口（都可略過） | 記住設定，供推薦與排週使用 |
| ① 新增食材 → 今日料理 | 拍整桌照片或手動新增；在食材卡上修正；確認入庫；看推薦、看食譜、完成料理 | VLM 列出照片中的食材（新名稱入庫時建立品種）；M3 建議保存方式與效期（同品種沿用上次確認值）；推薦 5 道（先用快到期的）；缺料時交給採買管家 |
| ② 排一週健康菜單 | 輸入預算與人數；換菜；確認存計畫 | 健康管家依保鮮與均衡排一週；需要採買時交給採買管家 |
| 採買 | 決定買哪些；按比價；勾選已買；買完入庫 | 採買管家去重、即時查五家批發商、依賣場分組；買完產生入庫草稿 |

**三隻 Agent**
- **健康管家：** 排一週、均衡與預算檢查、健康選項（少油少鹽）、健康週報。
- **採買管家：** 建立是否採買清單、去重、即時查五家批發商（大買家、大潤發、愛買、Costco、家樂福）、買完入庫草稿。
- **偏好記憶：** 讚／倒讚與評論整理成偏好，用在今日推薦與排一週。

**原則：** AI 只提建議，使用者確認才存；忌口由程式比對（可選排除，否則紅標提醒）；AI 失敗時改用規則，流程不中斷；全部使用真實資料。

**不做：** 聊天機器人、加入家庭、忘記密碼、推播通知、食材數量、下單與付款、預算替代品、週間補買提醒。

## 文件

| 文件 | 內容 | 給誰看 |
|---|---|---|
| [`docs/01-brief.md`](docs/01-brief.md) | 問題、目標、範圍、決策、團隊與時程 | 全組、老師 |
| [`docs/02-prd.md`](docs/02-prd.md) | 使用者故事與驗收條件、Agent 規則 | 全組、前端、測試 |
| [`docs/03-srs.md`](docs/03-srs.md) | 可測的系統行為（FR／NFR）與規則 | 功能負責人、測試 |
| [`docs/04-sad.md`](docs/04-sad.md) | 架構、分工規則、信任邊界、ADR、風險 | 全體開發 |
| [`docs/05-sds.md`](docs/05-sds.md) | 資料表、API 契約、模組介面 | 前端、資料庫、功能負責人 |
| [`docs/06-test-plan.md`](docs/06-test-plan.md) | 整體測試計畫（W1–W4）、TC、模型評測 | 全組、講師 |
| [`docs/07-solid-design.md`](docs/07-solid-design.md) | SOLID 設計規範、分層、合併前檢查清單 | 全體開發 |
| [`docs/08-git-team-workflow.md`](docs/08-git-team-workflow.md) | 組員工作手冊：程式放哪裡、分支、commit、PR、衝突 | 全體組員 |
| [`docs/tickets/`](docs/tickets/) | 每週工作票 | 全體組員 |
| [`docs/LESSONS.md`](docs/LESSONS.md) | 規格誤解、踩過的坑 | 全體組員、AI 工具 |
| [`docs/09-github-admin.md`](docs/09-github-admin.md) | GitHub 管理者手冊：骨架（資料夾結構唯一正本）、建 repo、審查合併、CI、測試日標籤 | GitHub 管理者 |
| 功能分工文件（2026-12-11） | 功能分工總覽 README、前端、資料庫、M1–M8 的 W1 明細、固定清單 v2 | 各負責人 |

閱讀順序：Brief → PRD → SRS → SAD → SDS → Test Plan → SOLID 規範。每份文件最後一節是「待決」。

## 資料夾地圖

```
Fresh-D/
├── AGENTS.md    AI 工具與組員的必守規則
├── docs/        文件正本（先讀 docs/README.md：依角色列出要讀哪幾份）
├── backend/     後端：app/m1_account … m8_admin（一個功能一個資料夾）、app/shared/、alembic/、seed/、tests/
├── frontend/    前端：src/pages/ 一個畫面一個檔，src/api.ts 是唯一呼叫後端的地方
├── deploy/      部署設定
└── .github/     CI、PR 與 issue 範本、CODEOWNERS
```

每個功能資料夾都一樣：`README.md`（地圖）、`router.py`（API）、`service.py`（規則，每張卡一段）、`schemas.py`（資料格式）、`models.py`（資料表）、`provides.py`（給別的功能用）。
- 完整結構（唯一正本）：[`docs/09-github-admin.md`](docs/09-github-admin.md) 第 2 節
- 我的程式放哪裡：[`docs/08-git-team-workflow.md`](docs/08-git-team-workflow.md) 第 2 節
- Repo：https://github.com/zplanet0905/Fresh-D

## 技術

| 分類 | 技術 | 用途 |
|---|---|---|
| 前端 | HTML5 | 網頁結構 |
| 前端 | CSS3 | 版面、配色、RWD |
| 前端 | TypeScript | 互動功能、API 串接 |
| 前端 | Vite（Vanilla TS） | 開發環境、編譯及打包 |
| 後端 | Python | 後端程式語言 |
| 後端 | FastAPI | RESTful API |
| 後端 | Pydantic | 資料驗證 |
| 後端 | Uvicorn | API 伺服器 |
| 資料庫 | PostgreSQL | 資料儲存 |
| 資料庫 | SQLAlchemy | ORM 資料庫操作 |
| 資料庫 | Psycopg | 資料庫連線 |
| 資料庫 | Alembic | 資料庫版本管理 |
| AI | Python | AI 模型與 Agent（雲端 VLM、LLM） |
| API 文件 | Swagger / OpenAPI | API 規格與測試 |
| 版本控制 | Git / GitHub | 團隊協作 |
| 容器化 | Docker | 環境部署 |

**表外、文件中仍在用（待確認）：** APScheduler（週日健康週報）、Nginx 與 HTTPS 憑證（W3 上線）、GCP Compute Engine（主機）、Pytest（自動化測試）。套件管理用 pip＋`requirements.txt`。

## 團隊與時程

| 角色 | 負責 |
|---|---|
| 前端 | 全部畫面（TypeScript＋Vite；V1.3.5 移入、補新畫面並接上 API）；每週測試日負責人 |
| 資料庫 | 資料表審核與結構變更、索引與約束、種子資料、測試帳號、測試資料庫、備份與還原 |
| 團隊成員 1／2／3 | 認領功能模組 M1–M8，寫該功能的 API 與邏輯（W1 開工時全組決定） |
| 團隊成員 4 | 部署與環境：GCP 主機、Docker、Nginx、HTTPS；W3 上線 |

| 週 | 日期 | 測試日 | 目標 |
|---|---|---|---|
| W1 | 12/9–12/18 | 12/17 | 第一條支線全部真實跑通（測試只拍 9 樣、3 張示範照片） |
| W2 | 12/19–12/25 | 12/24 | 擴充 20 樣；菜系偏好；選道數；資料隔離；防重送；AI 備援 |
| W3 | 12/26–1/1 | 12/31 | 排一週＋偏好記憶；營養資料；上線 HTTPS（團隊成員 4） |
| W4 | 1/2–1/6 | 1/5 | 健康選項、週報、後台、收據辨識；整合測試；功能凍結 |
| 彩排／發表 | 1/8／1/10 | — | — |

落後時依序砍：收據辨識 → 健康選項 → 後台改接新資料庫 → 週報畫面簡化。

## 本機開發（預計，W1 建立後更新）

```bash
# 需要 Docker、Python 3.12、Node 20
cp .env.example .env
docker compose up -d db
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows：.venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
python -m seed                  # 過敏原、廚具、菜系、種子食譜、測試帳號（不含品種）
uvicorn app.main:app --reload
# API 文件（Swagger／OpenAPI）：http://localhost:8000/docs
cd ../frontend && npm install && npm run dev   # 前端（Vite），/api 代理到 8000
cd ../backend && pytest                   # 需要 freshchef_test 資料庫
```

## 目前待決

| 項目 | 決策人 |
|---|---|
| 團隊成員 1–3 認領哪些功能 | 全組（W1 開工時） |
| 固定清單與保存天數定版、種子食譜定版 | M1／M2／M3／M4 負責人 |
| 首頁入口與開關畫面歸屬 | 前端討論 |
| AI 每日費用上限 | M4 負責人 |
| 均衡規則數字 | M6 負責人 |
| 偏好記憶、一週菜單、後台細節 | 各在該週前 grilling |

## 安全聲明

效期為建議，不代表食品安全保證；營養與健康建議不是營養處方。
