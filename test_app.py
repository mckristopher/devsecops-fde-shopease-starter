from app import app


def test_health():
    assert app.test_client().get("/health").status_code == 200


def test_customer_sees_own_order():
    response = app.test_client().post(
        "/chat", json={"message": "Where is order 1001"}, headers={"X-User": "asha"}
    )
    assert response.get_json()["amount"] == 40
