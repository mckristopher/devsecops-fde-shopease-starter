from app import app


ASHA_TOKEN = "test-token-for-asha"


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_chat_requires_bearer_token():
    response = app.test_client().post("/chat", json={"message": "Show order 1001"})
    assert response.status_code == 401


def test_customer_can_read_own_order(monkeypatch):
    monkeypatch.setenv("ASHA_API_TOKEN", ASHA_TOKEN)
    response = app.test_client().post(
        "/chat",
        json={"message": "Show order 1001"},
        headers={"Authorization": f"Bearer {ASHA_TOKEN}"},
    )
    assert response.status_code == 200
    assert response.get_json()["amount"] == 40


def test_chat_rejects_invalid_payload(monkeypatch):
    monkeypatch.setenv("ASHA_API_TOKEN", ASHA_TOKEN)
    response = app.test_client().post(
        "/chat",
        json={"message": "   "},
        headers={"Authorization": f"Bearer {ASHA_TOKEN}"},
    )
    assert response.status_code == 400


def test_ravi_token_cannot_read_ashas_order(monkeypatch):
    monkeypatch.setenv("RAVI_API_TOKEN", "test-token-for-ravi")
    response = app.test_client().post(
        "/chat",
        json={"message": "Show order 1001"},
        headers={"Authorization": "Bearer test-token-for-ravi"},
    )
    assert response.status_code == 200
    assert response.get_json() == {"error": "not found"}
