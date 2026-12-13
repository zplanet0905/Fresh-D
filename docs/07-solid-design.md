# 07 SOLID 設計規範 — FreshChef AI

> 上游：`docs/04-sad.md`（ADR-04、ADR-10）、`docs/05-sds.md`｜版本：v0.2｜日期：2026-12-12｜負責人：全組
> 用途：寫程式與審查程式時照著做的規則。v0.2 配合簡化後的骨架（每個功能固定 5 個檔），**不用類別介面與依賴注入工廠**，改用「固定的檔案分工＋固定的函式樣子」達到同樣的效果。
> 程式要放哪個檔，看 `docs/08-git-team-workflow.md` 第 2 節；本文件講的是「為什麼這樣分」與審查時看什麼。

## 目錄

- [SOLID 一頁看懂](#solid-一頁看懂)
- [S｜單一職責：一個檔案只管一件事](#s單一職責一個檔案只管一件事)
- [O｜開放封閉：加東西用新增，不改舊的](#o開放封閉加東西用新增不改舊的)
- [L｜里氏替換：同一種東西長得一樣](#l里氏替換同一種東西長得一樣)
- [I｜介面隔離：別人只看得到 provides.py](#i介面隔離別人只看得到-providespy)
- [D｜依賴反轉：外面的東西只從一個地方拿](#d依賴反轉外面的東西只從一個地方拿)
- [測試時怎麼換成假的](#測試時怎麼換成假的)
- [合併前檢查清單](#合併前檢查清單)
- [常見錯誤](#常見錯誤)

## SOLID 一頁看懂

目標是讓程式**好改、好換、好測**：改一個地方不會牽動一大片，換掉一段程式不用重寫其他部分，測試時可以把 AI 和賣場換成假的。

| 原則 | 一句話 | 在 FreshChef 怎麼做到 |
|---|---|---|
| S 單一職責 | 一個檔案只管一件事 | 每個功能固定 5 個檔：`router`、`service`、`schemas`、`models`、`provides` |
| O 開放封閉 | 加新功能時新增，不改已經能用的 | 一家賣場一個檔（`m7_shopping/stores/`）；一個提示詞一個檔（`prompts/`） |
| L 里氏替換 | 同一種東西的輸入輸出和失敗方式都一樣 | 每個賣場檔都有一樣的 `search(name)`；真的 AI 和假的 AI 回一樣的格式 |
| I 介面隔離 | 只給別人真正需要的 | 別的功能只能 import 你的 `provides.py` |
| D 依賴反轉 | 規則不直接碰外面的東西 | AI 只從 `shared/ai.py` 呼叫；今天只從 `shared/clock.py` 拿 |

---

## S｜單一職責：一個檔案只管一件事

**定義：** 「A class should have only one reason to change.」一個類別應該只有一個改變的理由，也就是只有一個職責。這有助於保持程式碼的可讀性、可維護性和重用性。

**判斷方法：** 問「誰會要求改這段程式？」如果有兩種不同的人或規則會分別要求改它，它就有兩個職責，應該拆開。在 FreshChef，這個「類別」對應到每個功能的 5 個檔。

| 檔案 | 只管 | 改它的理由 |
|---|---|---|
| `router.py` | API 網址、收請求、回結果 | API 網址或回應碼要改 |
| `service.py` | 規則、計算、讀寫自己的表、呼叫 AI | 產品規則要改 |
| `schemas.py` | 進出資料的格式 | API 欄位要改 |
| `models.py` | 自己的資料表長什麼樣 | 資料表欄位要改 |
| `provides.py` | 給別人用的函式清單 | 別的功能需要新的函式 |

```python
# ❌ 錯：路由裡又查資料庫、又算剩幾天、又組文字
@router.get("/reminders")
def reminders(session=Depends(get_session)):
    rows = session.execute(text("SELECT ... WHERE expiry_date <= ..."))
    ...

# ✅ 對：路由只接請求、交給 service、回傳
@router.get("/reminders", response_model=ReminderList)
def reminders(user=Depends(current_user), session=Depends(get_session)):
    return service.get_reminders(session, user.id)
```

## O｜開放封閉：加東西用新增，不改舊的

**定義：** 程式應該對擴充開放、對修改封閉。加新功能時用新增的方式完成，不去改已經能用、已經測過的程式。

**最重要的例子：比價的賣場。** 一家賣場一個檔，`stores/__init__.py` 列出全部：

```python
# m7_shopping/stores/__init__.py
from . import dmall, rtmart, aimai, costco, carrefour
STORES = {"大買家": dmall, "大潤發": rtmart, "愛買": aimai, "Costco": costco, "家樂福": carrefour}
```

```python
# ❌ 錯：每加一家就回來改這個 if，改了可能弄壞別家
if store == "家樂福": ...
elif store == "大潤發": ...

# ✅ 對：比價程式只呼叫 STORES[store].search(name)；加一家＝加一個檔＋清單加一行
```

提示詞也一樣：要改 AI 的問法，改 `prompts/*.txt`，不改 `service.py`。

## L｜里氏替換：同一種東西長得一樣

**定義：** 同一種東西的任何版本，都必須能替換使用，呼叫的一方不需要知道是哪一個、也不會因此出錯。

同一種東西，**輸入、輸出、失敗方式都要一樣**，呼叫的一方才不用分辨是哪一個。

| 同一種東西 | 一律長這樣 | 失敗時 |
|---|---|---|
| 每個賣場檔的 `search(name, timeout_s=15)` | 回 `list[Product]`；查不到回 `[]` | 逾時或被擋：拋 `StoreTimeout` |
| `shared/ai.py` 的 `call_vlm`、`call_llm` | 回通過 `schemas` 檢查的資料 | 逾時、錯誤、格式錯：拋 `AIUnavailable` |
| `tests/fakes.py` 的假 AI、假賣場 | 和真的回**完全一樣的格式** | 和真的拋**一樣的例外** |

```python
# ❌ 錯：一家查不到回 None，另一家回 []，另一家拋例外 → 呼叫的人要寫三種判斷
# ✅ 對：查不到一律 []，查不了一律拋 StoreTimeout，由 service 顯示「此賣場暫時查不到」
```

**不准回 `None` 代表失敗。** 失敗就拋規定的例外。

## I｜介面隔離：別人只看得到 provides.py

**定義：** 不要強迫使用者依賴它用不到的方法。介面要小，只提供對方真正需要的東西。

每個功能的 `provides.py` 只列別人真正需要的幾個函式：

```python
# m3_inventory/provides.py
from .service import get_remaining_batches, get_priority_items, mark_depleted
```

```python
# ❌ 錯：M4 直接 import M3 的 service 或 models，M3 一改內部 M4 就壞
from app.m3_inventory.service import _calc_days_left
from app.m3_inventory.models import Batch

# ✅ 對：只 import provides
from app.m3_inventory.provides import get_remaining_batches
```

`tests/test_architecture.py` 會自動檢查這條，import 錯了 CI 紅燈。

**也不准寫別人的資料表**：要改別人的資料，呼叫對方 `provides.py` 裡的函式。

## D｜依賴反轉：外面的東西只從一個地方拿

**定義：** 高層的商業規則不應該依賴低層的實作細節（某家雲端 SDK、某個資料庫連線、系統時間）；具體用哪個，由固定的地方決定。

「外面的東西」＝ AI、賣場網站、時間、金鑰、資料庫連線。規則（`service.py`）不直接碰它們，只從固定的地方拿：

| 外面的東西 | 只從這裡拿 | `service.py` 裡不准出現 |
|---|---|---|
| VLM、LLM | `from app.shared import ai` → `ai.call_vlm(...)`、`ai.call_llm(...)` | 雲端 SDK 的 import |
| 今天 | `from app.shared import clock` → `clock.today()` | `date.today()`、`datetime.now()` |
| 金鑰、設定 | `from app.shared.config import settings` | `os.environ` |
| 資料庫連線 | 路由用 `Depends(get_session)` 傳進來 | 自己建立連線 |
| 現在是誰 | 路由用 `Depends(current_user)` 傳進來 | 自己解析 token |

**寫法要點：** import **模組**（`from app.shared import ai`），呼叫時寫 `ai.call_llm(...)`。這樣測試才能把它換成假的（下一節）。

```python
# ❌ 錯：直接 import 函式，測試換不掉；直接用系統時間，邊界測不了
from app.shared.ai import call_llm
today = date.today()

# ✅ 對
from app.shared import ai, clock
today = clock.today()
dishes = ai.call_llm(task="recommend", payload=..., schema=DishList)
```

## 測試時怎麼換成假的

所有假的東西只放 `tests/fakes.py`，只在自動化測試用（NFR-09：系統執行、測試日、展示一律用真的）。

```python
# tests/fakes.py
class FakeLLM:
    def __init__(self, reply=None, error=None):
        self.reply, self.error, self.calls = reply, error, 0
    def __call__(self, task, payload, schema, timeout=15):
        self.calls += 1
        if self.error:
            raise self.error            # 例如 AIUnavailable("timeout")
        return schema.model_validate(self.reply)
```

```python
# tests/m3/test_3_1_storage.py
def test_new_variety_gets_suggestion(monkeypatch, session):
    fake = FakeLLM(reply={"storage_method": "冷藏", "days": 3})
    monkeypatch.setattr("app.shared.ai.call_llm", fake)
    result = service.suggest_storage("菠菜", None, None, date(2026, 12, 11))
    assert result.expiry_date == date(2026, 12, 14)
```

- 固定日期：`tests/conftest.py` 設 `FRESHCHEF_FIXED_TODAY=2026-12-11`，`clock.today()` 會讀它。
- 測試資料庫：`tests/conftest.py` 的 `session` fixture，每個測試結束自動回滾。
- 假賣場：`FakeStore(products=[...])` 或 `FakeStore(error=StoreTimeout())`，用 `monkeypatch.setitem(STORES, "家樂福", fake)` 換掉。

## 合併前檢查清單

審查 PR 時逐項打勾：

| # | 檢查項目 | 原則 |
|---|---|---|
| 1 | `router.py` 裡沒有規則、沒有 SQL | S |
| 2 | 程式放在對的檔案（08 第 2 節的「這行放哪」表） | S |
| 3 | 新增賣場或提示詞是「加新檔」，沒有在舊的 if／elif 加分支 | O |
| 4 | 失敗時拋規定的例外（`AIUnavailable`、`StoreTimeout`），沒有回 None | L |
| 5 | 假的 AI、假的賣場回的格式和真的一樣 | L |
| 6 | 跨功能只 import 對方的 `provides.py`（CI 會擋） | I |
| 7 | 沒有寫別的功能的資料表 | I |
| 8 | `service.py` 沒有 `date.today()`、`datetime.now()`、雲端 SDK、`os.environ` | D |
| 9 | AI 呼叫寫成 `ai.call_xxx(...)`（import 模組，不 import 函式） | D |
| 10 | 金鑰只在 `.env`，沒有寫進程式或 Git | — |
| 11 | 前端只透過 `src/api.ts` 呼叫後端 | S、I |
| 12 | 使用者、資料庫與 AI 產生的文字用 `textContent` 顯示，不用 `innerHTML` | — |

## 常見錯誤

| 錯誤 | 為什麼不行 | 改成 |
|---|---|---|
| 在 `router.py` 寫 SQL 與規則 | 改 API 或改規則都要動同一段（S） | 規則移到 `service.py` |
| import 別的功能的 `service.py` 或 `models.py` | 對方一改內部你就壞（I） | 只 import 對方的 `provides.py` |
| 直接寫別的功能的資料表 | 繞過擁有者的檢查（合作規則） | 呼叫擁有者的函式 |
| 在 `service.py` 用 `date.today()` | 測試沒辦法固定日期（D） | `clock.today()` |
| `from app.shared.ai import call_llm` | 測試換不成假的（D） | `from app.shared import ai`，呼叫 `ai.call_llm` |
| 失敗時回 None | 呼叫的人要猜是哪種失敗（L） | 拋 `AIUnavailable` 或 `StoreTimeout` |
| 為了「以後可能用到」先寫一堆類別、抽象 | 新手看不懂、也沒人用 | 照 5 個檔的分工寫函式就好，真的需要再抽 |
