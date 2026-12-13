"""接上全部功能的 router；把還沒寫的卡（NotImplementedError）變成 501。"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.m1_account.router import router as m1
from app.m2_intake.router import router as m2
from app.m3_inventory.router import router as m3
from app.m4_recommend.router import router as m4
from app.m7_shopping.router import router as m7

app = FastAPI(title="FreshChef AI")

for r in (m1, m2, m3, m4, m7):
    app.include_router(r)


# ── 1.0 共用骨架 ──
@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.exception_handler(NotImplementedError)
def not_implemented(_request, exc: NotImplementedError):
    return JSONResponse(status_code=501, content={"error": "NOT_IMPLEMENTED", "card": str(exc)})
