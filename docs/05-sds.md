# 05 SDS — FreshChef AI

> 上游：`docs/04-sad.md`、`docs/03-srs.md`｜負責人：全組｜日期：2026-12-11｜版本：v0.3｜狀態：草稿（待決見最後一節）｜審查者：待指定
> v0.3.2（2026-12-12）：品種表歸 M2、一開始是空的、由確認入庫建立；`storage_rules` 改 `storage_defaults`（M3）；前端 TypeScript＋Vite。
> v0.3 變更：`household_id` 全面改 `user_id`（ADR-13）；刪除 households、household_settings、數量與單位欄、計畫模式、補買與替代建議卡；新增會員菜系、食譜菜系、採買項目比價欄位、評價與偏好表（W3）；API 依功能模組重新整理，與 2026-12-11 功能分工文件一致；報價改即時爬取（ADR-11）。
> API 路徑是建議，各模組與前端雙方同意後定案；定案有改時同步更新本文件與功能分工文件。

## 資料模型與不變量

每筆業務資料都屬於一個會員（`user_id`），由伺服器從登入憑證取得。食材以「批次」存放，只有「有剩餘／已用完」兩種狀態。剩餘天數、到期標籤、推薦排序、缺料、忌口命中、比價分組與總額都在讀取時計算。

### 固定清單（內容由各負責人定版：品種 M2、忌口／廚具／菜系 M1；`varieties` 擁有者 M2，其餘擁有者資料庫）

| 表 | 欄位 | 約束 |
|---|---|---|
| `varieties`（M2） | id、name、category、created_at | name 唯一（比對前統一全形半形、去空白）；**一開始是空的**，確認入庫時建立（FR-52） |
| `allergen_categories` | id、name | 11 類 |
| `allergen_items` | id、category_id、name | 類別下可單選的品項；比對一律用名稱 |
| `cookware` | id、name | 8 項 |
| `cuisines` | id、name | 6 項 |

### W1 業務資料表

| 表（擁有者） | 欄位 | 約束與來源 |
|---|---|---|
| `users`（M1） | id、email、password_hash、setup_done、created_at | email 小寫唯一；密碼 ≥ 8 碼（FR-39） |
| `user_cookware`（M1） | user_id、cookware_id | 複合主鍵（FR-41） |
| `user_allergens`（M1） | user_id、category_id 或 item_id | 二擇一（FR-41） |
| `user_cuisines`（M1，W2） | user_id、cuisine_id | — |
| `storage_defaults`（M3） | variety_id、storage_method、days、source、updated_at | days 1–365；source `ai`／`user`；確認入庫時寫入或更新（FR-01） |
| `ingredient_batches`（M3） | id、user_id、variety_id、storage_method、purchase_date、expiry_date、expiry_estimated、status、depleted_at、source、created_at、updated_at | status `remaining`／`depleted`；expiry ≥ purchase；source `photo`／`manual`／`restock`；**無數量欄**（ADR-08） |
| `recipes`（M4） | id、name、cuisine_id、source、created_by、steps、seasonings、created_at | source `seed`／`llm`；llm 的 created_by＝產生它的會員，只有他看得到 |
| `recipe_ingredients`（M4） | recipe_id、name、amount_text | 名稱能對應到品種表的參與齊全；全部名稱參與忌口比對 |
| `recipe_cookware`（M4） | recipe_id、cookware_id | — |
| `cook_events`（M4） | id、user_id、recipe_id、request_id、depleted_batch_ids、result、created_at | (user_id, request_id) 唯一（FR-10） |
| `ai_calls`（M4） | id、user_id、purpose、model、latency_ms、ok、rejected、cost、created_at | purpose `recognize`／`recommend`／`plan`／`swap`／`preference` |
| `shopping_items`（M7） | id、user_id、variety_id、for_recipes、bought、store、price、unit_label、per_100g、product_title、in_stock、fetched_at、status、created_at | status `todo`／`stocked`；同會員同品種只有一筆 `todo`（FR-31） |

### W3–W4 資料表（擁有者於該週前定案）

| 表（擁有者） | 用途 |
|---|---|
| `nutrition_facts`（M3） | 食藥署每 100g 營養；缺值為 null，不填 0 |
| `ratings`、`comments`、`preference_summaries`（M5） | 讚／倒讚、評論、偏好短句 |
| `meal_plans`、`meal_plan_days`、`weekly_reports`、`job_runs`（M6） | 計畫（預算、人數、檢查結果）、每天菜色、週報、排程紀錄 |
| `admin_logs`（M8） | 後台操作紀錄 |

**初始化：** Alembic 建表（只有資料庫負責人執行）；種子程式載入 11 類過敏原與品項、廚具、菜系、種子食譜約 20 道、測試帳號；**不載入品種與保存天數**；可重複執行。

**交易邊界：**
- 確認入庫：驗證每張卡 → M2 建立新品種 → M3 存保存預設值 → M3 建立批次 →（restock 時）M7 標記採買項目 `stocked`。全部成功或全部不寫。
- 完成料理：冪等檢查 → 驗證勾選批次 → M3 改狀態 → 寫 `cook_events`。
- 存計畫（W3）：舊計畫改 replaced → 寫新計畫。
- 跨模組時由呼叫方持有交易，被呼叫函式接受同一個 session（ADR-10）。

**生命週期：**
- 批次：`remaining` ⇄ `depleted`；刪除為實體刪除。
- 採買項目：`todo`（可勾 bought、可換 store）→ `stocked`（入庫確認後）；買完入庫時 bought＝false 的項目刪除。

## API 契約

**共通規則**
- 前綴 `/api`；JSON；`/api/recognitions` 為 multipart。
- 除註冊、登入、health 外都需 `Authorization: Bearer <token>`；缺少或無效 → 401。
- 錯誤本文：`{"error": {"code": "...", "message": "..."}}`。
- 別人的資源一律 404「找不到資料」（NFR-01，W2 全面檢查）。
- 會用到 AI 的回應帶 `"mode": "ai"|"rule"` 與 `"notice"`。

**錯誤碼**

| HTTP | code | message |
|---|---|---|
| 401 | `UNAUTHORIZED` | 請重新登入 |
| 401 | `INVALID_CREDENTIALS` | 帳號或密碼錯誤 |
| 404 | `NOT_FOUND` | 找不到資料 |
| 409 | `EMAIL_TAKEN` | 此 email 已註冊 |
| 409 | `BATCH_NOT_AVAILABLE` | 勾選的食材已用完或不屬於這道菜 |
| 409 | `PLAN_EXISTS` | 本週已有計畫，請確認是否取代（W3） |
| 413／415 | `IMAGE_INVALID` | 請上傳 JPG／PNG，10MB 內 |
| 422 | `VALIDATION_ERROR` | 欄位格式錯誤 |
| 422 | `PASSWORD_TOO_SHORT` | 密碼至少 8 碼 |
| 422 | `EXPIRY_BEFORE_PURCHASE` | 日期不可早於購買日 |
| 422 | `EXPIRY_REQUIRED` | 請輸入有效日期 |
| 422 | `UNKNOWN_ITEM` | 不在清單內 |
| 422 | `NOTHING_BOUGHT` | 請先勾選已買的項目 |
| 503 | `RECOGNITION_UNAVAILABLE` | 辨識失敗，可重試或改手動新增 |
| 503 | `SERVICE_UNAVAILABLE` | 服務暫時無法使用 |

（v0.3 移除：`ALLERGEN_BLOCKED`、`INGREDIENTS_INCOMPLETE`、`SUGGESTION_DECIDED`、`RULE_NOT_FOUND`、`DATE_IN_PAST` 保留待 D2）

### M1 帳號與設定

| API | 請求 → 回應 |
|---|---|
| `GET /api/health` | → `{"status": "ok", "db": "ok"}` |
| `POST /api/auth/register` | `{email, password}` → 201 `{token}` |
| `POST /api/auth/token` | `{email, password}` → 200 `{token}`（7 天） |
| `GET /api/me` | → `{user_id, email, setup_done}` |
| `POST /api/me/setup-done` | → 200 |
| `GET／PUT /api/me/cookware` | `{cookware_ids}` |
| `GET／PUT /api/me/allergens` | `{items: [{type: "category"|"item", name}]}` |
| `GET／PUT /api/me/cuisines`（W2） | `{cuisine_ids}` |
| `GET /api/lists/allergens｜cookware｜cuisines` | 忌口、廚具、菜系清單 |

### M2 食材入庫

| API | 請求 → 回應 |
|---|---|
| `GET /api/lists/varieties` | → `[{"id", "name", "category"}]`（目前已存在的品種） |
| `POST /api/recognitions` | `image` → `{"items": [{"row", "guess": {"name", "variety_id"（新名稱為 null）, "category", "score"}, "alternatives": [3 筆], "low_confidence", "storage_method", "expiry_date", "expiry_source": "default"|"suggested"}]}`；不寫資料；VLM 失敗 → 503 |
| `POST /api/intake/confirm` | `{"purchase_date", "source", "from_recipe_id", "shopping_item_ids", "items": [{"variety_id", "storage_method", "expiry_date"}]}` → 201 `{"created", "from_recipe_id"}`；任一列不合格 → 422，指出列 |

### M3 庫存與效期

| API | 請求 → 回應 |
|---|---|
| `GET /api/storage/estimate` | `name` 或 `variety_id`、`storage_method`（可選）、`purchase_date` → `{"storage_method", "days", "expiry_date", "source"}`；沒有建議 → `expiry_date: null` 與提示 |
| `GET /api/ingredients` | → `[{"batch_id", "variety", "storage_method", "purchase_date", "expiry_date", "days_left", "label", "expired"}]`；`status=depleted` 看已用完 |
| `PATCH /api/ingredients/{id}` | `{"status": "depleted"|"remaining"}` |
| `DELETE /api/ingredients/{id}` | → 204 |
| `GET /api/reminders` | → `{"count", "items", "message"}` |

### M4 今日推薦

| API | 請求 → 回應 |
|---|---|
| `GET /api/recommendations` | `exclude_allergens=true|false`（不帶＝不排除）、`exclude_ids`、`count`（W2）、`apply_prefs`（W2）→ `{"mode", "notice", "no_cookware_set", "items": [{"recipe_id", "name", "reason", "missing", "allergen_hits", "priority_used", "cuisine"}]}` |
| `GET /api/recipes/{id}` | → `{"id", "name", "cuisine", "cookware", "steps", "seasonings", "ingredients": [{"name", "amount", "in_variety_table", "have", "batches": [{"batch_id", "days_left", "default_checked"}]}], "missing", "complete", "allergen_hits"}` |
| `POST /api/recipes/{id}/cook` | `{"request_id", "depleted_batch_ids"}` → 201 `{"message": "料理完成，已更新庫存", "replayed", "depleted"}` |

### M7 採買與比價

| API | 請求 → 回應 |
|---|---|
| `POST /api/buy-list/preview` | `{"recipe_id"}` → `{"to_buy": [...], "skipped": [{"name", "reason"}]}`（不寫資料） |
| `POST /api/shopping-items` | `{"recipe_id", "variety_ids"}` → 201 `{"added", "skipped"}` |
| `GET /api/shopping-list` | → `{"items", "groups": [{"store", "subtotal", "items"}], "total", "compared_at"}` |
| `POST /api/shopping-list/compare/{store}` | → `{"store", "results": [{"item_id", "product_title", "price", "unit", "per_100g", "in_stock"}], "fetched_at"}` 或 `{"store", "error": "此賣場暫時查不到"}` |
| `POST /api/shopping-list/assign` | 依已回結果選賣場並分組 → 同 `GET /api/shopping-list` |
| `PATCH /api/shopping-items/{id}` | `{"bought"}` 或 `{"store"}` |
| `POST /api/shopping-list/restock` | `{"from_recipe_id"}` → `{"removed_unbought", "draft": {...入庫確認清單格式}}`；沒有已買 → 422 |

### W3–W4（該週前定案）

M5 評價與「我的口味」；M6 排一週預覽、存計畫、換菜、週報；M4 健康選項；M8 後台。v0.2 的 API-20～API-24、API-33 為起點，移除 `mode: stocked`、補買、替代、預算設定、家庭人數相關欄位。

### 排程工作

| 工作 | 時間 | 動作 | 冪等 |
|---|---|---|---|
| `weekly_report`（M6） | 週日（時間待定） | 每位會員產生本週週報；漏跑補做 | `job_runs` |

（v0.3 移除：`replenish_check`、`refresh_prices`、`refresh_nutrition`、`expire_suggestions`）

## UI 與模組契約

**畫面（W1）：** 首次登入設定、設定頁、首頁、拍照上傳、辨識清單、我的食材、保鮮提醒、今日推薦、食譜頁、完成料理確認視窗、是否採買清單、採買清單（比價）、買完入庫。細節見《前端》W1 新畫面清單。所有比價結果顯示查詢時間與商品名；安全聲明固定顯示在保鮮提醒與健康專區底部。

**驗證責任：** 前端只做即時提示（必填、日期順序）；伺服器檢查全部，以伺服器為準。

**模組提供的函式**

| 模組 | 函式 |
|---|---|
| M1 | `current_user`、`get_allergens(user_id)`（類別展開成名稱）、`get_cookware(user_id)`、`get_cuisines(user_id)` |
| M2 | `get_varieties()`、`match_variety(name)`、`create_variety(session, name, category)` |
| M3 | `suggest_storage(name, variety_id, storage_method, purchase_date)`、`save_storage_default(session, variety_id, storage_method, days)`、`create_batches(session, user_id, items, source)`、`get_remaining_batches(user_id)`（不含過期）、`get_priority_items(user_id)`、`mark_depleted(session, user_id, batch_ids)` |
| M4 | `get_recipe_ingredients(recipe_id)`、`get_missing_items(user_id, recipe_id)`、`call_llm(task, payload, schema, timeout)`、`check_llm_output(dishes, context)`、`log_ai_call(...)` |
| M7 | `mark_stocked(session, user_id, shopping_item_ids)`、`add_to_shopping_list(user_id, items, source)` |
| M5（W3） | `get_preference_summary(user_id)` |
| 共用 | `VisionModel.predict(image, labels)`、`LLMClient.generate_json(...)`、`Clock.today()`（Asia/Taipei） |

**測試注入（只限自動化測試）：** 固定今天；假 VLM／LLM 回固定結果、含忌口的食譜、逾時；假賣場回應。系統執行與測試日不得使用。

**前端：** TypeScript＋Vite；每支 API 的請求與回應在 `src/api.ts` 定義型別，與本文件同步。

**文字安全：** 使用者、資料庫與 AI 產生的內容一律 `textContent`。

## 變更與未決

**相容性：** 尚無正式資料；Alembic 直接改初始版本。

**仍待決：**

| 項目 | 契約落點 | 決策人 |
|---|---|---|
| 各 API 欄位最終定案 | 全部 | 各模組＋前端 |
| D2 日期不可填過去 | `DATE_IN_PAST` | M3 負責人 |
| 搜尋排除字、比價等待秒數 | M7 compare | M7 負責人 |
| 買完入庫刪除未勾的提示 | M7 restock | M7 負責人 |
| 確認入庫套用防重送 | `/api/intake/confirm` 加 `request_id` | M2 負責人（與 M4） |
| AI 每日費用上限 | `ai_calls`、M4 | M4 負責人 |
| W3–W4 資料表與 API | M5、M6、M8 | 各模組（該週前） |
