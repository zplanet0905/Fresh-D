"""全組唯一呼叫 VLM／LLM 的地方。用法：from app.shared import ai → ai.call_llm(...)。

call_vlm 由 M2 負責人維護；call_llm、log_ai_call 由 M4 負責人維護。
失敗時 raise AIUnavailable，不回 None（M4 4.2 決定備援）。
"""


class AIUnavailable(Exception):
    """AI 服務逾時、金鑰錯誤或回傳格式壞掉。"""


# ── 2.2 VLM 辨識（M2）──
def call_vlm(image_bytes: bytes, prompt: str) -> dict:
    raise NotImplementedError("M2 2.2 call_vlm")


# ── 4.2 LLM 呼叫（M4）──
def call_llm(prompt: str, **kwargs) -> dict:
    raise NotImplementedError("M4 4.2 call_llm")


# ── 4.2 AI 呼叫紀錄（M4）──
def log_ai_call(kind: str, ok: bool, detail: str = "") -> None:
    raise NotImplementedError("M4 4.2 log_ai_call")
