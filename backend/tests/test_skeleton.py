"""骨架檢查：服務起得來；沒寫的卡回 501 並說出卡號。"""


def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_unwritten_card_returns_501(client):
    r = client.get("/api/reminders")
    assert r.status_code == 501
    assert r.json() == {"error": "NOT_IMPLEMENTED", "card": "M3 3.4 保鮮提醒"}
