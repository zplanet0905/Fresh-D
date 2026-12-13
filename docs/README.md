# docs — 文件怎麼讀

> 文件很多，不用全讀。先看「所有人」那一列，再看你的角色。
> 文件的正本就是這個資料夾；要改內容開 `docs/` 分支的 PR。

## 依角色

| 你是 | 先讀（依順序） | 寫程式時常翻 |
|---|---|---|
| **所有人** | 1. 根目錄 `README.md`（產品是什麼）<br>2. `01-brief.md`（為什麼做、範圍）<br>3. `08-git-team-workflow.md`（每天怎麼工作）<br>4. `handoff/2026-12-11-functions-README.md`（誰做什麼、每週目標） | `tickets/`、`LESSONS.md` |
| **功能負責人（M1–M8）** | 上面 4 份＋你的 `handoff/2026-12-11-Mx-*.md`＋`backend/app/mx_*/README.md` | `05-sds.md`（API 與資料表）、`07-solid-design.md`、`06-test-plan.md` 你的 TC |
| **前端** | 上面 4 份＋`02-prd.md`＋`handoff/2026-12-11-前端.md` | `05-sds.md`（API）、`06-test-plan.md` 的 TC-12 |
| **資料庫** | 上面 4 份＋`handoff/2026-12-11-資料庫.md`＋`handoff/2026-12-11-W1-master-lists-v2.md` | `05-sds.md`（資料表） |
| **團隊成員 4（部署）** | 上面 4 份＋`04-sad.md` | `09-github-admin.md` 的 CI 段 |
| **GitHub 管理者** | 上面 4 份＋`09-github-admin.md` | `tickets/` |
| **AI 工具** | 根目錄 `AGENTS.md` | 票上列的段落 |

## 全部文件

| 文件 | 內容 | 範圍 |
|---|---|---|
| `01-brief.md` | 問題、目標、範圍、團隊與時程 | 全期 |
| `02-prd.md` | 使用者故事與驗收條件 | 全期 |
| `03-srs.md` | 系統要做到的行為（FR、NFR） | 全期 |
| `04-sad.md` | 架構、信任邊界、架構決策（ADR） | 全期 |
| `05-sds.md` | 資料表、API 契約、功能之間的函式 | 全期 |
| `06-test-plan.md` | 測試計畫、TC-01～TC-26、模型評測 | 全期 |
| `07-solid-design.md` | 程式為什麼這樣分、審查檢查清單 | 全期 |
| `08-git-team-workflow.md` | 組員工作手冊 | 全期 |
| `09-github-admin.md` | GitHub 管理者手冊；**資料夾結構的唯一正本** | 全期 |
| `handoff/` | 每個功能的詳細規格（目標、怎麼做、輸入輸出、驗收、失敗時） | W1 詳細；W2–W4 預告 |
| `tickets/` | 每週工作票 | 一週一份 |
| `diagrams/` | 架構圖、流程圖、功能地圖（舊圖與文件不一致時以文件為準，見 `diagrams/README.md`） | 全期 |
| `evidence/` | 測試日截圖與結果，一個日期一個資料夾 | 每個測試日 |
| `LESSONS.md` | 規格誤解、踩過的坑 | 持續累積 |

## 文件之間的關係

```
01 Brief → 02 PRD → 03 SRS → 04 SAD → 05 SDS → 06 Test Plan
                                         ↓
                    handoff/（每個功能怎麼做） → tickets/（這週做哪些）
                                         ↓
                    backend/app/mx_*/README.md（程式在哪裡）
```

API 與資料表以 `05-sds.md` 為準（前端與功能負責人雙方同意的契約）。發現其他文件互相衝突時，寫進 `LESSONS.md` 並通知該文件的負責人，不要自己挑一個照做。
