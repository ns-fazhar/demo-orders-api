from unittest.mock import Mock, patch

from src.app import app


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200


def test_create_order_calls_inventory_with_timeout():
    client = app.test_client()
    fake = Mock(status_code=200)
    fake.json.return_value = {"reserved": True}
    with patch("src.app.requests.post", return_value=fake) as post:
        resp = client.post("/api/orders", json={"id": "ord-1"})
    assert resp.status_code == 200
    assert post.call_args.kwargs["timeout"] == 5


def test_get_order():
    client = app.test_client()
    fake = Mock(status_code=200)
    fake.json.return_value = {"id": "ord-1", "status": "reserved"}
    with patch("src.app.requests.get", return_value=fake):
        resp = client.get("/api/orders/ord-1")
    assert resp.status_code == 200
