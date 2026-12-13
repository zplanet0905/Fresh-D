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
